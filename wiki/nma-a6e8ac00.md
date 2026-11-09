# nma

**Last verified:** 2026-11-09 03:35 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke, numerical FAIL)
**Bundle hash:** e29925769bb10b34 | **Risk:** high | **Math:** 18

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 1.6s | ..                                                                       [100%]
 |
| smoke | FAIL | 17.2s | py:LANE_HARNESS.refine: mode, buffering, encoding, errors, newline) |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |
| numerical | FAIL | 4.0s | Command failed:  |
| numerical_continuity | SKIP | 0.0s | skipped |

## Project

- **Path:** C:\Projects\allmeta-wt\nma
- **Type:** browser_app
- **Stack:** html, javascript
- **Test command:** `python -m pytest tests/test_ipd_meta_pro_tau2_parity.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-05-09 | CERTIFIED | 4/6 | 19.7s | 49a7346e234fc187 |
| 2026-05-10 | CERTIFIED | 4/6 | 13.6s | 9065aeb643112861 |
| 2026-05-12 | CERTIFIED | 4/6 | 17.3s | e4cb08ea7e95f7eb |
| 2026-05-13 | CERTIFIED | 4/6 | 17.2s | 0f2f2abfbc67a86a |
| 2026-05-14 | CERTIFIED | 4/6 | 22.0s | abfbd2604368fe1f |
| 2026-05-15 | CERTIFIED | 4/6 | 19.6s | c212d08e973692be |
| 2026-05-16 | CERTIFIED | 4/6 | 38.6s | 15a1e1cb4f3b7d78 |
| 2026-05-17 | CERTIFIED | 4/6 | 20.7s | 8adb0de74c624a80 |
| 2026-11-09 | FAIL | 1/1 | 0.0s | 1427fca6aabdcdbe |
| 2026-11-09 | REJECT | 3/6 | 22.9s | e29925769bb10b34 |

## Notes

Witnesses disagree: test_suite PASS vs smoke, numerical FAIL

**smoke:** py:LANE_HARNESS.refine: mode, buffering, encoding, errors, newline)
           ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: 'LANE_H

**numerical:** Command failed: 
