# trial-transportability-atlas

**Last verified:** 2026-12-22 03:17 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** 04d45e621463e3ef | **Risk:** medium_high | **Math:** 4

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 2.6s | .......                                                                  [100%]
 |
| smoke | FAIL | 110.7s | py:src.trial_transportability_atlas: import timed out |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |

## Project

- **Path:** F:\Projects\trial-transportability-atlas
- **Type:** hybrid_browser_analytics_app
- **Stack:** css, javascript, python
- **Test command:** `python -m pytest tests/test_transportability_validation.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-12-12 | CERTIFIED | 2/4 | 35.6s | 2609347221e07296 |
| 2026-12-13 | CERTIFIED | 2/4 | 36.6s | 81c7fe90207610da |
| 2026-12-14 | CERTIFIED | 2/4 | 37.6s | 98db8bd8a5c82e0d |
| 2026-12-15 | CERTIFIED | 2/4 | 41.9s | ca6b1990ffc9e082 |
| 2026-12-16 | CERTIFIED | 2/4 | 53.4s | 3e14cbb53f655e12 |
| 2026-12-17 | CERTIFIED | 2/4 | 37.5s | 71a7e8919d20a7b6 |
| 2026-12-18 | CERTIFIED | 2/4 | 37.5s | c8c11b3d9b7f8743 |
| 2026-12-19 | CERTIFIED | 2/4 | 38.5s | 474f8e517895bf82 |
| 2026-12-20 | CERTIFIED | 2/4 | 58.2s | 0be5c09154d012be |
| 2026-12-22 | REJECT | 2/4 | 113.4s | 04d45e621463e3ef |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:src.trial_transportability_atlas: import timed out
py:src.trial_transportability_atlas.aact_bridge: import timed out
py:src.trial_transportability_atlas.aact_io: import timed out
