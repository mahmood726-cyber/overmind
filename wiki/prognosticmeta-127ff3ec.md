# PrognosticMeta

**Last verified:** 2026-11-22 06:45 UTC | **Verdict:** FAIL (All witnesses FAIL: test_suite, smoke)
**Bundle hash:** 7c7084a1cabb9e5c | **Risk:** high | **Math:** 20

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | FAIL | 122.3s | Timed out after 120s |
| smoke | FAIL | 309.0s | js:js/advanced-methods.js: import timed out |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |
| numerical | SKIP | 0.0s | skipped |
| numerical_continuity | SKIP | 0.0s | skipped |

## Project

- **Path:** F:\PrognosticMeta
- **Type:** browser_app
- **Stack:** css, html, javascript
- **Test command:** `python -m pytest tests/test_portability_contracts.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-10 | UNVERIFIED | 2/6 | 4.8s | cbc72dd6a50af252 |
| 2026-11-12 | UNVERIFIED | 2/6 | 3.6s | 112fd12b1279b21e |
| 2026-11-14 | UNVERIFIED | 2/6 | 3.6s | 657e62c99a32caaf |
| 2026-11-15 | UNVERIFIED | 2/6 | 5.6s | 43b7404160bc9d06 |
| 2026-11-16 | UNVERIFIED | 2/6 | 3.7s | cdc0fbfd9498236f |
| 2026-11-17 | UNVERIFIED | 2/6 | 4.3s | f065a42092934728 |
| 2026-11-18 | UNVERIFIED | 2/6 | 43.9s | f1ab99fead3d6d3d |
| 2026-11-19 | UNVERIFIED | 2/6 | 4.1s | 5ff6fd079421e5c0 |
| 2026-11-21 | UNVERIFIED | 2/6 | 6.6s | 3a70eb6123d65c97 |
| 2026-11-22 | FAIL | 2/6 | 431.3s | 7c7084a1cabb9e5c |

## Notes

All witnesses FAIL: test_suite, smoke

**test_suite:** Timed out after 120s

**smoke:** js:js/advanced-methods.js: import timed out
js:js/advanced-viz.js: import timed out
js:js/app.js: import timed out
js:js/async-analysis.js: import timed out
js:js/bayesian.js: import timed out
js:js/c
