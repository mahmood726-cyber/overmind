# captain2

**Last verified:** 2026-12-04 05:04 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** ff98f1606f50127d | **Risk:** high | **Math:** 7

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 16.4s | ....................                                                     [100%]
 |
| smoke | FAIL | 141.1s | py:evidence.glp1_adjudication.build_decisions: import timed out |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.8s | skipped |

## Project

- **Path:** F:\captain2
- **Type:** python_tool
- **Stack:** python
- **Test command:** `python -m pytest tests/test_invalidation.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-09 | REJECT | 2/4 | 30.3s | 051ea41977cccafb |
| 2026-11-10 | REJECT | 2/4 | 35.5s | 5460f6d8bb848917 |
| 2026-11-12 | REJECT | 2/4 | 25.5s | ee54d70a71f78e2c |
| 2026-11-19 | REJECT | 2/4 | 29.7s | 5acd50ff1cba9576 |
| 2026-11-27 | REJECT | 2/4 | 56.9s | 4b16c136d254d9c3 |
| 2026-12-04 | REJECT | 2/4 | 158.3s | ff98f1606f50127d |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:evidence.glp1_adjudication.build_decisions: import timed out
py:evidence.glp1_adjudication.compute_before_after: import timed out
py:evidence.ordered_contrast.blind_reading.orient_compare: dered_co
