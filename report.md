# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 178
- Candidate VLESS/Trojan nodes: 143
- Duplicates: 6
- Invalid/unsupported lines: 32
- Excluded due to token in path: 0
- Syntax-valid entries written: 137
- Service lines preserved: 3

## Rejected entries

- Line 4: <non-node line> — unsupported line
- Line 7: <non-node line> — unsupported line
- Line 12: <non-node line> — unsupported line
- Line 24: <non-node line> — unsupported line
- Line 26: trojan://96Kz…@136.176.67.243:8443 — TLS without explicit type
- Line 28: <non-node line> — unsupported line
- Line 31: <non-node line> — unsupported line
- Line 35: <non-node line> — unsupported line
- Line 39: <non-node line> — unsupported line
- Line 40: <non-node line> — unsupported line
- Line 56: <non-node line> — unsupported line
- Line 78: vless://29b3…@188.130.231.29:8508 — TLS without explicit type
- Line 101: vless://927f…@188.130.231.30:8508 — TLS without explicit type
- Line 113: vless://fedc…@196.240.125.227:8443 — TLS without explicit type
- Line 125: trojan://afb6…@66.212.28.12:3756 — TLS without explicit type
- Line 126: trojan://afb6…@66.212.28.12:8620 — TLS without explicit type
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
- Line 174: <non-node line> — unsupported line
- Line 68: vless://7df3…@151.245.92.73:443 — duplicate (fp ignored)
- Line 91: vless://7df3…@178.170.177.115:443 — duplicate (fp ignored)
- Line 93: vless://7df3…@178.170.177.195:443 — duplicate (fp ignored)
- Line 95: vless://7df3…@45.67.215.11:443 — duplicate (fp ignored)
- Line 97: vless://7df3…@45.67.215.217:443 — duplicate (fp ignored)
- Line 110: vless://f961…@196.240.125.226:8443 — duplicate (fp ignored)

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
