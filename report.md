# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 194
- Candidate VLESS/Trojan nodes: 159
- Duplicates: 3
- Invalid/unsupported lines: 32
- Excluded due to token in path: 0
- Syntax-valid entries written: 156
- Service lines preserved: 3

## Rejected entries

- Line 7: <non-node line> — unsupported line
- Line 8: <non-node line> — unsupported line
- Line 22: <non-node line> — unsupported line
- Line 23: <non-node line> — unsupported line
- Line 29: <non-node line> — unsupported line
- Line 31: <non-node line> — unsupported line
- Line 46: <non-node line> — unsupported line
- Line 53: vless://adef…@196.198.111.206:8443 — TLS without explicit type
- Line 54: vless://adef…@196.198.111.212:8443 — TLS without explicit type
- Line 55: vless://adef…@196.198.111.213:8443 — TLS without explicit type
- Line 61: vless://adef…@196.198.111.237:8443 — TLS without explicit type
- Line 62: vless://adef…@196.198.111.238:8443 — TLS without explicit type
- Line 64: vless://adef…@196.198.111.251:8443 — TLS without explicit type
- Line 91: vless://3b62…@196.240.125.26:8443 — TLS without explicit type
- Line 94: vless://4a67…@196.240.125.236:8443 — TLS without explicit type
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
- Line 165: <non-node line> — unsupported line
- Line 191: <non-node line> — unsupported line
- Line 192: <non-node line> — unsupported line
- Line 33: vless://37af…@78.159.240.11:445 — duplicate (fp ignored)
- Line 80: vless://1a03…@48.103.203.71:8445 — duplicate (fp ignored)
- Line 116: vless://ada7…@82.202.180.133:443 — duplicate (fp ignored)

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
