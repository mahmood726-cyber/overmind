# FragilityAtlas

**Last verified:** 2026-12-28 03:11 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** 396a071de4da1c9e | **Risk:** medium_high | **Math:** 4

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 4.5s | ...............                                                          [100%]
 |
| smoke | FAIL | 43.6s | py:generate_figures: import timed out |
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
| 2026-12-17 | CERTIFIED | 2/4 | 36.6s | 4ce6b3b8cc2924f3 |
| 2026-12-18 | REJECT | 2/4 | 41.8s | 3f1935847e862a93 |
| 2026-12-19 | CERTIFIED | 2/4 | 36.4s | 49ca14ca195ad082 |
| 2026-12-20 | REJECT | 2/4 | 45.3s | 0011f23463787253 |
| 2026-12-22 | REJECT | 2/4 | 181.3s | f22cefaa8584629b |
| 2026-12-23 | CERTIFIED | 2/4 | 37.5s | 5a416f1a62bbdb2a |
| 2026-12-24 | REJECT | 2/4 | 61.5s | 3432e281230d6993 |
| 2026-12-25 | REJECT | 2/4 | 47.8s | 2ba6e3d694712054 |
| 2026-12-26 | CERTIFIED | 2/4 | 35.5s | f8a1145964863e89 |
| 2026-12-28 | REJECT | 2/4 | 48.2s | 396a071de4da1c9e |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:generate_figures: import timed out
