# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 130
- Candidate VLESS/Trojan nodes: 96
- Duplicates: 2
- Invalid/unsupported lines: 31
- Excluded due to token in path: 0
- Syntax-valid entries written: 94
- Service lines preserved: 3

## Rejected entries

- Line 8: <non-node line> — unsupported line
- Line 9: <non-node line> — unsupported line
- Line 13: vless://9d05…@176.100.42.57:443 — TLS without explicit type
- Line 18: <non-node line> — unsupported line
- Line 21: <non-node line> — unsupported line
- Line 23: <non-node line> — unsupported line
- Line 36: <non-node line> — unsupported line
- Line 52: <non-node line> — unsupported line
- Line 53: <non-node line> — unsupported line
- Line 87: vless://f961…@196.240.125.18:8443 — TLS without explicit type
- Line 91: vless://fedc…@196.240.125.227:8443 — TLS without explicit type
- Line 92: trojan://afb6…@66.212.28.12:3756 — TLS without explicit type
- Line 93: trojan://afb6…@66.212.28.12:8620 — TLS without explicit type
- Line 102: <non-node line> — unsupported line
- Line 103: <non-node line> — unsupported line
- Line 104: <non-node line> — unsupported line
- Line 105: <non-node line> — unsupported line
- Line 106: <non-node line> — unsupported line
- Line 107: <non-node line> — unsupported line
- Line 108: <non-node line> — unsupported line
- Line 109: <non-node line> — unsupported line
- Line 110: <non-node line> — unsupported line
- Line 111: <non-node line> — unsupported line
- Line 112: <non-node line> — unsupported line
- Line 113: <non-node line> — unsupported line
- Line 114: <non-node line> — unsupported line
- Line 115: <non-node line> — unsupported line
- Line 116: <non-node line> — unsupported line
- Line 117: <non-node line> — unsupported line
- Line 121: vless://218e…@153.56.245.41:443 — TLS without explicit type
- Line 127: <non-node line> — unsupported line
- Line 30: vless://43ad…@177.3.213.177:8444 — duplicate (fp ignored)
- Line 89: vless://f961…@196.240.125.226:8443 — duplicate (fp ignored)

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
