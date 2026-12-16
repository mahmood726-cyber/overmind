# allmeta

**Last verified:** 2026-12-16 04:34 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** 15a33140c4856dc9 | **Risk:** high | **Math:** 19

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 3.2s | ..                                                                       [100%]
 |
| smoke | FAIL | 8.3s | py:oa68k.adjbatch: t): |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |
| numerical | SKIP | 0.0s | skipped |
| numerical_continuity | SKIP | 0.0s | skipped |

## Project

- **Path:** F:\allmeta
- **Type:** browser_app
- **Stack:** css, html, javascript
- **Test command:** `python -m pytest tests/test_ipd_meta_pro_tau2_parity.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-05-16 | UNVERIFIED | 4/6 | 199.0s | 454d756e7171e1fb |
| 2026-05-17 | UNVERIFIED | 4/6 | 191.6s | cfc9c07f1f99841d |
| 2026-11-09 | FAIL | 1/1 | 0.0s | f7b7ca60fb83eb4f |
| 2026-11-09 | REJECT | 2/6 | 11.2s | 6044ac52c58fc156 |
| 2026-11-10 | REJECT | 2/6 | 9.0s | 628a9f5d575736b0 |
| 2026-11-12 | REJECT | 2/6 | 9.3s | 32deae99f3fc547d |
| 2026-11-21 | REJECT | 2/6 | 15.4s | daed29c5f4d23cb9 |
| 2026-11-30 | REJECT | 2/6 | 8.7s | 9e860e9e9436b85c |
| 2026-12-08 | REJECT | 2/6 | 53.8s | 95db5af9cde41796 |
| 2026-12-16 | REJECT | 2/6 | 11.6s | 15a33140c4856dc9 |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:oa68k.adjbatch: t):
  File "<string>", line 1, in <module>
    import oa68k.adjbatch
  File "F:\allmeta\oa68k\adjbatch.py", line 24, in <module>
    import refjoin as RJ
ModuleNotFoundError: No mod
