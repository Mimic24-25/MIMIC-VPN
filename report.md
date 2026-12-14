# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 74
- Candidate VLESS/Trojan nodes: 44
- Duplicates: 1
- Invalid/unsupported lines: 27
- Excluded due to token in path: 0
- Syntax-valid entries written: 43
- Service lines preserved: 3

## Rejected entries

- Line 8: <non-node line> — unsupported line
- Line 9: <non-node line> — unsupported line
- Line 10: <non-node line> — unsupported line
- Line 17: <non-node line> — unsupported line
- Line 20: <non-node line> — unsupported line
- Line 21: <non-node line> — unsupported line
- Line 22: <non-node line> — unsupported line
- Line 30: <non-node line> — unsupported line
- Line 35: vless://adef…@196.198.111.206:8443 — TLS without explicit type
- Line 37: vless://adef…@196.198.111.213:8443 — TLS without explicit type
- Line 46: vless://adef…@196.198.111.251:8443 — TLS without explicit type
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
- Line 70: <non-node line> — unsupported line
- Line 71: <non-node line> — unsupported line
- Line 74: <non-node line> — unsupported line
- Line 54: vless://ffa0…@72.56.8.47:443 — duplicate (fp ignored)

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
