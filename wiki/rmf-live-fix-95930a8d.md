# _rmf-live-fix

**Last verified:** 2026-11-09 03:35 UTC | **Verdict:** FAIL (Single witness: smoke FAIL)
**Bundle hash:** 182280ef3aaaa428 | **Risk:** high | **Math:** 20

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | SKIP | 1.7s | skipped |
| smoke | FAIL | 25.6s | py:generate_portfolio: on'))) |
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

## Notes

Single witness: smoke FAIL

**smoke:** py:generate_portfolio: on')))
                          ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'C:\\Projects\\LivingMA_Portfol
