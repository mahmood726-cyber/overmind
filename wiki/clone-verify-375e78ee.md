# clone-verify

**Last verified:** 2026-12-16 04:34 UTC | **Verdict:** FAIL (Single witness: smoke FAIL)
**Bundle hash:** fb398bf3ee801e5b | **Risk:** high | **Math:** 17

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | SKIP | 3.8s | skipped |
| smoke | FAIL | 78.3s | py:C09.grma.cross_validate: odule> |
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
| 2026-11-12 | FAIL | 1/6 | 26.5s | ed179f4e1599409b |
| 2026-11-21 | FAIL | 1/6 | 44.1s | e5ab7196cb85bc00 |
| 2026-11-30 | FAIL | 1/6 | 23.7s | cdd5c5405f1cea2d |
| 2026-12-08 | FAIL | 1/6 | 62.4s | 1e6c5d2a60b6eb94 |
| 2026-12-16 | FAIL | 1/6 | 82.2s | fb398bf3ee801e5b |

## Notes

Single witness: smoke FAIL

**smoke:** py:C09.grma.cross_validate: odule>
    import C09.grma.cross_validate
  File "F:\clone-verify\C09\grma\cross_validate.py", line 9, in <module>
    from grey_meta_v8 import GRMA
ModuleNotFoundError: No
