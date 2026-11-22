# allmeta-est-v3

**Last verified:** 2026-11-22 06:45 UTC | **Verdict:** FAIL (All witnesses FAIL: test_suite, smoke)
**Bundle hash:** b376dc7b49356449 | **Risk:** high | **Math:** 15

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | FAIL | 131.9s | Timed out after 120s |
| smoke | FAIL | 543.0s | py:audit: import timed out |
| semgrep | SKIP | 2.6s | skipped |
| pip_audit | SKIP | 0.2s | skipped |
| numerical | SKIP | 0.0s | skipped |
| numerical_continuity | SKIP | 0.1s | skipped |

## Project

- **Path:** C:\Projects\allmeta-est-v3
- **Type:** browser_app
- **Stack:** css, html, javascript
- **Test command:** `python -m pytest tests/test_ipd_meta_pro_tau2_parity.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-10 | UNVERIFIED | 2/6 | 13.5s | 6bc6f279d01160bf |
| 2026-11-12 | UNVERIFIED | 2/6 | 9.4s | 394065c20af2e2db |
| 2026-11-14 | UNVERIFIED | 2/6 | 10.5s | f8fdcd026c9005e9 |
| 2026-11-15 | UNVERIFIED | 2/6 | 10.2s | 5de6f1c7119f73a8 |
| 2026-11-16 | UNVERIFIED | 2/6 | 11.2s | bc95702c4a3826b1 |
| 2026-11-17 | UNVERIFIED | 2/6 | 12.1s | 39001f61fcf3facc |
| 2026-11-18 | UNVERIFIED | 2/6 | 17.9s | 2c6f651c9ef48e77 |
| 2026-11-19 | UNVERIFIED | 2/6 | 10.2s | d5e8af94d34b1045 |
| 2026-11-21 | UNVERIFIED | 2/6 | 21.6s | 720f99cc2e31205c |
| 2026-11-22 | FAIL | 2/6 | 677.8s | b376dc7b49356449 |

## Notes

All witnesses FAIL: test_suite, smoke

**test_suite:** Timed out after 120s

**smoke:** py:audit: import timed out
py:audit.classifier: import timed out
py:Pairwiseai.cleanup_duplicates: import timed out
py:Pairwiseai.fix_ddma: import timed out
py:Pairwiseai.fix_ddma_v2: import timed out
