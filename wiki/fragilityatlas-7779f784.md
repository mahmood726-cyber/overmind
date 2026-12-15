# FragilityAtlas

**Last verified:** 2026-12-15 03:21 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** c415fb133e3b363a | **Risk:** medium_high | **Math:** 4

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 4.7s | ...............                                                          [100%]
 |
| smoke | FAIL | 38.7s | py:generate_figures: import timed out |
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
| 2026-11-21 | REJECT | 2/4 | 53.2s | 03adf13d8ab151be |
| 2026-11-30 | CERTIFIED | 2/4 | 36.7s | a096c8ed8e6ced26 |
| 2026-12-01 | CERTIFIED | 2/4 | 37.3s | 9f3b22e89fd1b4ca |
| 2026-12-02 | REJECT | 2/4 | 59.4s | 59855699be06a19f |
| 2026-12-03 | REJECT | 2/4 | 52.6s | 661aea2fbb97f20a |
| 2026-12-04 | REJECT | 2/4 | 92.1s | 1ef3af66f11031b4 |
| 2026-12-12 | CERTIFIED | 2/4 | 34.4s | 439f25934f4b7974 |
| 2026-12-13 | CERTIFIED | 2/4 | 34.7s | 8384772ba3937f7e |
| 2026-12-14 | CERTIFIED | 2/4 | 34.4s | dc7c8642b5e6ab4c |
| 2026-12-15 | REJECT | 2/4 | 43.4s | c415fb133e3b363a |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:generate_figures: import timed out
