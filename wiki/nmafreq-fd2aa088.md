# NMAfreq

**Last verified:** 2026-12-15 03:21 UTC | **Verdict:** FAIL (Single witness: test_suite FAIL)
**Bundle hash:** 52d199f0b10730ec | **Risk:** medium_high | **Math:** 7

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | FAIL | 4.7s | Error: package or namespace load failed for 'meta' in inDL(x, as.logical(local), |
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
| 2026-12-04 | PASS | 1/4 | 15.5s | a05989b7df00aa6e |
| 2026-12-07 | PASS | 1/4 | 8.2s | c8e0a94c82cb79bf |
| 2026-12-08 | PASS | 1/4 | 9.1s | 8b3ccbef963dfb87 |
| 2026-12-09 | PASS | 1/4 | 7.2s | b03db420af4975be |
| 2026-12-10 | PASS | 1/4 | 6.1s | c0acda785828285b |
| 2026-12-11 | PASS | 1/4 | 6.5s | 24f38a930289acfb |
| 2026-12-12 | PASS | 1/4 | 5.8s | 0d5acc63012eb14e |
| 2026-12-13 | PASS | 1/4 | 6.0s | 357ac2970be4ea32 |
| 2026-12-14 | PASS | 1/4 | 5.8s | d1d71c4b4ea7fe6f |
| 2026-12-15 | FAIL | 1/4 | 4.7s | 52d199f0b10730ec |

## Notes

Single witness: test_suite FAIL

**test_suite:** Error: package or namespace load failed for 'meta' in inDL(x, as.logical(local), as.logical(now), ...):
 unable to load shared object 'C:/Users/mahmo/Rlibs/readr/libs/x64/readr.dll':
  LoadLibrary fai
