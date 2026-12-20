# captain3

**Last verified:** 2026-12-20 03:21 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** 7357dc753f140a1c | **Risk:** high | **Math:** 10

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 14.4s | ....................                                                     [100%]
 |
| smoke | FAIL | 38.3s | py:evidence.glp1_adjudication.build_decisions: import timed out |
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
| 2026-11-19 | REJECT | 2/6 | 43.6s | 2f8acd7f0f4f9515 |
| 2026-11-27 | REJECT | 2/6 | 71.4s | 3381820d75bcc44d |
| 2026-12-04 | REJECT | 2/6 | 46.5s | 80ff1c054e6bff00 |
| 2026-12-12 | REJECT | 2/6 | 34.5s | c31f04d70f74b271 |
| 2026-12-20 | REJECT | 2/6 | 52.8s | 7357dc753f140a1c |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:evidence.glp1_adjudication.build_decisions: import timed out
py:evidence.ordered_contrast.blind_reading.orient_compare: dered_contrast\blind_reading\orient_compare.py", line 7, in <module>
    impo
