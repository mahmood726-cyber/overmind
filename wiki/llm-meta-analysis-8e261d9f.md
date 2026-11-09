# llm-meta-analysis

**Last verified:** 2026-11-09 03:35 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke, numerical FAIL)
**Bundle hash:** a0402b8add6fe3f2 | **Risk:** high | **Math:** 10

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 1.4s | .                                                                        [100%]
 |
| smoke | FAIL | 72.0s | py:evaluation.rag.retriever: import timed out |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |
| numerical | FAIL | 0.0s | Failed to start: [WinError 2] The system cannot find the file specified |
| numerical_continuity | SKIP | 0.0s | skipped |

## Project

- **Path:** C:\Projects\_int\codex\w2\llm-meta-analysis
- **Type:** hybrid_browser_analytics_app
- **Stack:** css, html, javascript, python
- **Test command:** `python -m pytest tests/test_smoke.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-05-09 | CERTIFIED | 5/6 | 132.8s | 314cefb3124cd7a6 |
| 2026-05-10 | CERTIFIED | 5/6 | 90.7s | e1140f215a772d99 |
| 2026-05-12 | CERTIFIED | 5/6 | 110.1s | 1f54098d52e73e48 |
| 2026-05-13 | CERTIFIED | 5/6 | 122.5s | 2875577537a3ca70 |
| 2026-05-14 | REJECT | 5/6 | 153.4s | 0e2cfee069820637 |
| 2026-05-15 | CERTIFIED | 5/6 | 135.5s | 5d1efa7c03cb3705 |
| 2026-05-16 | CERTIFIED | 5/6 | 104.5s | c730ac089af2c2e3 |
| 2026-05-17 | CERTIFIED | 5/6 | 101.3s | ce37e86d738c7ad1 |
| 2026-11-09 | FAIL | 1/1 | 0.0s | 6e93ed4975d6ff0d |
| 2026-11-09 | REJECT | 3/6 | 73.4s | a0402b8add6fe3f2 |

## Notes

Witnesses disagree: test_suite PASS vs smoke, numerical FAIL

**smoke:** py:evaluation.rag.retriever: import timed out

**numerical:** Failed to start: [WinError 2] The system cannot find the file specified
