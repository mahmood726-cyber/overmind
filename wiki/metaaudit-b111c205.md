# MetaAudit

**Last verified:** 2026-12-20 03:21 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite, smoke PASS vs numerical FAIL)
**Bundle hash:** 61e175715f56684a | **Risk:** high | **Math:** 10

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 3.9s | ============================= test session starts =============================
 |
| smoke | PASS | 39.2s | 26 modules imported OK |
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
| 2026-05-17 | CERTIFIED | 6/6 | 99.1s | 4a30313237615632 |
| 2026-11-09 | FAIL | 1/1 | 0.0s | d817a37783bb5bf4 |
| 2026-11-09 | REJECT | 3/6 | 39.9s | a895ea34bfbb1ee8 |
| 2026-11-10 | REJECT | 3/6 | 148.6s | c7e3e8d2331a42e9 |
| 2026-11-12 | REJECT | 3/6 | 46.4s | 5622871149c9f75c |
| 2026-11-19 | REJECT | 3/6 | 49.4s | d3a236a42fa8e42d |
| 2026-11-27 | REJECT | 3/6 | 70.4s | bfc509e256b3fb67 |
| 2026-12-04 | REJECT | 3/6 | 64.6s | b4d3662a7878a081 |
| 2026-12-12 | REJECT | 3/6 | 37.4s | c7b539c00456e71b |
| 2026-12-20 | REJECT | 3/6 | 43.1s | 61e175715f56684a |

## Notes

Witnesses disagree: test_suite, smoke PASS vs numerical FAIL

**numerical:** Failed to start: [WinError 2] The system cannot find the file specified
