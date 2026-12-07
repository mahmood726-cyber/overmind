# allmeta-est-v3

**Last verified:** 2026-12-07 03:14 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** 6ad7ff31755a745e | **Risk:** high | **Math:** 15

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 4.5s | ..                                                                       [100%]
 |
| smoke | FAIL | 22.1s | py:screen.tools.train_rct_classifier: import timed out |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |
| numerical | SKIP | 0.0s | skipped |
| numerical_continuity | SKIP | 0.0s | skipped |

## Project

- **Path:** C:\Projects\allmeta-est-v3
- **Type:** browser_app
- **Stack:** css, html, javascript
- **Test command:** `python -m pytest tests/test_ipd_meta_pro_tau2_parity.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-23 | UNVERIFIED | 2/6 | 61.5s | 63aa1d3ea2ce6a18 |
| 2026-11-24 | UNVERIFIED | 2/6 | 34.9s | 6879f762c9139145 |
| 2026-11-26 | UNVERIFIED | 2/6 | 21.5s | 8b78dba5f7586f0c |
| 2026-11-27 | UNVERIFIED | 2/6 | 46.3s | 12e7ccfab7f31e2f |
| 2026-11-30 | UNVERIFIED | 2/6 | 8.0s | f829381a0d46b2a5 |
| 2026-12-01 | UNVERIFIED | 2/6 | 13.0s | bb3207165c17be60 |
| 2026-12-02 | UNVERIFIED | 2/6 | 14.8s | 103908703a1ab37b |
| 2026-12-03 | UNVERIFIED | 2/6 | 18.1s | 32ec08b7b6b1e621 |
| 2026-12-04 | UNVERIFIED | 2/6 | 21.6s | 3eeaa44da333bece |
| 2026-12-07 | REJECT | 2/6 | 26.6s | 6ad7ff31755a745e |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:screen.tools.train_rct_classifier: import timed out
