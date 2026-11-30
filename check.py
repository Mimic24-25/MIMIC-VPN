#!/usr/bin/env python3
"""Static validator for VLESS/Trojan share links. No network connections are made."""
from __future__ import annotations
import argparse, re, sys, uuid
from pathlib import Path
from urllib.parse import parse_qsl, unquote, urlsplit, urlunsplit

SERVICE_PREFIXES = ("#", "happ://")
ALLOWED_QUERY = {"type","security","sni","fp","pbk","sid","flow","path","host","serviceName","mode","alpn","encryption"}
TOKEN_RE = re.compile(r"(?i)(?:^|[?&])[^=]*token\s*=")

def mask(value: str) -> str:
    value = value or ""
    return value[:4] + "…" if len(value) > 4 else "****"

def safe_identity(uri: str) -> str:
    try:
        p = urlsplit(uri)
        return f"{p.scheme}://{mask(unquote(p.username or ''))}@{p.hostname or '?'}:{p.port or '?'}"
    except Exception:
        return "<unparseable URI>"

def parse_node(line: str) -> dict:
    p = urlsplit(line)
    protocol = p.scheme.lower()
    if protocol not in ("vless", "trojan"):
        raise ValueError("unsupported protocol")
    if not p.hostname or p.port is None or not (1 <= p.port <= 65535):
        raise ValueError("missing or invalid host/port")
    host = p.hostname
    if "/" in host or any(ch.isspace() for ch in host):
        raise ValueError("host contains slash or whitespace")
    credential = unquote(p.username or "")
    if not credential:
        raise ValueError("missing UUID/password")
    if protocol == "vless":
        try:
            uuid.UUID(credential)
        except (ValueError, AttributeError):
            raise ValueError("invalid UUID")
    pairs = parse_qsl(p.query, keep_blank_values=True)
    query = {k:v for k,v in pairs if k in ALLOWED_QUERY}
    transport = (query.get("type") or "").lower()
    if transport == "raw":
        transport = "tcp"
    if query.get("security", "").lower() == "tls" and not transport:
        raise ValueError("TLS without explicit type")
    if query.get("security", "").lower() == "reality" and not query.get("pbk"):
        raise ValueError("Reality without pbk")
    sni = query.get("sni", "")
    if sni.endswith("."):
        raise ValueError("SNI ends with a dot")
    if query.get("encryption", "") == "":
        query["encryption"] = "none"
    fragment = unquote(p.fragment)
    token_path = TOKEN_RE.search(query.get("path", "")) is not None
    identity = (protocol, credential, host.lower(), p.port, transport,
                query.get("security", "").lower(), sni.lower(),
                query.get("pbk", ""), query.get("sid", ""),
                query.get("path", ""), query.get("serviceName", ""))
    normalized_query = []
    for key, value in pairs:
        if key == "type" and value.lower() == "raw":
            value = "tcp"
        if key == "encryption" and value == "":
            value = "none"
        normalized_query.append((key, value))
    normalized = urlunsplit((protocol, p.netloc, p.path,
                             "&".join(f"{k}={v}" for k,v in normalized_query),
                             p.fragment))
    return {"identity":identity, "uri":normalized, "name":fragment, "token_path":token_path}

def main() -> int:
    ap = argparse.ArgumentParser(description="Statically validate VLESS/Trojan links.")
    ap.add_argument("--input", default="mimic-vpn.txt")
    ap.add_argument("--output", default="mimic-vpn-validated.txt")
    ap.add_argument("--report", default="report.md")
    args = ap.parse_args()
    source = Path(args.input)
    if not source.is_file():
        print(f"Input file not found: {source}", file=sys.stderr)
        return 2
    service, nodes, rejected = [], [], []
    lines = source.read_text(encoding="utf-8-sig").splitlines()
    for number, raw in enumerate(lines, 1):
        line = raw.strip()
        if not line:
            continue
        if line.startswith(SERVICE_PREFIXES):
            service.append(raw)
            continue
        if not line.lower().startswith(("vless://", "trojan://")):
            rejected.append((number, "<non-node line>", "unsupported line"))
            continue
        try:
            nodes.append((number, line, parse_node(line)))
        except Exception as exc:
            rejected.append((number, safe_identity(line), str(exc)))
    seen, unique, duplicates, token_lines = set(), [], [], []
    for number, original, item in nodes:
        if item["identity"] in seen:
            duplicates.append((number, safe_identity(original), "duplicate (fp ignored)"))
            continue
        seen.add(item["identity"])
        if item["token_path"]:
            token_lines.append((number, safe_identity(original), "path contains token=; excluded from output"))
            continue
        unique.append(item["uri"])
    Path(args.output).write_text("\n".join(service + unique) + ("\n" if service or unique else ""), encoding="utf-8")
    report = [
        "# MIMIC-VPN static validation report", "",
        "> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.", "",
        "## Summary", "",
        f"- Input lines: {len(lines)}",
        f"- Candidate VLESS/Trojan nodes: {len(nodes)}",
        f"- Duplicates: {len(duplicates)}",
        f"- Invalid/unsupported lines: {len(rejected)}",
        f"- Excluded due to token in path: {len(token_lines)}",
        f"- Syntax-valid entries written: {len(unique)}",
        f"- Service lines preserved: {len(service)}", "",
        "## Rejected entries", ""
    ]
    for number, identity, reason in rejected + duplicates + token_lines:
        report.append(f"- Line {number}: {identity} — {reason}")
    if not (rejected or duplicates or token_lines):
        report.append("- None.")
    report += ["", "## Security notes", "",
        "- Credentials are never printed; identifiers are masked.",
        "- A token= query in path is reported and excluded from the generated file.",
        "- mimic-vpn.txt is read-only and is never overwritten.",
        "- No latency, exit-IP, country, or availability test is performed."]
    Path(args.report).write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"Static validation complete: {len(unique)} valid, {len(duplicates)} duplicates, {len(rejected)} invalid, {len(token_lines)} token-path entries.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
