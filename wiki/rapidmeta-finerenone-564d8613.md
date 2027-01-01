# rapidmeta-finerenone

**Last verified:** 2027-01-01 06:53 UTC | **Verdict:** FAIL (Single witness: smoke FAIL)
**Bundle hash:** 8a064e328267a8d2 | **Risk:** high | **Math:** 20

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | SKIP | 48.8s | skipped |
| smoke | FAIL | 46.5s | py:generate_portfolio: ventory.json'))) |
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
| 2026-11-30 | FAIL | 1/6 | 32.3s | 06665d16daba6d76 |
| 2026-12-08 | FAIL | 1/6 | 53.1s | 647ac37c615b533e |
| 2026-12-16 | FAIL | 1/6 | 89.8s | 6c17d7dda80b5b78 |
| 2026-12-24 | FAIL | 1/6 | 38.4s | 1677b20435c9b988 |
| 2027-01-01 | FAIL | 1/6 | 95.3s | 8a064e328267a8d2 |

## Notes

Single witness: smoke FAIL

**smoke:** py:generate_portfolio: ventory.json')))
                          ~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'F:\\LivingMA_Portfol
