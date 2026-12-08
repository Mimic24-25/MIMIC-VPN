# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 184
- Candidate VLESS/Trojan nodes: 150
- Duplicates: 2
- Invalid/unsupported lines: 31
- Excluded due to token in path: 0
- Syntax-valid entries written: 148
- Service lines preserved: 3

## Rejected entries

- Line 7: <non-node line> — unsupported line
- Line 8: <non-node line> — unsupported line
- Line 12: <non-node line> — unsupported line
- Line 18: vless://8de4…@143.246.200.104:443 — TLS without explicit type
- Line 22: <non-node line> — unsupported line
- Line 24: <non-node line> — unsupported line
- Line 30: <non-node line> — unsupported line
- Line 35: <non-node line> — unsupported line
- Line 36: <non-node line> — unsupported line
- Line 37: trojan://afb6…@156.226.174.41:3232 — TLS without explicit type
- Line 54: <non-node line> — unsupported line
- Line 57: vless://adef…@196.198.111.213:8443 — TLS without explicit type
- Line 144: vless://a4e3…@167.17.74.191:443 — TLS without explicit type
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
- Line 155: <non-node line> — unsupported line
- Line 156: <non-node line> — unsupported line
- Line 157: <non-node line> — unsupported line
- Line 158: <non-node line> — unsupported line
- Line 159: <non-node line> — unsupported line
- Line 176: vless://1495…@143.246.199.181:443 — TLS without explicit type
- Line 179: <non-node line> — unsupported line
- Line 180: <non-node line> — unsupported line
- Line 105: vless://7f99…@13.143.137.100:443 — duplicate (fp ignored)
- Line 119: vless://ada7…@82.202.179.114:443 — duplicate (fp ignored)

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
