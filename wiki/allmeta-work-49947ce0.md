# allmeta-work

**Last verified:** 2026-12-16 04:34 UTC | **Verdict:** FAIL (All witnesses FAIL: test_suite, smoke)
**Bundle hash:** 1cb7001ac94f640a | **Risk:** high | **Math:** 20

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | FAIL | 133.0s | Timed out after 120s |
| smoke | FAIL | 232.0s | py:audit: import timed out |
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
| 2026-11-14 | UNVERIFIED | 2/6 | 19.0s | 1dda172cd9095f99 |
| 2026-11-15 | UNVERIFIED | 2/6 | 51.9s | 55408787584108f6 |
| 2026-11-16 | UNVERIFIED | 2/6 | 11.9s | 8272ffee56986ca8 |
| 2026-11-17 | UNVERIFIED | 2/6 | 19.4s | d4f3a2d62b94adc7 |
| 2026-11-18 | REJECT | 2/6 | 70.9s | 4d939a5f8d37b0ba |
| 2026-11-19 | UNVERIFIED | 2/6 | 17.2s | a42576e55247d9bf |
| 2026-12-13 | UNVERIFIED | 2/6 | 13.4s | 4e6b3044bec71901 |
| 2026-12-14 | UNVERIFIED | 2/6 | 16.3s | 1b9c59cc5884dc07 |
| 2026-12-15 | UNVERIFIED | 2/6 | 9.6s | 5e9bde365ad592d5 |
| 2026-12-16 | FAIL | 2/6 | 365.1s | 1cb7001ac94f640a |

## Notes

All witnesses FAIL: test_suite, smoke

**test_suite:** Timed out after 120s

**smoke:** py:audit: import timed out
py:audit.classifier: import timed out
py:audit.render: import timed out
py:audit.runtime_health: import timed out
py:dosehtml.consolidate_files: import timed out
py:evidence
