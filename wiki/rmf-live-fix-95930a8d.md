# _rmf-live-fix

**Last verified:** 2026-11-12 03:25 UTC | **Verdict:** FAIL (Single witness: smoke FAIL)
**Bundle hash:** 5e2922b4b68c6b89 | **Risk:** high | **Math:** 20

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | SKIP | 2.4s | skipped |
| smoke | FAIL | 26.0s | py:generate_portfolio: on'))) |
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

## Notes

Single witness: smoke FAIL

**smoke:** py:generate_portfolio: on')))
                          ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'C:\\Projects\\LivingMA_Portfol
