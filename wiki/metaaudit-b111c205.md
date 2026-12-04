# MetaAudit

**Last verified:** 2026-12-04 05:04 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke, numerical FAIL)
**Bundle hash:** b4d3662a7878a081 | **Risk:** high | **Math:** 10

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 10.8s | ============================= test session starts =============================
 |
| smoke | FAIL | 53.7s | py:metaaudit.detectors: import timed out |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |
| numerical | FAIL | 0.0s | Failed to start: [WinError 2] The system cannot find the file specified |
| numerical_continuity | SKIP | 0.0s | skipped |

## Project

- **Path:** F:\MetaAudit
- **Type:** hybrid_browser_analytics_app
- **Stack:** css, html, javascript, python
- **Test command:** `python -m pytest tests/test_validation_portability.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-05-15 | CERTIFIED | 6/6 | 133.8s | 4d732d2c0b4ac216 |
| 2026-05-16 | CERTIFIED | 6/6 | 116.8s | 2e6a7e9c90a92a06 |
| 2026-05-17 | CERTIFIED | 6/6 | 99.1s | 4a30313237615632 |
| 2026-11-09 | FAIL | 1/1 | 0.0s | d817a37783bb5bf4 |
| 2026-11-09 | REJECT | 3/6 | 39.9s | a895ea34bfbb1ee8 |
| 2026-11-10 | REJECT | 3/6 | 148.6s | c7e3e8d2331a42e9 |
| 2026-11-12 | REJECT | 3/6 | 46.4s | 5622871149c9f75c |
| 2026-11-19 | REJECT | 3/6 | 49.4s | d3a236a42fa8e42d |
| 2026-11-27 | REJECT | 3/6 | 70.4s | bfc509e256b3fb67 |
| 2026-12-04 | REJECT | 3/6 | 64.6s | b4d3662a7878a081 |

## Notes

Witnesses disagree: test_suite PASS vs smoke, numerical FAIL

**smoke:** py:metaaudit.detectors: import timed out

**numerical:** Failed to start: [WinError 2] The system cannot find the file specified
