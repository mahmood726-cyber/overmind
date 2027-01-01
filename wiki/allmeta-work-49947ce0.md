# allmeta-work

**Last verified:** 2027-01-01 06:53 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** 936d6f5cfc96ac8b | **Risk:** high | **Math:** 20

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 3.7s | ..                                                                       [100%]
 |
| smoke | FAIL | 53.3s | py:screen.tools.train_rct_classifier: import timed out |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |
| numerical | SKIP | 0.0s | skipped |
| numerical_continuity | SKIP | 0.0s | skipped |

## Project

- **Path:** C:\Projects\allmeta-work
- **Type:** browser_app
- **Stack:** css, html, javascript
- **Test command:** `python -m pytest tests/test_ipd_meta_pro_tau2_parity.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-12-15 | UNVERIFIED | 2/6 | 9.6s | 5e9bde365ad592d5 |
| 2026-12-16 | FAIL | 2/6 | 365.1s | 1cb7001ac94f640a |
| 2026-12-24 | UNVERIFIED | 2/6 | 18.1s | 359bf5ab5533bdad |
| 2026-12-25 | UNVERIFIED | 2/6 | 15.9s | c21b1a63c84b0e05 |
| 2026-12-26 | UNVERIFIED | 2/6 | 17.5s | 54cdca866be6da08 |
| 2026-12-28 | UNVERIFIED | 2/6 | 19.2s | 08fb8cf668da4247 |
| 2026-12-29 | UNVERIFIED | 2/6 | 13.8s | cc68d71065a510ac |
| 2026-12-30 | UNVERIFIED | 2/6 | 9.7s | 7a674b8777691cf8 |
| 2026-12-31 | UNVERIFIED | 2/6 | 11.2s | 22ae192d70086f6c |
| 2027-01-01 | REJECT | 2/6 | 57.1s | 936d6f5cfc96ac8b |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:screen.tools.train_rct_classifier: import timed out
