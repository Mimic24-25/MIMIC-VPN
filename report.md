# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 246
- Candidate VLESS/Trojan nodes: 234
- Duplicates: 1
- Invalid/unsupported lines: 9
- Excluded due to token in path: 0
- Syntax-valid entries written: 233
- Service lines preserved: 3

## Rejected entries

- Line 39: vless://df90…@50.7.221.229:443 — TLS without explicit type
- Line 74: <non-node line> — unsupported line
- Line 131: trojan://oek2…@185.86.147.171:2223 — TLS without explicit type
- Line 160: vless://94b2…@188.130.233.147:8508 — TLS without explicit type
- Line 170: vless://cfa3…@188.130.233.145:8504 — TLS without explicit type
- Line 174: vless://ef99…@196.240.125.254:8443 — TLS without explicit type
- Line 176: vless://f121…@165.231.157.171:8443 — TLS without explicit type
- Line 212: <non-node line> — unsupported line
- Line 236: trojan://tKWY…@185.134.201.231:2226 — TLS without explicit type
- Line 162: vless://a71d…@178.248.236.229:443 — duplicate (fp ignored)

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
