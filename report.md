# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 150
- Candidate VLESS/Trojan nodes: 145
- Duplicates: 1
- Invalid/unsupported lines: 2
- Excluded due to token in path: 0
- Syntax-valid entries written: 144
- Service lines preserved: 3

## Rejected entries

- Line 26: vless://3d7b…@88.216.70.70:443 — TLS without explicit type
- Line 110: trojan://1JBR…@91.196.33.137:2096 — TLS without explicit type
- Line 129: vless://652c…@149.88.107.38:8443 — duplicate (fp ignored)

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
