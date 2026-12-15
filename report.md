# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 186
- Candidate VLESS/Trojan nodes: 154
- Duplicates: 0
- Invalid/unsupported lines: 29
- Excluded due to token in path: 0
- Syntax-valid entries written: 154
- Service lines preserved: 3

## Rejected entries

- Line 7: <non-node line> — unsupported line
- Line 10: <non-node line> — unsupported line
- Line 11: <non-node line> — unsupported line
- Line 20: <non-node line> — unsupported line
- Line 22: <non-node line> — unsupported line
- Line 25: <non-node line> — unsupported line
- Line 29: <non-node line> — unsupported line
- Line 30: <non-node line> — unsupported line
- Line 42: vless://fbe2…@194.87.227.156:2053 — TLS without explicit type
- Line 70: <non-node line> — unsupported line
- Line 74: vless://adef…@196.198.111.206:8443 — TLS without explicit type
- Line 88: vless://adef…@196.198.111.251:8443 — TLS without explicit type
- Line 93: vless://5524…@165.231.104.218:8443 — TLS without explicit type
- Line 97: vless://d1de…@13.143.141.199:24443 — TLS without explicit type
- Line 99: vless://ec4d…@165.231.104.220:8443 — TLS without explicit type
- Line 100: <non-node line> — unsupported line
- Line 142: vless://ecf6…@168.113.187.116:443 — TLS without explicit type
- Line 150: <non-node line> — unsupported line
- Line 151: <non-node line> — unsupported line
- Line 152: <non-node line> — unsupported line
- Line 153: <non-node line> — unsupported line
- Line 154: <non-node line> — unsupported line
- Line 155: <non-node line> — unsupported line
- Line 156: <non-node line> — unsupported line
- Line 157: <non-node line> — unsupported line
- Line 158: <non-node line> — unsupported line
- Line 160: <non-node line> — unsupported line
- Line 182: <non-node line> — unsupported line
- Line 183: <non-node line> — unsupported line

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
