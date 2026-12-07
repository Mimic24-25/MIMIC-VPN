# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 200
- Candidate VLESS/Trojan nodes: 168
- Duplicates: 0
- Invalid/unsupported lines: 29
- Excluded due to token in path: 0
- Syntax-valid entries written: 168
- Service lines preserved: 3

## Rejected entries

- Line 7: <non-node line> — unsupported line
- Line 13: <non-node line> — unsupported line
- Line 19: vless://adef…@196.198.111.213:8443 — TLS without explicit type
- Line 30: <non-node line> — unsupported line
- Line 42: <non-node line> — unsupported line
- Line 45: <non-node line> — unsupported line
- Line 46: <non-node line> — unsupported line
- Line 74: <non-node line> — unsupported line
- Line 143: trojan://ca71…@157.254.38.210:20003 — TLS without explicit type
- Line 150: <non-node line> — unsupported line
- Line 151: <non-node line> — unsupported line
- Line 152: <non-node line> — unsupported line
- Line 153: <non-node line> — unsupported line
- Line 154: <non-node line> — unsupported line
- Line 155: <non-node line> — unsupported line
- Line 156: <non-node line> — unsupported line
- Line 157: <non-node line> — unsupported line
- Line 158: <non-node line> — unsupported line
- Line 159: <non-node line> — unsupported line
- Line 160: <non-node line> — unsupported line
- Line 161: <non-node line> — unsupported line
- Line 162: <non-node line> — unsupported line
- Line 163: <non-node line> — unsupported line
- Line 164: <non-node line> — unsupported line
- Line 183: vless://8f0b…@201.10.75.187:443 — TLS without explicit type
- Line 187: <non-node line> — unsupported line
- Line 194: vless://8f0b…@13.143.174.221:24535 — TLS without explicit type
- Line 195: <non-node line> — unsupported line
- Line 196: <non-node line> — unsupported line

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
