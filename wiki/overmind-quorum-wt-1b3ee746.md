# overmind-quorum-wt

**Last verified:** 2026-11-22 06:45 UTC | **Verdict:** FAIL (All witnesses FAIL: test_suite, smoke)
**Bundle hash:** a2350b674bf53de6 | **Risk:** high | **Math:** 13

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | FAIL | 129.7s | Timed out after 120s |
| smoke | FAIL | 676.9s | py:evals: import timed out |
| semgrep | SKIP | 3.1s | skipped |
| pip_audit | SKIP | 0.0s | skipped |
| numerical | SKIP | 0.0s | skipped |
| numerical_continuity | SKIP | 0.0s | skipped |

## Project

- **Path:** C:\Projects\overmind-quorum-wt
- **Type:** python_tool
- **Stack:** python
- **Test command:** `python -m pytest tests/integration/test_cli_smoke.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-10 | UNVERIFIED | 2/6 | 17.4s | 35fe63170e27b005 |
| 2026-11-12 | UNVERIFIED | 2/6 | 16.6s | ce54ccd07bb845c3 |
| 2026-11-14 | UNVERIFIED | 2/6 | 16.7s | 76ccb51e9d0dd643 |
| 2026-11-15 | UNVERIFIED | 2/6 | 17.8s | f78be7e5c14b1b1e |
| 2026-11-16 | UNVERIFIED | 2/6 | 23.8s | bc2410356520a0ad |
| 2026-11-17 | UNVERIFIED | 2/6 | 12.8s | 7dd4fa8a4934da3e |
| 2026-11-18 | UNVERIFIED | 2/6 | 34.4s | 6aa815fb0d0baeef |
| 2026-11-19 | UNVERIFIED | 2/6 | 18.4s | 7eacc503c277bf72 |
| 2026-11-21 | UNVERIFIED | 2/6 | 22.6s | 4055f6d7def89760 |
| 2026-11-22 | FAIL | 2/6 | 809.6s | a2350b674bf53de6 |

## Notes

All witnesses FAIL: test_suite, smoke

**test_suite:** Timed out after 120s

**smoke:** py:evals: import timed out
py:evals.cluster_delta_skip: import timed out
py:evals.cluster_dispatch: import timed out
py:evals.common: import timed out
py:evals.datasets: import timed out
py:evals.data
