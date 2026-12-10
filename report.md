# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 130
- Candidate VLESS/Trojan nodes: 95
- Duplicates: 0
- Invalid/unsupported lines: 32
- Excluded due to token in path: 0
- Syntax-valid entries written: 95
- Service lines preserved: 3

## Rejected entries

- Line 7: <non-node line> — unsupported line
- Line 8: <non-node line> — unsupported line
- Line 9: <non-node line> — unsupported line
- Line 10: <non-node line> — unsupported line
- Line 15: trojan://UX82…@45.135.228.80:443 — TLS without explicit type
- Line 16: <non-node line> — unsupported line
- Line 20: <non-node line> — unsupported line
- Line 21: <non-node line> — unsupported line
- Line 29: <non-node line> — unsupported line
- Line 33: vless://adef…@196.198.111.206:8443 — TLS without explicit type
- Line 35: vless://adef…@196.198.111.213:8443 — TLS without explicit type
- Line 42: vless://adef…@196.198.111.238:8443 — TLS without explicit type
- Line 44: vless://adef…@196.198.111.251:8443 — TLS without explicit type
- Line 55: <non-node line> — unsupported line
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
- Line 107: <non-node line> — unsupported line
- Line 109: <non-node line> — unsupported line
- Line 129: <non-node line> — unsupported line
- Line 130: <non-node line> — unsupported line

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
