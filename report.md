# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 161
- Candidate VLESS/Trojan nodes: 128
- Duplicates: 3
- Invalid/unsupported lines: 30
- Excluded due to token in path: 0
- Syntax-valid entries written: 125
- Service lines preserved: 3

## Rejected entries

- Line 7: <non-node line> — unsupported line
- Line 8: <non-node line> — unsupported line
- Line 10: <non-node line> — unsupported line
- Line 20: <non-node line> — unsupported line
- Line 26: <non-node line> — unsupported line
- Line 30: <non-node line> — unsupported line
- Line 31: <non-node line> — unsupported line
- Line 48: <non-node line> — unsupported line
- Line 69: <non-node line> — unsupported line
- Line 115: vless://f961…@196.240.125.226:8443 — TLS without explicit type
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
- Line 153: <non-node line> — unsupported line
- Line 155: <non-node line> — unsupported line
- Line 156: <non-node line> — unsupported line
- Line 75: vless://008b…@82.202.177.107:443 — duplicate (fp ignored)
- Line 83: vless://8358…@168.113.184.192:444 — duplicate (fp ignored)
- Line 92: vless://b657…@cobblestone.merlano.monster:443 — duplicate (fp ignored)

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
