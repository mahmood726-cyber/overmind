# NMAfreq

**Last verified:** 2026-12-26 03:08 UTC | **Verdict:** FAIL (Single witness: test_suite FAIL)
**Bundle hash:** f84eb60f3e6118d0 | **Risk:** medium_high | **Math:** 7

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | FAIL | 1.8s | Error: package or namespace load failed for 'meta' in inDL(x, as.logical(local), |
| smoke | SKIP | 0.0s | skipped |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |

## Project

- **Path:** F:\Projects\mahmood789\NMAfreq
- **Type:** r_project
- **Stack:** r
- **Test command:** `Rscript test_nma.R`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-12-16 | FAIL | 1/4 | 2.9s | 3e3f6c97703430db |
| 2026-12-17 | PASS | 1/4 | 6.2s | 6d85dd3d2705f4c9 |
| 2026-12-18 | PASS | 1/4 | 7.1s | e92b98569c16aebe |
| 2026-12-19 | PASS | 1/4 | 6.2s | 84c8bdda44c6836b |
| 2026-12-20 | PASS | 1/4 | 10.2s | 20b46bed32188592 |
| 2026-12-22 | PASS | 1/4 | 8.1s | 927157ddacb719b7 |
| 2026-12-23 | PASS | 1/4 | 8.9s | 5002e08792d920e6 |
| 2026-12-24 | PASS | 1/4 | 13.0s | e85a431be21ca063 |
| 2026-12-25 | PASS | 1/4 | 8.5s | 27480f36559e7062 |
| 2026-12-26 | FAIL | 1/4 | 1.8s | f84eb60f3e6118d0 |

## Notes

Single witness: test_suite FAIL

**test_suite:** Error: package or namespace load failed for 'meta' in inDL(x, as.logical(local), as.logical(now), ...):
 unable to load shared object 'C:/Users/mahmo/Rlibs/MASS/libs/x64/MASS.dll':
  LoadLibrary failu
