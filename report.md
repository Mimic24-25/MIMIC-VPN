# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 191
- Candidate VLESS/Trojan nodes: 155
- Duplicates: 0
- Invalid/unsupported lines: 33
- Excluded due to token in path: 0
- Syntax-valid entries written: 155
- Service lines preserved: 3

## Rejected entries

- Line 7: <non-node line> — unsupported line
- Line 8: <non-node line> — unsupported line
- Line 9: <non-node line> — unsupported line
- Line 10: <non-node line> — unsupported line
- Line 18: vless://27dd…@185.32.6.143:443 — TLS without explicit type
- Line 21: <non-node line> — unsupported line
- Line 23: <non-node line> — unsupported line
- Line 29: <non-node line> — unsupported line
- Line 31: <non-node line> — unsupported line
- Line 58: <non-node line> — unsupported line
- Line 67: vless://adef…@196.198.111.206:8443 — TLS without explicit type
- Line 68: vless://adef…@196.198.111.212:8443 — TLS without explicit type
- Line 73: vless://adef…@196.198.111.238:8443 — TLS without explicit type
- Line 76: vless://adef…@196.198.111.251:8443 — TLS without explicit type
- Line 77: vless://1417…@45.137.203.227:443 — TLS without explicit type
- Line 116: vless://a7db…@196.240.125.237:8443 — TLS without explicit type
- Line 159: <non-node line> — unsupported line
- Line 160: <non-node line> — unsupported line
- Line 161: <non-node line> — unsupported line
- Line 162: <non-node line> — unsupported line
- Line 163: <non-node line> — unsupported line
- Line 164: <non-node line> — unsupported line
- Line 165: <non-node line> — unsupported line
- Line 166: <non-node line> — unsupported line
- Line 167: <non-node line> — unsupported line
- Line 168: <non-node line> — unsupported line
- Line 169: <non-node line> — unsupported line
- Line 170: <non-node line> — unsupported line
- Line 171: <non-node line> — unsupported line
- Line 172: <non-node line> — unsupported line
- Line 173: <non-node line> — unsupported line
- Line 189: <non-node line> — unsupported line
- Line 190: <non-node line> — unsupported line

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
