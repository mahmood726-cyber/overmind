# MetaAudit

**Last verified:** 2026-11-10 04:23 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite, smoke PASS vs numerical FAIL)
**Bundle hash:** c7e3e8d2331a42e9 | **Risk:** high | **Math:** 10

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 99.1s | ============================= test session starts =============================
 |
| smoke | PASS | 48.7s | 26 modules imported OK |
| semgrep | SKIP | 0.2s | skipped |
| pip_audit | SKIP | 0.5s | skipped |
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
| 2026-05-10 | CERTIFIED | 6/6 | 90.1s | 990e9714dad25391 |
| 2026-05-12 | CERTIFIED | 6/6 | 116.4s | fb9faa3fb1c1dc25 |
| 2026-05-13 | CERTIFIED | 6/6 | 122.1s | b98667b76af9a722 |
| 2026-05-14 | CERTIFIED | 6/6 | 153.4s | 4baedc6c1116743f |
| 2026-05-15 | CERTIFIED | 6/6 | 133.8s | 4d732d2c0b4ac216 |
| 2026-05-16 | CERTIFIED | 6/6 | 116.8s | 2e6a7e9c90a92a06 |
| 2026-05-17 | CERTIFIED | 6/6 | 99.1s | 4a30313237615632 |
| 2026-11-09 | FAIL | 1/1 | 0.0s | d817a37783bb5bf4 |
| 2026-11-09 | REJECT | 3/6 | 39.9s | a895ea34bfbb1ee8 |
| 2026-11-10 | REJECT | 3/6 | 148.6s | c7e3e8d2331a42e9 |

## Notes

Witnesses disagree: test_suite, smoke PASS vs numerical FAIL

**numerical:** Failed to start: [WinError 2] The system cannot find the file specified
