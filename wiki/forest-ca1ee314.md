# forest

**Last verified:** 2026-11-10 04:23 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** 76ddf475541f0d99 | **Risk:** high | **Math:** 10

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 99.0s | ....................                                                     [100%]
 |
| smoke | FAIL | 108.4s | py:evidence.glp1_adjudication.build_decisions: import timed out |
| semgrep | SKIP | 0.1s | skipped |
| pip_audit | SKIP | 0.3s | skipped |
| numerical | SKIP | 0.0s | skipped |
| numerical_continuity | SKIP | 0.2s | skipped |

## Project

- **Path:** F:\forest
- **Type:** python_tool
- **Stack:** python
- **Test command:** `python -m pytest tests/test_invalidation.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-09 | REJECT | 2/6 | 30.4s | 50c7735d7ee48d74 |
| 2026-11-10 | REJECT | 2/6 | 208.0s | 76ddf475541f0d99 |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:evidence.glp1_adjudication.build_decisions: import timed out
py:evidence.glp1_adjudication.compute_before_after: import timed out
py:evidence.ordered_contrast.blind_reading.orient_compare: dered_co
