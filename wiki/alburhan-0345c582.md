# AlBurhan

**Last verified:** 2026-12-20 03:21 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** fe62fa82ecf5b640 | **Risk:** high | **Math:** 5

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 4.6s | ......                                                                   [100%]
 |
| smoke | FAIL | 37.0s | py:alburhan.ingest.aact: port alburhan.ingest.aact |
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
| 2026-11-10 | REJECT | 2/4 | 45.3s | 845a4fd2cf103af7 |
| 2026-11-12 | REJECT | 2/4 | 32.0s | e59b2220d783dbde |
| 2026-11-19 | REJECT | 2/4 | 42.5s | fb8af81d223c1e98 |
| 2026-11-27 | REJECT | 2/4 | 49.6s | 936ec64b03d81236 |
| 2026-12-04 | REJECT | 2/4 | 39.2s | 73679f50d2ce1e62 |
| 2026-12-12 | REJECT | 2/4 | 25.6s | 7b4b7df70b3dd548 |
| 2026-12-20 | REJECT | 2/4 | 41.6s | fe62fa82ecf5b640 |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:alburhan.ingest.aact: port alburhan.ingest.aact
  File "F:\AlBurhan\alburhan\ingest\aact.py", line 18, in <module>
    from aact_kit import AACTBackend, resolve_aact_location
ModuleNotFoundError: N
