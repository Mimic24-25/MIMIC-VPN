# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 76
- Candidate VLESS/Trojan nodes: 47
- Duplicates: 0
- Invalid/unsupported lines: 26
- Excluded due to token in path: 0
- Syntax-valid entries written: 47
- Service lines preserved: 3

## Rejected entries

- Line 5: <non-node line> — unsupported line
- Line 8: <non-node line> — unsupported line
- Line 10: <non-node line> — unsupported line
- Line 11: <non-node line> — unsupported line
- Line 17: <non-node line> — unsupported line
- Line 18: <non-node line> — unsupported line
- Line 22: <non-node line> — unsupported line
- Line 23: <non-node line> — unsupported line
- Line 29: vless://5524…@165.231.104.218:8443 — TLS without explicit type
- Line 55: <non-node line> — unsupported line
- Line 56: <non-node line> — unsupported line
- Line 57: <non-node line> — unsupported line
- Line 58: <non-node line> — unsupported line
- Line 59: <non-node line> — unsupported line
- Line 60: <non-node line> — unsupported line
- Line 61: <non-node line> — unsupported line
- Line 62: <non-node line> — unsupported line
- Line 63: <non-node line> — unsupported line
- Line 64: <non-node line> — unsupported line
- Line 65: <non-node line> — unsupported line
- Line 66: <non-node line> — unsupported line
- Line 67: <non-node line> — unsupported line
- Line 68: <non-node line> — unsupported line
- Line 69: <non-node line> — unsupported line
- Line 75: <non-node line> — unsupported line
- Line 76: <non-node line> — unsupported line

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
