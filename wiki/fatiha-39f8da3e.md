# Fatiha

**Last verified:** 2026-11-09 03:35 UTC | **Verdict:** FAIL (Single witness: test_suite FAIL)
**Bundle hash:** bd49e13e5d95b80c | **Risk:** high | **Math:** 8

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | FAIL | 1.2s | Error in loadNamespace(x) : there is no package called 'testthat' |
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

## Notes

Single witness: test_suite FAIL

**test_suite:** Error in loadNamespace(x) : there is no package called 'testthat'
Calls: loadNamespace -> withRestarts -> withOneRestart -> doWithOneRestart
Execution halted

