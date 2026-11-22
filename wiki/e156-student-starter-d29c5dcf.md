# e156-student-starter

**Last verified:** 2026-11-22 06:45 UTC | **Verdict:** FAIL (Single witness: smoke FAIL)
**Bundle hash:** f8b6208954422e91 | **Risk:** high | **Math:** 8

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | SKIP | 109.6s | skipped |
| smoke | FAIL | 131.9s | py:ai.ai_call: import timed out |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |

## Project

- **Path:** F:\e156-student-starter
- **Type:** python_tool
- **Stack:** python
- **Test command:** `python -m pytest tests/smoke_test.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-10 | PASS | 1/4 | 10.6s | f051063cc0e25d74 |
| 2026-11-12 | PASS | 1/4 | 5.7s | 5ec9af16f71a882a |
| 2026-11-14 | PASS | 1/4 | 6.3s | fac54ebee118b852 |
| 2026-11-15 | PASS | 1/4 | 6.8s | 0ad90db9d5748dda |
| 2026-11-16 | PASS | 1/4 | 6.1s | b6e01fa20d9cdbf3 |
| 2026-11-17 | PASS | 1/4 | 9.7s | 4ff7c808427d399a |
| 2026-11-18 | PASS | 1/4 | 9.7s | 17eb75e73108efbb |
| 2026-11-19 | PASS | 1/4 | 7.6s | 4c08bc12c7c45e7a |
| 2026-11-21 | PASS | 1/4 | 7.5s | 85263d02b676f87c |
| 2026-11-22 | FAIL | 1/4 | 241.5s | f8b6208954422e91 |

## Notes

Single witness: smoke FAIL

**smoke:** py:ai.ai_call: import timed out
py:ai.audit_log: import timed out
py:ai.cloud_subproc: import timed out
py:ai.friendly_error: import timed out
py:bin.chat: import timed out
