# FragilityAtlas

**Last verified:** 2026-11-12 03:25 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** 1cabea50559e9b25 | **Risk:** medium_high | **Math:** 4

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 3.5s | ...............                                                          [100%]
 |
| smoke | FAIL | 39.9s | py:generate_figures: import timed out |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |

## Project

- **Path:** F:\FragilityAtlas
- **Type:** hybrid_browser_analytics_app
- **Stack:** css, html, javascript, python
- **Test command:** `python -m pytest tests/test_estimators.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-10 | REJECT | 2/4 | 176.9s | e438046458c2d816 |
| 2026-11-12 | REJECT | 2/4 | 43.4s | 1cabea50559e9b25 |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:generate_figures: import timed out
