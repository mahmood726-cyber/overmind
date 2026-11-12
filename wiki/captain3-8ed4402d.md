# captain3

**Last verified:** 2026-11-12 03:25 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** d4a6a0484bd3d985 | **Risk:** high | **Math:** 10

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 3.8s | ....................                                                     [100%]
 |
| smoke | FAIL | 39.2s | py:evidence.glp1_adjudication.build_decisions: import timed out |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |
| numerical | SKIP | 0.0s | skipped |
| numerical_continuity | SKIP | 0.0s | skipped |

## Project

- **Path:** F:\captain3
- **Type:** python_tool
- **Stack:** python
- **Test command:** `python -m pytest tests/test_invalidation.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-09 | REJECT | 2/6 | 35.2s | 8de985407cd4d92f |
| 2026-11-10 | REJECT | 2/6 | 49.0s | ea8aaf7661f8f541 |
| 2026-11-12 | REJECT | 2/6 | 43.0s | d4a6a0484bd3d985 |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:evidence.glp1_adjudication.build_decisions: import timed out
py:evidence.ordered_contrast.blind_reading.orient_compare: dered_contrast\blind_reading\orient_compare.py", line 7, in <module>
    impo
