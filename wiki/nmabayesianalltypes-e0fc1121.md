# NMABayesianalltypes-

**Last verified:** 2026-12-26 03:08 UTC | **Verdict:** FAIL (Single witness: test_suite FAIL)
**Bundle hash:** 157e25241f3edf58 | **Risk:** high | **Math:** 11

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | FAIL | 8.5s | Error: package 'meta' could not be loaded |
| smoke | SKIP | 0.0s | skipped |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |
| numerical | SKIP | 0.0s | skipped |
| numerical_continuity | SKIP | 0.0s | skipped |

## Project

- **Path:** F:\Projects\mahmood789\NMABayesianalltypes-
- **Type:** r_project
- **Stack:** r
- **Test command:** `Rscript test_nma.R`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-12-16 | FAIL | 1/6 | 8.8s | e7f46f0f404bc40e |
| 2026-12-17 | PASS | 1/6 | 13.7s | a0cbe8fc85046841 |
| 2026-12-18 | PASS | 1/6 | 9.6s | b220f722c8362048 |
| 2026-12-19 | PASS | 1/6 | 14.4s | fb0d3862b4b3cf68 |
| 2026-12-20 | PASS | 1/6 | 22.6s | 4b0f80cf572e2847 |
| 2026-12-22 | PASS | 1/6 | 9.9s | 1022817bbbe4b728 |
| 2026-12-23 | PASS | 1/6 | 21.8s | c9bb859a6fae3d5d |
| 2026-12-24 | PASS | 1/6 | 15.2s | 825de35ed6a4b46f |
| 2026-12-25 | PASS | 1/6 | 9.1s | 60e1f02084664499 |
| 2026-12-26 | FAIL | 1/6 | 8.5s | 157e25241f3edf58 |

## Notes

Single witness: test_suite FAIL

**test_suite:** Error: package 'meta' could not be loaded
In addition: Warning messages:
1: package 'netmeta' was built under R version 4.6.2 
2: package 'meta' was built under R version 4.6.2 
Execution halted

