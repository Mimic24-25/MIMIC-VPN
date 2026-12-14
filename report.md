# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 119
- Candidate VLESS/Trojan nodes: 95
- Duplicates: 0
- Invalid/unsupported lines: 21
- Excluded due to token in path: 0
- Syntax-valid entries written: 95
- Service lines preserved: 3

## Rejected entries

- Line 7: <non-node line> — unsupported line
- Line 9: <non-node line> — unsupported line
- Line 10: <non-node line> — unsupported line
- Line 16: <non-node line> — unsupported line
- Line 18: <non-node line> — unsupported line
- Line 21: <non-node line> — unsupported line
- Line 24: <non-node line> — unsupported line
- Line 46: vless://adef…@196.198.111.206:8443 — TLS without explicit type
- Line 48: vless://adef…@196.198.111.213:8443 — TLS without explicit type
- Line 58: vless://adef…@196.198.111.251:8443 — TLS without explicit type
- Line 93: vless://ecf6…@168.113.187.116:443 — TLS without explicit type
- Line 100: <non-node line> — unsupported line
- Line 101: <non-node line> — unsupported line
- Line 102: <non-node line> — unsupported line
- Line 103: <non-node line> — unsupported line
- Line 104: <non-node line> — unsupported line
- Line 105: <non-node line> — unsupported line
- Line 106: <non-node line> — unsupported line
- Line 107: <non-node line> — unsupported line
- Line 108: <non-node line> — unsupported line
- Line 119: <non-node line> — unsupported line

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
