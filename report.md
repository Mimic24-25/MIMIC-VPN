# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 109
- Candidate VLESS/Trojan nodes: 74
- Duplicates: 0
- Invalid/unsupported lines: 32
- Excluded due to token in path: 0
- Syntax-valid entries written: 74
- Service lines preserved: 3

## Rejected entries

- Line 7: <non-node line> — unsupported line
- Line 8: <non-node line> — unsupported line
- Line 9: <non-node line> — unsupported line
- Line 12: vless://b200…@143.246.200.104:443 — TLS without explicit type
- Line 17: <non-node line> — unsupported line
- Line 18: <non-node line> — unsupported line
- Line 22: <non-node line> — unsupported line
- Line 25: <non-node line> — unsupported line
- Line 26: <non-node line> — unsupported line
- Line 43: <non-node line> — unsupported line
- Line 50: <non-node line> — unsupported line
- Line 51: trojan://PgPt…@31.76.116.202:7443 — TLS without explicit type
- Line 73: trojan://afb6…@66.212.28.12:3756 — TLS without explicit type
- Line 74: trojan://afb6…@66.212.28.12:8620 — TLS without explicit type
- Line 82: <non-node line> — unsupported line
- Line 83: <non-node line> — unsupported line
- Line 84: <non-node line> — unsupported line
- Line 85: <non-node line> — unsupported line
- Line 86: <non-node line> — unsupported line
- Line 87: <non-node line> — unsupported line
- Line 88: <non-node line> — unsupported line
- Line 89: <non-node line> — unsupported line
- Line 90: <non-node line> — unsupported line
- Line 91: <non-node line> — unsupported line
- Line 92: <non-node line> — unsupported line
- Line 93: <non-node line> — unsupported line
- Line 94: <non-node line> — unsupported line
- Line 95: <non-node line> — unsupported line
- Line 105: trojan://7b31…@77.216.138.73:2083 — TLS without explicit type
- Line 106: <non-node line> — unsupported line
- Line 108: <non-node line> — unsupported line
- Line 109: <non-node line> — unsupported line

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
