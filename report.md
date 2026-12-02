# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 278
- Candidate VLESS/Trojan nodes: 243
- Duplicates: 11
- Invalid/unsupported lines: 32
- Excluded due to token in path: 0
- Syntax-valid entries written: 232
- Service lines preserved: 3

## Rejected entries

- Line 7: <non-node line> — unsupported line
- Line 11: <non-node line> — unsupported line
- Line 12: <non-node line> — unsupported line
- Line 37: <non-node line> — unsupported line
- Line 45: vless://6063…@92.6.167.167:8443 — TLS without explicit type
- Line 53: <non-node line> — unsupported line
- Line 69: <non-node line> — unsupported line
- Line 78: vless://f121…@196.198.111.166:8443 — TLS without explicit type
- Line 116: vless://ef22…@193.27.90.186:443 — TLS without explicit type
- Line 131: vless://197a…@188.130.233.148:8501 — TLS without explicit type
- Line 132: vless://5123…@188.130.233.147:8502 — TLS without explicit type
- Line 150: vless://d681…@196.240.125.14:8443 — TLS without explicit type
- Line 227: <non-node line> — unsupported line
- Line 228: <non-node line> — unsupported line
- Line 229: <non-node line> — unsupported line
- Line 230: <non-node line> — unsupported line
- Line 231: <non-node line> — unsupported line
- Line 232: <non-node line> — unsupported line
- Line 233: <non-node line> — unsupported line
- Line 234: <non-node line> — unsupported line
- Line 235: <non-node line> — unsupported line
- Line 236: <non-node line> — unsupported line
- Line 237: <non-node line> — unsupported line
- Line 238: <non-node line> — unsupported line
- Line 239: <non-node line> — unsupported line
- Line 240: <non-node line> — unsupported line
- Line 241: <non-node line> — unsupported line
- Line 242: <non-node line> — unsupported line
- Line 271: vless://Soon…@v2ray.x0netbot.net:444 — invalid UUID
- Line 272: <non-node line> — unsupported line
- Line 277: <non-node line> — unsupported line
- Line 278: <non-node line> — unsupported line
- Line 60: vless://d7fb…@178.218.198.55:443 — duplicate (fp ignored)
- Line 64: vless://d7fb…@87.120.126.127:443 — duplicate (fp ignored)
- Line 87: vless://159f…@85.10.147.85:443 — duplicate (fp ignored)
- Line 125: vless://0079…@186.246.8.13:443 — duplicate (fp ignored)
- Line 135: vless://59c5…@82.202.183.11:443 — duplicate (fp ignored)
- Line 137: vless://5cf0…@185.86.147.45:443 — duplicate (fp ignored)
- Line 145: vless://a71d…@178.248.236.229:443 — duplicate (fp ignored)
- Line 157: vless://d6f8…@168.113.143.31:443 — duplicate (fp ignored)
- Line 158: vless://d7fb…@45.67.215.178:443 — duplicate (fp ignored)
- Line 162: vless://d7fb…@45.67.215.204:443 — duplicate (fp ignored)
- Line 167: vless://ecf6…@168.113.187.116:443 — duplicate (fp ignored)

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
