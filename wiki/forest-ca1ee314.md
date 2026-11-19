# forest

**Last verified:** 2026-11-19 03:46 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** ae159bf36ec5f3a6 | **Risk:** high | **Math:** 10

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 4.1s | ....................                                                     [100%]
 |
| smoke | FAIL | 38.2s | py:evidence.glp1_adjudication.build_decisions: import timed out |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |
| numerical | SKIP | 0.0s | skipped |
| numerical_continuity | SKIP | 0.0s | skipped |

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
| 2026-11-12 | REJECT | 2/6 | 29.6s | 318ab349b22dc2a7 |
| 2026-11-19 | REJECT | 2/6 | 42.3s | ae159bf36ec5f3a6 |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:evidence.glp1_adjudication.build_decisions: import timed out
py:evidence.ordered_contrast.blind_reading.orient_compare: dered_contrast\blind_reading\orient_compare.py", line 7, in <module>
    impo
