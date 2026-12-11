# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 203
- Candidate VLESS/Trojan nodes: 173
- Duplicates: 0
- Invalid/unsupported lines: 27
- Excluded due to token in path: 0
- Syntax-valid entries written: 173
- Service lines preserved: 3

## Rejected entries

- Line 7: <non-node line> — unsupported line
- Line 8: <non-node line> — unsupported line
- Line 10: <non-node line> — unsupported line
- Line 11: <non-node line> — unsupported line
- Line 18: <non-node line> — unsupported line
- Line 33: <non-node line> — unsupported line
- Line 34: <non-node line> — unsupported line
- Line 35: trojan://afb6…@156.226.174.41:3232 — TLS without explicit type
- Line 49: <non-node line> — unsupported line
- Line 62: vless://5524…@165.231.104.218:8443 — TLS without explicit type
- Line 63: vless://5bcd…@67.159.4.28:443 — TLS without explicit type
- Line 77: vless://58bc…@83.168.122.242:443 — TLS without explicit type
- Line 83: trojan://EECN…@188.225.74.125:443 — TLS without explicit type
- Line 129: vless://ecf6…@168.113.187.116:443 — TLS without explicit type
- Line 145: <non-node line> — unsupported line
- Line 146: <non-node line> — unsupported line
- Line 147: <non-node line> — unsupported line
- Line 148: <non-node line> — unsupported line
- Line 149: <non-node line> — unsupported line
- Line 150: <non-node line> — unsupported line
- Line 151: <non-node line> — unsupported line
- Line 152: <non-node line> — unsupported line
- Line 153: <non-node line> — unsupported line
- Line 154: <non-node line> — unsupported line
- Line 180: <non-node line> — unsupported line
- Line 196: <non-node line> — unsupported line
- Line 197: <non-node line> — unsupported line

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
