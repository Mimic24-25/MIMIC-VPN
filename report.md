# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 126
- Candidate VLESS/Trojan nodes: 119
- Duplicates: 9
- Invalid/unsupported lines: 4
- Excluded due to token in path: 0
- Syntax-valid entries written: 110
- Service lines preserved: 3

## Rejected entries

- Line 56: vless://1afb…@13.143.141.78:11443 — TLS without explicit type
- Line 57: vless://2917…@165.231.99.26:8443 — TLS without explicit type
- Line 101: vless://34d1…@103.246.248.8:443 — TLS without explicit type
- Line 123: vless://7a62…@143.246.199.35:443 — TLS without explicit type
- Line 32: vless://5d5b…@89.58.51.230:443 — duplicate (fp ignored)
- Line 52: vless://11b8…@5.231.240.131:2087 — duplicate (fp ignored)
- Line 54: vless://11b8…@5.231.240.131:8443 — duplicate (fp ignored)
- Line 63: vless://5d5b…@188.95.52.5:30004 — duplicate (fp ignored)
- Line 65: vless://5d5b…@213.152.171.12:30001 — duplicate (fp ignored)
- Line 67: vless://5d5b…@48.103.157.91:443 — duplicate (fp ignored)
- Line 77: vless://5d5b…@85.137.56.154:443 — duplicate (fp ignored)
- Line 95: vless://86fc…@91.132.190.191:443 — duplicate (fp ignored)
- Line 108: vless://652c…@149.88.107.38:8443 — duplicate (fp ignored)

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
