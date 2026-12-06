# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 170
- Candidate VLESS/Trojan nodes: 137
- Duplicates: 6
- Invalid/unsupported lines: 30
- Excluded due to token in path: 0
- Syntax-valid entries written: 131
- Service lines preserved: 3

## Rejected entries

- Line 8: <non-node line> — unsupported line
- Line 10: <non-node line> — unsupported line
- Line 11: <non-node line> — unsupported line
- Line 20: <non-node line> — unsupported line
- Line 23: <non-node line> — unsupported line
- Line 25: <non-node line> — unsupported line
- Line 28: <non-node line> — unsupported line
- Line 31: <non-node line> — unsupported line
- Line 58: <non-node line> — unsupported line
- Line 119: trojan://afb6…@66.212.28.12:3756 — TLS without explicit type
- Line 120: trojan://afb6…@66.212.28.12:8620 — TLS without explicit type
- Line 130: <non-node line> — unsupported line
- Line 131: <non-node line> — unsupported line
- Line 132: <non-node line> — unsupported line
- Line 133: <non-node line> — unsupported line
- Line 134: <non-node line> — unsupported line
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
- Line 158: trojan://86b3…@77.216.141.104:2083 — TLS without explicit type
- Line 165: <non-node line> — unsupported line
- Line 91: vless://7df3…@178.170.177.115:443 — duplicate (fp ignored)
- Line 93: vless://7df3…@178.170.177.195:443 — duplicate (fp ignored)
- Line 95: vless://7df3…@178.170.177.213:443 — duplicate (fp ignored)
- Line 97: vless://7df3…@45.67.215.11:443 — duplicate (fp ignored)
- Line 99: vless://7df3…@45.67.215.217:443 — duplicate (fp ignored)
- Line 169: vless://7df3…@114.129.9.132:8443 — duplicate (fp ignored)

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
