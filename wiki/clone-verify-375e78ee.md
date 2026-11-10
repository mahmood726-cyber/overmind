# clone-verify

**Last verified:** 2026-11-10 04:23 UTC | **Verdict:** FAIL (Single witness: smoke FAIL)
**Bundle hash:** 21043b9132750dcb | **Risk:** high | **Math:** 17

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | SKIP | 2.2s | skipped |
| smoke | FAIL | 31.4s | py:C09.grma.cross_validate: odule> |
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
| 2026-11-10 | FAIL | 1/6 | 33.7s | 21043b9132750dcb |

## Notes

Single witness: smoke FAIL

**smoke:** py:C09.grma.cross_validate: odule>
    import C09.grma.cross_validate
  File "F:\clone-verify\C09\grma\cross_validate.py", line 9, in <module>
    from grey_meta_v8 import GRMA
ModuleNotFoundError: No
