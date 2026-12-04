# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 88
- Candidate VLESS/Trojan nodes: 57
- Duplicates: 1
- Invalid/unsupported lines: 28
- Excluded due to token in path: 0
- Syntax-valid entries written: 56
- Service lines preserved: 3

## Rejected entries

- Line 7: <non-node line> — unsupported line
- Line 8: <non-node line> — unsupported line
- Line 9: <non-node line> — unsupported line
- Line 16: <non-node line> — unsupported line
- Line 18: <non-node line> — unsupported line
- Line 20: <non-node line> — unsupported line
- Line 22: <non-node line> — unsupported line
- Line 23: <non-node line> — unsupported line
- Line 28: <non-node line> — unsupported line
- Line 35: vless://d877…@94.183.164.102:443 — TLS without explicit type
- Line 36: <non-node line> — unsupported line
- Line 55: vless://f961…@196.240.125.18:8443 — TLS without explicit type
- Line 65: <non-node line> — unsupported line
- Line 66: <non-node line> — unsupported line
- Line 67: <non-node line> — unsupported line
- Line 68: <non-node line> — unsupported line
- Line 69: <non-node line> — unsupported line
- Line 70: <non-node line> — unsupported line
- Line 71: <non-node line> — unsupported line
- Line 72: <non-node line> — unsupported line
- Line 73: <non-node line> — unsupported line
- Line 74: <non-node line> — unsupported line
- Line 75: <non-node line> — unsupported line
- Line 76: <non-node line> — unsupported line
- Line 77: <non-node line> — unsupported line
- Line 78: <non-node line> — unsupported line
- Line 79: <non-node line> — unsupported line
- Line 86: <non-node line> — unsupported line
- Line 52: vless://d6f8…@168.113.143.31:443 — duplicate (fp ignored)

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
