# FragilityAtlas

**Last verified:** 2026-11-10 04:23 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** e438046458c2d816 | **Risk:** medium_high | **Math:** 4

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 50.0s | ...............                                                          [100%]
 |
| smoke | FAIL | 126.5s | py:generate_figures: import timed out |
| semgrep | SKIP | 0.1s | skipped |
| pip_audit | SKIP | 0.3s | skipped |

## Project

- **Path:** F:\FragilityAtlas
- **Type:** hybrid_browser_analytics_app
- **Stack:** css, html, javascript, python
- **Test command:** `python -m pytest tests/test_estimators.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-10 | REJECT | 2/4 | 176.9s | e438046458c2d816 |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:generate_figures: import timed out
py:src.classifier: import timed out
py:src.estimators: import timed out
py:src.loader: import timed out
py:src.pipeline: import timed out
py:populate_manuscript: 
