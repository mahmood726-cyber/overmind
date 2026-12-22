# FragilityAtlas

**Last verified:** 2026-12-22 03:17 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** f22cefaa8584629b | **Risk:** medium_high | **Math:** 4

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 3.9s | ...............                                                          [100%]
 |
| smoke | FAIL | 177.4s | py:generate_figures: import timed out |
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
| 2026-12-12 | CERTIFIED | 2/4 | 34.4s | 439f25934f4b7974 |
| 2026-12-13 | CERTIFIED | 2/4 | 34.7s | 8384772ba3937f7e |
| 2026-12-14 | CERTIFIED | 2/4 | 34.4s | dc7c8642b5e6ab4c |
| 2026-12-15 | REJECT | 2/4 | 43.4s | c415fb133e3b363a |
| 2026-12-16 | REJECT | 2/4 | 46.1s | fd98571741f0dbac |
| 2026-12-17 | CERTIFIED | 2/4 | 36.6s | 4ce6b3b8cc2924f3 |
| 2026-12-18 | REJECT | 2/4 | 41.8s | 3f1935847e862a93 |
| 2026-12-19 | CERTIFIED | 2/4 | 36.4s | 49ca14ca195ad082 |
| 2026-12-20 | REJECT | 2/4 | 45.3s | 0011f23463787253 |
| 2026-12-22 | REJECT | 2/4 | 181.3s | f22cefaa8584629b |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:generate_figures: import timed out
py:src: import timed out
py:src.classifier: import timed out
py:src.corrections: import timed out
py:src.embed_dashboard_data: import timed out
py:src.pipeline: i
