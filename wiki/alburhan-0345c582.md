# AlBurhan

**Last verified:** 2026-11-09 03:35 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** 75bb41c5fdfcf25e | **Risk:** high | **Math:** 5

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 3.2s | ......                                                                   [100%]
 |
| smoke | FAIL | 25.1s | py:alburhan.ingest.aact: port alburhan.ingest.aact |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |

## Project

- **Path:** F:\AlBurhan
- **Type:** hybrid_browser_analytics_app
- **Stack:** css, html, javascript, python
- **Test command:** `python -m pytest tests/test_bayesian.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-09 | REJECT | 2/4 | 28.3s | 75bb41c5fdfcf25e |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:alburhan.ingest.aact: port alburhan.ingest.aact
  File "F:\AlBurhan\alburhan\ingest\aact.py", line 18, in <module>
    from aact_kit import AACTBackend, resolve_aact_location
ModuleNotFoundError: N
