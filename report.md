# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 134
- Candidate VLESS/Trojan nodes: 130
- Duplicates: 4
- Invalid/unsupported lines: 1
- Excluded due to token in path: 0
- Syntax-valid entries written: 126
- Service lines preserved: 3

## Rejected entries

- Line 27: vless://6440…@89.169.52.15:443 — TLS without explicit type
- Line 74: vless://11b8…@5.231.240.131:8443 — duplicate (fp ignored)
- Line 100: vless://86fc…@91.132.190.191:443 — duplicate (fp ignored)
- Line 106: vless://f95a…@153.80.254.28:21430 — duplicate (fp ignored)
- Line 117: vless://652c…@149.88.107.38:8443 — duplicate (fp ignored)

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
