# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 66
- Candidate VLESS/Trojan nodes: 39
- Duplicates: 0
- Invalid/unsupported lines: 24
- Excluded due to token in path: 0
- Syntax-valid entries written: 39
- Service lines preserved: 3

## Rejected entries

- Line 7: <non-node line> — unsupported line
- Line 8: <non-node line> — unsupported line
- Line 10: <non-node line> — unsupported line
- Line 14: <non-node line> — unsupported line
- Line 15: <non-node line> — unsupported line
- Line 17: <non-node line> — unsupported line
- Line 19: <non-node line> — unsupported line
- Line 26: <non-node line> — unsupported line
- Line 28: vless://5524…@165.231.104.218:8443 — TLS without explicit type
- Line 50: <non-node line> — unsupported line
- Line 51: <non-node line> — unsupported line
- Line 52: <non-node line> — unsupported line
- Line 53: <non-node line> — unsupported line
- Line 54: <non-node line> — unsupported line
- Line 55: <non-node line> — unsupported line
- Line 56: <non-node line> — unsupported line
- Line 57: <non-node line> — unsupported line
- Line 58: <non-node line> — unsupported line
- Line 59: <non-node line> — unsupported line
- Line 60: <non-node line> — unsupported line
- Line 61: <non-node line> — unsupported line
- Line 62: <non-node line> — unsupported line
- Line 63: <non-node line> — unsupported line
- Line 66: <non-node line> — unsupported line

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
