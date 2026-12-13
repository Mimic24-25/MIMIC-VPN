# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 166
- Candidate VLESS/Trojan nodes: 132
- Duplicates: 0
- Invalid/unsupported lines: 31
- Excluded due to token in path: 0
- Syntax-valid entries written: 132
- Service lines preserved: 3

## Rejected entries

- Line 8: <non-node line> — unsupported line
- Line 16: vless://adef…@196.198.111.206:8443 — TLS without explicit type
- Line 20: <non-node line> — unsupported line
- Line 21: <non-node line> — unsupported line
- Line 28: <non-node line> — unsupported line
- Line 30: <non-node line> — unsupported line
- Line 31: <non-node line> — unsupported line
- Line 51: <non-node line> — unsupported line
- Line 57: vless://adef…@196.198.111.212:8443 — TLS without explicit type
- Line 58: vless://adef…@196.198.111.213:8443 — TLS without explicit type
- Line 64: vless://adef…@196.198.111.237:8443 — TLS without explicit type
- Line 65: vless://adef…@196.198.111.238:8443 — TLS without explicit type
- Line 68: vless://adef…@196.198.111.251:8443 — TLS without explicit type
- Line 120: vless://ecf6…@168.113.187.116:443 — TLS without explicit type
- Line 135: <non-node line> — unsupported line
- Line 136: <non-node line> — unsupported line
- Line 137: <non-node line> — unsupported line
- Line 138: <non-node line> — unsupported line
- Line 139: <non-node line> — unsupported line
- Line 140: <non-node line> — unsupported line
- Line 141: <non-node line> — unsupported line
- Line 142: <non-node line> — unsupported line
- Line 143: <non-node line> — unsupported line
- Line 144: <non-node line> — unsupported line
- Line 145: <non-node line> — unsupported line
- Line 146: <non-node line> — unsupported line
- Line 147: <non-node line> — unsupported line
- Line 148: <non-node line> — unsupported line
- Line 149: <non-node line> — unsupported line
- Line 165: <non-node line> — unsupported line
- Line 166: <non-node line> — unsupported line

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
