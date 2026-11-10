# retraction-gravity

**Last verified:** 2026-11-10 04:23 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** 9401fa223e3a818e | **Risk:** medium_high | **Math:** 6

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 2.0s | .                                                                        [100%]
 |
| smoke | FAIL | 23.7s | py:core.math: import timed out |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |

## Project

- **Path:** F:\retraction-gravity
- **Type:** hybrid_browser_analytics_app
- **Stack:** css, html, javascript, python
- **Test command:** `python -m pytest tests/test_portability_contracts.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-10 | REJECT | 2/4 | 25.7s | 9401fa223e3a818e |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:core.math: import timed out
js:app.js: import timed out
