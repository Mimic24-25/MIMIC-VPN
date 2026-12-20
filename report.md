# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 58
- Candidate VLESS/Trojan nodes: 55
- Duplicates: 4
- Invalid/unsupported lines: 0
- Excluded due to token in path: 0
- Syntax-valid entries written: 51
- Service lines preserved: 3

## Rejected entries

- Line 24: vless://11b8…@5.231.240.131:2087 — duplicate (fp ignored)
- Line 26: vless://11b8…@5.231.240.131:8443 — duplicate (fp ignored)
- Line 41: vless://86fc…@91.132.190.191:443 — duplicate (fp ignored)
- Line 55: vless://652c…@149.88.107.38:8443 — duplicate (fp ignored)

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
