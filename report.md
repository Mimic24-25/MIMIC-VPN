# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 142
- Candidate VLESS/Trojan nodes: 136
- Duplicates: 6
- Invalid/unsupported lines: 3
- Excluded due to token in path: 0
- Syntax-valid entries written: 130
- Service lines preserved: 3

## Rejected entries

- Line 47: vless://514e…@13.143.141.142:15443 — TLS without explicit type
- Line 74: vless://58d7…@193.42.127.83:8443 — TLS without explicit type
- Line 90: vless://ecf6…@168.113.187.116:443 — TLS without explicit type
- Line 38: vless://11b8…@5.231.240.131:2087 — duplicate (fp ignored)
- Line 40: vless://11b8…@5.231.240.131:8443 — duplicate (fp ignored)
- Line 92: vless://f3f8…@168.113.180.115:2096 — duplicate (fp ignored)
- Line 94: vless://f3f8…@46.243.233.231:2096 — duplicate (fp ignored)
- Line 95: vless://f3f8…@94.250.254.198:2096 — duplicate (fp ignored)
- Line 132: vless://652c…@149.88.107.38:8443 — duplicate (fp ignored)

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
