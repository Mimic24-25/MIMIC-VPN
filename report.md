# MIMIC-VPN static validation report

> Syntax validation only. No proxy was contacted; entries are NOT confirmed working.

## Summary

- Input lines: 182
- Candidate VLESS/Trojan nodes: 149
- Duplicates: 3
- Invalid/unsupported lines: 30
- Excluded due to token in path: 1
- Syntax-valid entries written: 145
- Service lines preserved: 3

## Rejected entries

- Line 4: vless://b2c5…@103.215.239.195:443 — TLS without explicit type
- Line 7: <non-node line> — unsupported line
- Line 8: vless://26f1…@31.76.69.96:443 — TLS without explicit type
- Line 10: <non-node line> — unsupported line
- Line 17: <non-node line> — unsupported line
- Line 19: <non-node line> — unsupported line
- Line 21: <non-node line> — unsupported line
- Line 24: <non-node line> — unsupported line
- Line 25: <non-node line> — unsupported line
- Line 29: <non-node line> — unsupported line
- Line 30: <non-node line> — unsupported line
- Line 51: <non-node line> — unsupported line
- Line 130: vless://f961…@196.240.125.226:8443 — TLS without explicit type
- Line 134: vless://fedc…@196.240.125.227:8443 — TLS without explicit type
- Line 142: <non-node line> — unsupported line
- Line 143: <non-node line> — unsupported line
- Line 144: <non-node line> — unsupported line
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
- Line 178: <non-node line> — unsupported line
- Line 96: vless://330d…@82.202.177.182:443 — duplicate (fp ignored)
- Line 129: vless://f961…@196.240.125.18:8443 — duplicate (fp ignored)
- Line 173: vless://c00e…@80.13.135.11:2083 — duplicate (fp ignored)
- Line 32: vless://2be1…@144.31.164.204:443 — path contains token=; excluded from output

## Security notes

- Credentials are never printed; identifiers are masked.
- A token= query in path is reported and excluded from the generated file.
- mimic-vpn.txt is read-only and is never overwritten.
- No latency, exit-IP, country, or availability test is performed.
