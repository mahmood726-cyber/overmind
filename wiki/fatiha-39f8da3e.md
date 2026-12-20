# Fatiha

**Last verified:** 2026-12-20 03:21 UTC | **Verdict:** FAIL (Single witness: test_suite FAIL)
**Bundle hash:** 6d212e6b2602cc5f | **Risk:** high | **Math:** 8

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | FAIL | 1.4s | Error in loadNamespace(x) : there is no package called 'testthat' |
| smoke | SKIP | 0.0s | skipped |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |

## Project

- **Path:** F:\Fatiha
- **Type:** hybrid_browser_analytics_app
- **Stack:** css, html, javascript, r
- **Test command:** `Rscript -e "testthat::test_dir('tests/testthat')"`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-09 | FAIL | 1/4 | 1.2s | bd49e13e5d95b80c |
| 2026-11-10 | FAIL | 1/4 | 21.5s | aeb33b3fafa8ffb2 |
| 2026-11-12 | FAIL | 1/4 | 1.0s | d3df5811a03bc32f |
| 2026-11-19 | FAIL | 1/4 | 1.1s | 7323b91c85eefb42 |
| 2026-11-27 | FAIL | 1/4 | 1.2s | 9579175087836c5e |
| 2026-12-04 | FAIL | 1/4 | 3.0s | 060a524d802e482b |
| 2026-12-12 | FAIL | 1/4 | 1.1s | 6b4dba3ec40cf400 |
| 2026-12-20 | FAIL | 1/4 | 1.4s | 6d212e6b2602cc5f |

## Notes

Single witness: test_suite FAIL

**test_suite:** Error in loadNamespace(x) : there is no package called 'testthat'
Calls: loadNamespace -> withRestarts -> withOneRestart -> doWithOneRestart
Execution halted

