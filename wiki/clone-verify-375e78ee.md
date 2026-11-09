# clone-verify

**Last verified:** 2026-11-09 03:35 UTC | **Verdict:** FAIL (Single witness: smoke FAIL)
**Bundle hash:** 8875ead48ca7dd73 | **Risk:** high | **Math:** 17

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | SKIP | 1.9s | skipped |
| smoke | FAIL | 22.5s | py:C09.grma.cross_validate: odule> |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |
| numerical | SKIP | 0.0s | skipped |
| numerical_continuity | SKIP | 0.0s | skipped |

## Project

- **Path:** F:\clone-verify
- **Type:** hybrid_browser_analytics_app
- **Stack:** css, html, javascript, python
- **Test command:** `python -m pytest tests/test_flagship_playwright_smoke.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-09 | FAIL | 1/6 | 24.4s | 8875ead48ca7dd73 |

## Notes

Single witness: smoke FAIL

**smoke:** py:C09.grma.cross_validate: odule>
    import C09.grma.cross_validate
  File "F:\clone-verify\C09\grma\cross_validate.py", line 9, in <module>
    from grey_meta_v8 import GRMA
ModuleNotFoundError: No
