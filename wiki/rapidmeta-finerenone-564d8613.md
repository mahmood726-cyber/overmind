# rapidmeta-finerenone

**Last verified:** 2026-11-21 03:53 UTC | **Verdict:** FAIL (Single witness: smoke FAIL)
**Bundle hash:** 4d689278531a1de4 | **Risk:** high | **Math:** 20

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | SKIP | 2.1s | skipped |
| smoke | FAIL | 36.2s | py:generate_portfolio: ventory.json'))) |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |
| numerical | SKIP | 0.0s | skipped |
| numerical_continuity | SKIP | 0.0s | skipped |

## Project

- **Path:** F:\rapidmeta-finerenone
- **Type:** hybrid_browser_analytics_app
- **Stack:** css, html, javascript, python
- **Test command:** `python -m pytest tests/test_flagship_playwright_smoke.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-09 | FAIL | 1/6 | 32.9s | 7fc465d0c562d399 |
| 2026-11-10 | FAIL | 1/6 | 32.5s | a9fd4e3c1ed95403 |
| 2026-11-12 | FAIL | 1/6 | 32.4s | 2a8fbb2a4cc0108b |
| 2026-11-21 | FAIL | 1/6 | 38.3s | 4d689278531a1de4 |

## Notes

Single witness: smoke FAIL

**smoke:** py:generate_portfolio: ventory.json')))
                          ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'F:\\LivingMA_Portfol
