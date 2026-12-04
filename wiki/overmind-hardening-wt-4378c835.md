# overmind-hardening-wt

**Last verified:** 2026-12-04 05:04 UTC | **Verdict:** REJECT (Witnesses disagree: smoke PASS vs test_suite FAIL)
**Bundle hash:** e3f5fb53dbcdc4b9 | **Risk:** high | **Math:** 13

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | FAIL | 120.1s | Timed out after 120s |
| smoke | PASS | 16.0s | 40 modules imported OK |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |
| numerical | SKIP | 0.0s | skipped |
| numerical_continuity | SKIP | 0.0s | skipped |

## Project

- **Path:** C:\Projects\overmind-hardening-wt
- **Type:** python_tool
- **Stack:** python
- **Test command:** `python -m pytest tests/integration/test_cli_smoke.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-22 | FAIL | 2/6 | 696.2s | 28c177a592cb0132 |
| 2026-11-23 | UNVERIFIED | 2/6 | 45.6s | ddce906cef6bdfc4 |
| 2026-11-24 | UNVERIFIED | 2/6 | 43.5s | dc47a8d478fa101f |
| 2026-11-26 | UNVERIFIED | 2/6 | 32.2s | 737f6f1012ec0a4e |
| 2026-11-27 | UNVERIFIED | 2/6 | 37.6s | 9f275f2dea2ae51e |
| 2026-11-30 | UNVERIFIED | 2/6 | 16.0s | 4f2165eb34a437ab |
| 2026-12-01 | UNVERIFIED | 2/6 | 49.3s | d24635ae28a5cd6d |
| 2026-12-02 | UNVERIFIED | 2/6 | 24.1s | 78951074d500513a |
| 2026-12-03 | UNVERIFIED | 2/6 | 27.2s | 4bc38ee3263f1c61 |
| 2026-12-04 | REJECT | 2/6 | 136.1s | e3f5fb53dbcdc4b9 |

## Notes

Witnesses disagree: smoke PASS vs test_suite FAIL

**test_suite:** Timed out after 120s
