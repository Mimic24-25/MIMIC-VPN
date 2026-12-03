# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 196
- Candidate VLESS/Trojan nodes: 163
- Duplicates: 2
- Invalid/unsupported lines: 30
- Excluded due to token in path: 0
- Syntax-valid entries written: 161
- Service lines preserved: 3

## Rejected entries

- Line 7: <non-node line> — unsupported line
- Line 9: <non-node line> — unsupported line
- Line 11: <non-node line> — unsupported line
- Line 12: <non-node line> — unsupported line
- Line 21: <non-node line> — unsupported line
- Line 22: <non-node line> — unsupported line
- Line 24: <non-node line> — unsupported line
- Line 26: <non-node line> — unsupported line
- Line 37: <non-node line> — unsupported line
- Line 46: trojan://G9Mt…@152.89.29.103:8443 — TLS without explicit type
- Line 74: <non-node line> — unsupported line
- Line 87: vless://3a45…@82.202.157.252:443 — TLS without explicit type
- Line 140: vless://f961…@196.240.125.18:8443 — TLS without explicit type
- Line 162: <non-node line> — unsupported line
- Line 163: <non-node line> — unsupported line
- Line 164: <non-node line> — unsupported line
- Line 165: <non-node line> — unsupported line
- Line 166: <non-node line> — unsupported line
- Line 167: <non-node line> — unsupported line
- Line 168: <non-node line> — unsupported line
- Line 169: <non-node line> — unsupported line
- Line 170: <non-node line> — unsupported line
- Line 171: <non-node line> — unsupported line
- Line 172: <non-node line> — unsupported line
- Line 173: <non-node line> — unsupported line
- Line 174: <non-node line> — unsupported line
- Line 175: <non-node line> — unsupported line
- Line 176: <non-node line> — unsupported line
- Line 186: vless://Soon…@v2ray.x0netbot.net:444 — invalid UUID
- Line 191: <non-node line> — unsupported line
- Line 82: vless://081f…@82.202.179.113:443 — duplicate (fp ignored)
- Line 128: vless://d6f8…@168.113.143.31:443 — duplicate (fp ignored)

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
