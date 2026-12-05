# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 252
- Candidate VLESS/Trojan nodes: 218
- Duplicates: 3
- Invalid/unsupported lines: 31
- Excluded due to token in path: 0
- Syntax-valid entries written: 215
- Service lines preserved: 3

## Rejected entries

- Line 8: <non-node line> — unsupported line
- Line 11: <non-node line> — unsupported line
- Line 21: <non-node line> — unsupported line
- Line 23: <non-node line> — unsupported line
- Line 29: vless://8df6…@152.53.66.127:443 — TLS without explicit type
- Line 30: <non-node line> — unsupported line
- Line 35: <non-node line> — unsupported line
- Line 36: <non-node line> — unsupported line
- Line 51: vless://67eb…@78.18.7.104:8443 — TLS without explicit type
- Line 67: <non-node line> — unsupported line
- Line 76: vless://2da6…@177.202.92.14:443 — TLS without explicit type
- Line 182: vless://f961…@196.240.125.226:8443 — TLS without explicit type
- Line 190: trojan://afb6…@66.212.28.12:3756 — TLS without explicit type
- Line 191: trojan://afb6…@66.212.28.12:8620 — TLS without explicit type
- Line 204: <non-node line> — unsupported line
- Line 205: <non-node line> — unsupported line
- Line 206: <non-node line> — unsupported line
- Line 207: <non-node line> — unsupported line
- Line 208: <non-node line> — unsupported line
- Line 209: <non-node line> — unsupported line
- Line 210: <non-node line> — unsupported line
- Line 211: <non-node line> — unsupported line
- Line 212: <non-node line> — unsupported line
- Line 213: <non-node line> — unsupported line
- Line 214: <non-node line> — unsupported line
- Line 215: <non-node line> — unsupported line
- Line 216: <non-node line> — unsupported line
- Line 217: <non-node line> — unsupported line
- Line 218: <non-node line> — unsupported line
- Line 242: <non-node line> — unsupported line
- Line 243: <non-node line> — unsupported line
- Line 47: vless://43ad…@177.3.213.177:8446 — duplicate (fp ignored)
- Line 111: vless://008b…@82.202.177.107:443 — duplicate (fp ignored)
- Line 173: vless://d6f8…@168.113.143.31:443 — duplicate (fp ignored)

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
