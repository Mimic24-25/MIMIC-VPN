# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 102
- Candidate VLESS/Trojan nodes: 76
- Duplicates: 2
- Invalid/unsupported lines: 23
- Excluded due to token in path: 0
- Syntax-valid entries written: 74
- Service lines preserved: 3

## Rejected entries

- Line 5: <non-node line> — unsupported line
- Line 7: <non-node line> — unsupported line
- Line 8: <non-node line> — unsupported line
- Line 9: <non-node line> — unsupported line
- Line 17: <non-node line> — unsupported line
- Line 18: <non-node line> — unsupported line
- Line 20: <non-node line> — unsupported line
- Line 21: <non-node line> — unsupported line
- Line 23: <non-node line> — unsupported line
- Line 79: <non-node line> — unsupported line
- Line 80: <non-node line> — unsupported line
- Line 81: <non-node line> — unsupported line
- Line 82: <non-node line> — unsupported line
- Line 83: <non-node line> — unsupported line
- Line 84: <non-node line> — unsupported line
- Line 85: <non-node line> — unsupported line
- Line 86: <non-node line> — unsupported line
- Line 87: <non-node line> — unsupported line
- Line 88: <non-node line> — unsupported line
- Line 89: <non-node line> — unsupported line
- Line 90: <non-node line> — unsupported line
- Line 91: <non-node line> — unsupported line
- Line 102: <non-node line> — unsupported line
- Line 50: vless://8b06…@ru-nltw1.wemakecode.ru:443 — duplicate (fp ignored)
- Line 53: vless://ada7…@82.202.180.133:443 — duplicate (fp ignored)

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
