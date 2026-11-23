# trial-transportability-atlas

**Last verified:** 2026-11-23 03:28 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** 50a260f35337ea83 | **Risk:** medium_high | **Math:** 4

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 16.0s | .......                                                                  [100%]
 |
| smoke | FAIL | 200.6s | py:src.trial_transportability_atlas.effect_derivation: import timed out |
| semgrep | SKIP | 0.1s | skipped |
| pip_audit | SKIP | 0.0s | skipped |

## Project

- **Path:** F:\Projects\trial-transportability-atlas
- **Type:** hybrid_browser_analytics_app
- **Stack:** css, javascript, python
- **Test command:** `python -m pytest tests/test_transportability_validation.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-12 | CERTIFIED | 2/4 | 51.6s | 64ca5c359afc94f5 |
| 2026-11-14 | CERTIFIED | 2/4 | 47.1s | 5c3e4f71a6c0288b |
| 2026-11-15 | CERTIFIED | 2/4 | 54.7s | 65780b1157433e05 |
| 2026-11-16 | CERTIFIED | 2/4 | 54.9s | 57eccb5106489ef7 |
| 2026-11-17 | CERTIFIED | 2/4 | 45.5s | 5ed716afa9dc156e |
| 2026-11-18 | CERTIFIED | 2/4 | 66.1s | 405765fe7f424f7f |
| 2026-11-19 | CERTIFIED | 2/4 | 45.5s | 72a5efe29b7113c0 |
| 2026-11-21 | CERTIFIED | 2/4 | 67.4s | 8bd01d2bbe0da79a |
| 2026-11-22 | CERTIFIED | 2/4 | 126.2s | 584caa814179c586 |
| 2026-11-23 | REJECT | 2/4 | 216.7s | 50a260f35337ea83 |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:src.trial_transportability_atlas.effect_derivation: import timed out
py:src.trial_transportability_atlas.effect_normalization: import timed out
