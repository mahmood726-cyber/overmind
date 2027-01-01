# _rmf-live-fix

**Last verified:** 2027-01-01 06:53 UTC | **Verdict:** FAIL (Single witness: smoke FAIL)
**Bundle hash:** 3c8c24a4b927504e | **Risk:** high | **Math:** 20

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | SKIP | 2.3s | skipped |
| smoke | FAIL | 24.8s | py:generate_portfolio: on'))) |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |
| numerical | SKIP | 0.0s | skipped |
| numerical_continuity | SKIP | 0.0s | skipped |

## Project

- **Path:** C:\Projects\_rmf-live-fix
- **Type:** hybrid_browser_analytics_app
- **Stack:** css, html, javascript, python
- **Test command:** `python -m pytest tests/test_flagship_playwright_smoke.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-09 | FAIL | 1/6 | 27.3s | 182280ef3aaaa428 |
| 2026-11-10 | FAIL | 1/6 | 27.5s | 2ebcee47b3ff0f3a |
| 2026-11-12 | FAIL | 1/6 | 28.4s | 5e2922b4b68c6b89 |
| 2026-11-21 | FAIL | 1/6 | 33.6s | 243ddbc17a924e38 |
| 2026-11-30 | FAIL | 1/6 | 26.5s | f8309b8294fc7823 |
| 2026-12-08 | FAIL | 1/6 | 35.2s | d09b514d679a9f71 |
| 2026-12-16 | FAIL | 1/6 | 38.8s | 3059258865363c80 |
| 2026-12-24 | FAIL | 1/6 | 32.4s | a17d6bd2c9e55081 |
| 2027-01-01 | FAIL | 1/6 | 27.1s | 3c8c24a4b927504e |

## Notes

Single witness: smoke FAIL

**smoke:** py:generate_portfolio: on')))
                          ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'C:\\Projects\\LivingMA_Portfol
