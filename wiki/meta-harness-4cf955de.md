# meta-harness

**Last verified:** 2026-11-09 03:35 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** 77c87361abf1cb16 | **Risk:** high | **Math:** 10

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 4.1s | ....................                                                     [100%]
 |
| smoke | FAIL | 28.4s | py:audit.external.review18.audit: dit |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |
| numerical | SKIP | 0.0s | skipped |
| numerical_continuity | SKIP | 0.0s | skipped |

## Project

- **Path:** C:\Projects\_int\meta-harness
- **Type:** python_tool
- **Stack:** python
- **Test command:** `python -m pytest tests/test_invalidation.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-09 | REJECT | 2/6 | 32.5s | 77c87361abf1cb16 |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:audit.external.review18.audit: dit
  File "C:\Projects\_int\meta-harness\audit\external\review18\audit.py", line 20, in <module>
    from rob2_excerpt import _outcome_match_detail
ModuleNotFoundErr
