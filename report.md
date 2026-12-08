# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 125
- Candidate VLESS/Trojan nodes: 94
- Duplicates: 2
- Invalid/unsupported lines: 28
- Excluded due to token in path: 0
- Syntax-valid entries written: 92
- Service lines preserved: 3

## Rejected entries

- Line 7: <non-node line> — unsupported line
- Line 8: <non-node line> — unsupported line
- Line 10: <non-node line> — unsupported line
- Line 11: <non-node line> — unsupported line
- Line 21: <non-node line> — unsupported line
- Line 31: <non-node line> — unsupported line
- Line 41: <non-node line> — unsupported line
- Line 44: vless://adef…@196.198.111.213:8443 — TLS without explicit type
- Line 80: vless://ecf6…@168.113.187.116:443 — TLS without explicit type
- Line 91: vless://a4e3…@167.17.74.191:443 — TLS without explicit type
- Line 92: <non-node line> — unsupported line
- Line 93: <non-node line> — unsupported line
- Line 94: <non-node line> — unsupported line
- Line 95: <non-node line> — unsupported line
- Line 96: <non-node line> — unsupported line
- Line 97: <non-node line> — unsupported line
- Line 98: <non-node line> — unsupported line
- Line 99: <non-node line> — unsupported line
- Line 100: <non-node line> — unsupported line
- Line 101: <non-node line> — unsupported line
- Line 102: <non-node line> — unsupported line
- Line 103: <non-node line> — unsupported line
- Line 104: <non-node line> — unsupported line
- Line 105: <non-node line> — unsupported line
- Line 106: <non-node line> — unsupported line
- Line 112: <non-node line> — unsupported line
- Line 123: <non-node line> — unsupported line
- Line 124: <non-node line> — unsupported line
- Line 36: vless://43ad…@177.3.213.177:8444 — duplicate (fp ignored)
- Line 71: vless://a797…@109.120.188.1:443 — duplicate (fp ignored)

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
