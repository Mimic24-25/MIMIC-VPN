# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 193
- Candidate VLESS/Trojan nodes: 153
- Duplicates: 2
- Invalid/unsupported lines: 37
- Excluded due to token in path: 0
- Syntax-valid entries written: 151
- Service lines preserved: 3

## Rejected entries

- Line 7: <non-node line> — unsupported line
- Line 12: <non-node line> — unsupported line
- Line 26: <non-node line> — unsupported line
- Line 33: <non-node line> — unsupported line
- Line 38: <non-node line> — unsupported line
- Line 41: <non-node line> — unsupported line
- Line 47: vless://6415…@89.125.112.172:443 — TLS without explicit type
- Line 50: vless://9f2a…@88.216.70.70:443 — TLS without explicit type
- Line 54: <non-node line> — unsupported line
- Line 77: vless://9f2a…@50.7.169.245:443 — TLS without explicit type
- Line 87: <non-node line> — unsupported line
- Line 88: <non-node line> — unsupported line
- Line 93: vless://0ae5…@188.130.231.33:8508 — TLS without explicit type
- Line 105: vless://6415…@37.235.220.1:443 — TLS without explicit type
- Line 106: vless://6415…@37.235.243.133:443 — TLS without explicit type
- Line 140: vless://fedc…@196.240.125.229:8443 — TLS without explicit type
- Line 147: trojan://afb6…@66.212.28.12:3756 — TLS without explicit type
- Line 148: trojan://afb6…@66.212.28.12:8620 — TLS without explicit type
- Line 151: trojan://ca71…@157.254.38.210:20003 — TLS without explicit type
- Line 158: <non-node line> — unsupported line
- Line 159: <non-node line> — unsupported line
- Line 160: <non-node line> — unsupported line
- Line 161: <non-node line> — unsupported line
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
- Line 181: trojan://3T6z…@136.176.67.243:8443 — TLS without explicit type
- Line 185: vless://6415…@194.58.222.142:443 — TLS without explicit type
- Line 191: <non-node line> — unsupported line
- Line 123: vless://f961…@196.240.125.18:8443 — duplicate (fp ignored)
- Line 139: vless://fedc…@196.240.125.227:8443 — duplicate (fp ignored)

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
