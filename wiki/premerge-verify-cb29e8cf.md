# _premerge-verify

**Last verified:** 2026-11-22 06:45 UTC | **Verdict:** FAIL (All witnesses FAIL: test_suite, smoke)
**Bundle hash:** bf126464a34d4543 | **Risk:** high | **Math:** 13

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | FAIL | 124.5s | Timed out after 120s |
| smoke | FAIL | 663.3s | py:evals: import timed out |
| semgrep | SKIP | 2.4s | skipped |
| pip_audit | SKIP | 0.1s | skipped |
| numerical | SKIP | 0.0s | skipped |
| numerical_continuity | SKIP | 0.6s | skipped |

## Project

- **Path:** C:\Projects\_premerge-verify
- **Type:** python_tool
- **Stack:** python
- **Test command:** `python -m pytest tests/integration/test_cli_smoke.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-10 | UNVERIFIED | 2/6 | 23.8s | a8ecde43a41c02c4 |
| 2026-11-12 | UNVERIFIED | 2/6 | 24.0s | b7aee6a2712c4d1d |
| 2026-11-14 | UNVERIFIED | 2/6 | 23.4s | 55f0f614eed1fcdd |
| 2026-11-15 | UNVERIFIED | 2/6 | 28.8s | f677d2d4bbc9b657 |
| 2026-11-16 | UNVERIFIED | 2/6 | 22.1s | 78d757375d8a7577 |
| 2026-11-17 | UNVERIFIED | 2/6 | 19.6s | c4fb855e860b86f1 |
| 2026-11-18 | UNVERIFIED | 2/6 | 45.9s | 1e8e97308bb71365 |
| 2026-11-19 | UNVERIFIED | 2/6 | 23.7s | de5ddf3791a43c5a |
| 2026-11-21 | UNVERIFIED | 2/6 | 28.3s | e37a98a218c67643 |
| 2026-11-22 | FAIL | 2/6 | 790.9s | bf126464a34d4543 |

## Notes

All witnesses FAIL: test_suite, smoke

**test_suite:** Timed out after 120s

**smoke:** py:evals: import timed out
py:evals.cluster_delta_skip: import timed out
py:evals.cluster_dispatch: import timed out
py:evals.contract_impact: import timed out
py:evals.datasets: import timed out
py:e
