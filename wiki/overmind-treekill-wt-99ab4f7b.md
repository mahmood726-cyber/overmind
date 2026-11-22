# overmind-treekill-wt

**Last verified:** 2026-11-22 06:45 UTC | **Verdict:** FAIL (All witnesses FAIL: test_suite, smoke)
**Bundle hash:** 7ce0c45cd5593bf4 | **Risk:** high | **Math:** 13

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | FAIL | 123.8s | Timed out after 120s |
| smoke | FAIL | 361.8s | py:evals.engine_routing: import timed out |
| semgrep | SKIP | 0.4s | skipped |
| pip_audit | SKIP | 0.0s | skipped |
| numerical | SKIP | 0.0s | skipped |
| numerical_continuity | SKIP | 0.0s | skipped |

## Project

- **Path:** C:\Projects\overmind-treekill-wt
- **Type:** python_tool
- **Stack:** python
- **Test command:** `python -m pytest tests/integration/test_cli_smoke.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-10 | UNVERIFIED | 2/6 | 17.1s | a3da3b18136f06f3 |
| 2026-11-12 | UNVERIFIED | 2/6 | 17.7s | c1cb372e6907748f |
| 2026-11-14 | UNVERIFIED | 2/6 | 17.0s | dd6b8b20b1a4249d |
| 2026-11-15 | UNVERIFIED | 2/6 | 18.4s | a1bd4f6eb396caf2 |
| 2026-11-16 | UNVERIFIED | 2/6 | 15.5s | 0c56e7d3d21092ec |
| 2026-11-17 | UNVERIFIED | 2/6 | 12.9s | 8b8636702add3599 |
| 2026-11-18 | UNVERIFIED | 2/6 | 29.2s | 7ba6ea2dfad8325e |
| 2026-11-19 | UNVERIFIED | 2/6 | 19.2s | 6ddf727c387aea5f |
| 2026-11-21 | UNVERIFIED | 2/6 | 22.1s | 6a885f577e4520ea |
| 2026-11-22 | FAIL | 2/6 | 486.0s | 7ce0c45cd5593bf4 |

## Notes

All witnesses FAIL: test_suite, smoke

**test_suite:** Timed out after 120s

**smoke:** py:evals.engine_routing: import timed out
py:evals.judge_cot_goldenset: import timed out
py:evals.judge_masterkey: import timed out
py:evals.memory_recall: import timed out
py:evals.memory_retraction:
