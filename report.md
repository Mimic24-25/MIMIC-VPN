# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 99
- Candidate VLESS/Trojan nodes: 95
- Duplicates: 4
- Invalid/unsupported lines: 1
- Excluded due to token in path: 0
- Syntax-valid entries written: 91
- Service lines preserved: 3

## Rejected entries

- Line 54: vless://Fluf…@138.16.160.132:443 — invalid UUID
- Line 31: vless://11b8…@5.231.240.131:2087 — duplicate (fp ignored)
- Line 33: vless://11b8…@5.231.240.131:8443 — duplicate (fp ignored)
- Line 62: vless://652c…@66.163.125.120:8443 — duplicate (fp ignored)
- Line 66: vless://652c…@149.88.107.38:8443 — duplicate (fp ignored)

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
