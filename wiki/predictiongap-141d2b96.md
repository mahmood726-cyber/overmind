# PredictionGap

**Last verified:** 2026-12-04 05:04 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** 91d4badb012ff927 | **Risk:** medium_high | **Math:** 4

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 30.5s | ......................                                                   [100%]
 |
| smoke | FAIL | 28.6s | py:generate_figures: import timed out |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |

## Project

- **Path:** F:\PredictionGap
- **Type:** hybrid_browser_analytics_app
- **Stack:** css, html, javascript, python
- **Test command:** `python -m pytest tests/test_pipeline.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-22 | CERTIFIED | 2/4 | 42.9s | 6d9233b87bb09a02 |
| 2026-11-23 | CERTIFIED | 2/4 | 50.3s | e2ce6dfb0f32815a |
| 2026-11-24 | CERTIFIED | 2/4 | 31.1s | 833bdae257a47f0a |
| 2026-11-26 | CERTIFIED | 2/4 | 27.0s | b21c84f83e765c25 |
| 2026-11-27 | CERTIFIED | 2/4 | 28.9s | 905595d8ac4ffea3 |
| 2026-11-30 | CERTIFIED | 2/4 | 15.7s | 975acece9b18893c |
| 2026-12-01 | CERTIFIED | 2/4 | 17.8s | 0b1ab086523fe508 |
| 2026-12-02 | CERTIFIED | 2/4 | 29.4s | dbdcb4142e7e422f |
| 2026-12-03 | CERTIFIED | 2/4 | 25.4s | e31e2ec0e1a4aaea |
| 2026-12-04 | REJECT | 2/4 | 59.1s | 91d4badb012ff927 |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:generate_figures: import timed out
