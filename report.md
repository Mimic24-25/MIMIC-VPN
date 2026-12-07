# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 281
- Candidate VLESS/Trojan nodes: 242
- Duplicates: 0
- Invalid/unsupported lines: 36
- Excluded due to token in path: 0
- Syntax-valid entries written: 242
- Service lines preserved: 3

## Rejected entries

- Line 9: <non-node line> — unsupported line
- Line 39: <non-node line> — unsupported line
- Line 45: <non-node line> — unsupported line
- Line 46: <non-node line> — unsupported line
- Line 50: <non-node line> — unsupported line
- Line 51: trojan://afb6…@156.226.174.41:3232 — TLS without explicit type
- Line 77: vless://8f0b…@144.31.254.241:443 — TLS without explicit type
- Line 98: <non-node line> — unsupported line
- Line 109: vless://2268…@103.215.239.195:443 — TLS without explicit type
- Line 142: vless://a7dc…@31.59.190.57:443 — TLS without explicit type
- Line 188: vless://ae49…@188.130.231.58:8506 — TLS without explicit type
- Line 206: vless://fedc…@196.240.125.229:8443 — TLS without explicit type
- Line 209: trojan://ca71…@157.254.38.210:20003 — TLS without explicit type
- Line 210: vless://28ba…@23.237.193.204:443 — TLS without explicit type
- Line 215: <non-node line> — unsupported line
- Line 216: <non-node line> — unsupported line
- Line 217: <non-node line> — unsupported line
- Line 218: <non-node line> — unsupported line
- Line 219: <non-node line> — unsupported line
- Line 220: <non-node line> — unsupported line
- Line 221: <non-node line> — unsupported line
- Line 222: <non-node line> — unsupported line
- Line 223: <non-node line> — unsupported line
- Line 224: <non-node line> — unsupported line
- Line 225: <non-node line> — unsupported line
- Line 226: <non-node line> — unsupported line
- Line 227: <non-node line> — unsupported line
- Line 228: <non-node line> — unsupported line
- Line 229: <non-node line> — unsupported line
- Line 230: <non-node line> — unsupported line
- Line 232: <non-node line> — unsupported line
- Line 240: vless://36c7…@138.124.121.153:443 — TLS without explicit type
- Line 253: vless://8f0b…@201.10.75.187:443 — TLS without explicit type
- Line 263: trojan://3T6z…@136.176.67.243:8443 — TLS without explicit type
- Line 273: vless://8f0b…@13.143.174.221:24535 — TLS without explicit type
- Line 275: <non-node line> — unsupported line

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
