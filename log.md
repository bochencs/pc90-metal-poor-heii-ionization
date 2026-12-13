# Reproduction log · PC-000090

2026-12-13 · CPython 3.13.13 · standard library

The energy transform was chosen from the slope of the endpoint spectrum. After reproducing the 512-bin score, a search over tick boundaries suggested two smaller grids. The exclusions in `Proof.md` certify their respective minima without relying on the search.

| Directory | Index ticks | Energy bins | Rectangles | JSON bytes | Official score |
|---|---|---:|---:|---:|---:|
| `scout` | 1550, 1650, 1690, 1699, 1700 | 512 | 2048 | 4154 | −3405 |
| `min-energy` | 1550, 1650, 1690, 1699, 1700 | 406 | 1624 | 3309 | −3405 |
| `submission` | 1550, 1682, 1698, 1700 | 417 | 1251 | 3391 | −3405 |

All three were run separately through the unmodified checker. Each returned `valid: true`, `milestone: L3`, `improves_record: true`. `check_output.txt` is the primary run's verbatim stdout. `verify_optimality.py --comparisons` also checked the three grids by rational bounds independent of the official 40-digit arithmetic.

Official input fingerprints (SHA-256):

```text
0210c7b14fb969aa09142a4c76bec363397c1fe10207cd2b5d102c70c5a1c9c8  tests/verifier/check.py
6059267feb124fb21c41998d6b76ab23e9d9378a3856e524f89b8673e7adc832  tests/verifier/records.json
```
