# overmind-hardening-wt

**Last verified:** 2026-11-22 06:45 UTC | **Verdict:** FAIL (All witnesses FAIL: test_suite, smoke)
**Bundle hash:** 28c177a592cb0132 | **Risk:** high | **Math:** 13

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | FAIL | 126.5s | Timed out after 120s |
| smoke | FAIL | 566.7s | py:evals.common: import timed out |
| semgrep | SKIP | 1.6s | skipped |
| pip_audit | SKIP | 0.4s | skipped |
| numerical | SKIP | 0.0s | skipped |
| numerical_continuity | SKIP | 1.2s | skipped |

## Project

- **Path:** C:\Projects\overmind-hardening-wt
- **Type:** python_tool
- **Stack:** python
- **Test command:** `python -m pytest tests/integration/test_cli_smoke.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-10 | UNVERIFIED | 2/6 | 21.3s | 75da246916254f36 |
| 2026-11-12 | UNVERIFIED | 2/6 | 18.7s | 1d9bb87b7b0c1b72 |
| 2026-11-14 | UNVERIFIED | 2/6 | 16.7s | 59e5b03a21529f87 |
| 2026-11-15 | UNVERIFIED | 2/6 | 18.2s | ad92d1f1e119379a |
| 2026-11-16 | UNVERIFIED | 2/6 | 16.7s | c7fe0eaa870ee811 |
| 2026-11-17 | UNVERIFIED | 2/6 | 14.3s | ba22fe7625a5321c |
| 2026-11-18 | UNVERIFIED | 2/6 | 28.9s | 7f0f7d32413b941b |
| 2026-11-19 | UNVERIFIED | 2/6 | 17.6s | bfdf8ea2a5a4e170 |
| 2026-11-21 | UNVERIFIED | 2/6 | 22.7s | 5404f6e0858856d1 |
| 2026-11-22 | FAIL | 2/6 | 696.2s | 28c177a592cb0132 |

## Notes

All witnesses FAIL: test_suite, smoke

**test_suite:** Timed out after 120s

**smoke:** py:evals.common: import timed out
py:evals.contract_impact: import timed out
py:evals.memory_recall: import timed out
py:evals.memory_retraction: import timed out
py:evals.quorum_decorrelation: import
