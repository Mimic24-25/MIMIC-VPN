# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 61
- Candidate VLESS/Trojan nodes: 58
- Duplicates: 2
- Invalid/unsupported lines: 0
- Excluded due to token in path: 0
- Syntax-valid entries written: 56
- Service lines preserved: 3

## Rejected entries

- Line 54: vless://652c…@66.163.125.120:8443 — duplicate (fp ignored)
- Line 57: vless://652c…@149.88.107.38:8443 — duplicate (fp ignored)

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
