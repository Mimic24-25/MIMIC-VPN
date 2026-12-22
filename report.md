# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 168
- Candidate VLESS/Trojan nodes: 163
- Duplicates: 8
- Invalid/unsupported lines: 2
- Excluded due to token in path: 0
- Syntax-valid entries written: 155
- Service lines preserved: 3

## Rejected entries

- Line 6: vless://b6f2…@204.168.183.164:443 — TLS without explicit type
- Line 83: vless://Fluf…@138.16.160.132:443 — invalid UUID
- Line 45: vless://11b8…@5.231.240.131:2087 — duplicate (fp ignored)
- Line 47: vless://11b8…@5.231.240.131:8443 — duplicate (fp ignored)
- Line 56: vless://652c…@167.71.75.187:8443 — duplicate (fp ignored)
- Line 92: vless://652c…@152.233.5.178:8443 — duplicate (fp ignored)
- Line 96: vless://652c…@66.163.125.120:8443 — duplicate (fp ignored)
- Line 101: vless://652c…@149.88.107.38:8443 — duplicate (fp ignored)
- Line 121: vless://652c…@172.99.189.151:8443 — duplicate (fp ignored)
- Line 131: vless://652c…@172.99.189.239:8443 — duplicate (fp ignored)

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
