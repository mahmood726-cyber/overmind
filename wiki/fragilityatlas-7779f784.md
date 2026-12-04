# FragilityAtlas

**Last verified:** 2026-12-04 05:04 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** 1ef3af66f11031b4 | **Risk:** medium_high | **Math:** 4

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 17.8s | ...............                                                          [100%]
 |
| smoke | FAIL | 73.4s | py:generate_figures: import timed out |
| semgrep | SKIP | 0.9s | skipped |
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
| 2026-11-14 | REJECT | 2/4 | 45.6s | 0179c30635d329b4 |
| 2026-11-21 | REJECT | 2/4 | 53.2s | 03adf13d8ab151be |
| 2026-11-30 | CERTIFIED | 2/4 | 36.7s | a096c8ed8e6ced26 |
| 2026-12-01 | CERTIFIED | 2/4 | 37.3s | 9f3b22e89fd1b4ca |
| 2026-12-02 | REJECT | 2/4 | 59.4s | 59855699be06a19f |
| 2026-12-03 | REJECT | 2/4 | 52.6s | 661aea2fbb97f20a |
| 2026-12-04 | REJECT | 2/4 | 92.1s | 1ef3af66f11031b4 |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:generate_figures: import timed out
py:src.pipeline: import timed out
