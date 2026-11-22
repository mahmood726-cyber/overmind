# overmind-memrecall-wt

**Last verified:** 2026-11-22 06:45 UTC | **Verdict:** FAIL (All witnesses FAIL: test_suite, smoke)
**Bundle hash:** 28bf2ff2790c7c49 | **Risk:** high | **Math:** 13

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | FAIL | 123.7s | Timed out after 120s |
| smoke | FAIL | 625.6s | py:evals: import timed out |
| semgrep | SKIP | 5.2s | skipped |
| pip_audit | SKIP | 0.0s | skipped |
| numerical | SKIP | 0.0s | skipped |
| numerical_continuity | SKIP | 0.1s | skipped |

## Project

- **Path:** C:\Projects\overmind-memrecall-wt
- **Type:** python_tool
- **Stack:** python
- **Test command:** `python -m pytest tests/integration/test_cli_smoke.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-10 | UNVERIFIED | 2/6 | 24.4s | 2aebe5f49d7bbac0 |
| 2026-11-12 | UNVERIFIED | 2/6 | 23.9s | d2582e4e5a22a77c |
| 2026-11-14 | UNVERIFIED | 2/6 | 24.5s | a699c9eead87e0ac |
| 2026-11-15 | UNVERIFIED | 2/6 | 25.7s | df6edd46a87418cc |
| 2026-11-16 | UNVERIFIED | 2/6 | 28.2s | 502689574bcc97d9 |
| 2026-11-17 | UNVERIFIED | 2/6 | 20.9s | b2d4bd6a530604ac |
| 2026-11-18 | UNVERIFIED | 2/6 | 37.5s | 0494b14ae646cc95 |
| 2026-11-19 | UNVERIFIED | 2/6 | 29.9s | 41489e5d9a14faee |
| 2026-11-21 | UNVERIFIED | 2/6 | 35.3s | 034f871d4e6f2f91 |
| 2026-11-22 | FAIL | 2/6 | 754.6s | 28bf2ff2790c7c49 |

## Notes

All witnesses FAIL: test_suite, smoke

**test_suite:** Timed out after 120s

**smoke:** py:evals: import timed out
py:evals.cluster_delta_skip: import timed out
py:evals.cluster_dispatch: import timed out
py:evals.engine_routing: import timed out
py:evals.judge_cot_goldenset: import time
