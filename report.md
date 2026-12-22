# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 106
- Candidate VLESS/Trojan nodes: 102
- Duplicates: 10
- Invalid/unsupported lines: 1
- Excluded due to token in path: 0
- Syntax-valid entries written: 92
- Service lines preserved: 3

## Rejected entries

- Line 54: vless://Fluf…@138.16.160.132:443 — invalid UUID
- Line 28: vless://11b8…@5.231.240.131:2087 — duplicate (fp ignored)
- Line 30: vless://11b8…@5.231.240.131:8443 — duplicate (fp ignored)
- Line 53: vless://f079…@renderer-bridge-1-707.mirra.now:443 — duplicate (fp ignored)
- Line 59: vless://652c…@152.233.5.178:8443 — duplicate (fp ignored)
- Line 63: vless://652c…@66.163.125.120:8443 — duplicate (fp ignored)
- Line 69: vless://652c…@149.88.107.38:8443 — duplicate (fp ignored)
- Line 74: vless://652c…@167.17.64.132:8443 — duplicate (fp ignored)
- Line 86: vless://652c…@172.99.189.151:8443 — duplicate (fp ignored)
- Line 95: vless://652c…@172.99.189.239:8443 — duplicate (fp ignored)
- Line 101: vless://652c…@23.162.152.26:8443 — duplicate (fp ignored)

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
