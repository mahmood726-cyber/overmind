# PrognosticMeta

**Last verified:** 2027-01-01 06:53 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** 463f55c8446ab373 | **Risk:** high | **Math:** 20

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 25.1s | .                                                                        [100%]
 |
| smoke | FAIL | 83.9s | js:js/code-generators.js: import timed out |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |
| numerical | SKIP | 0.0s | skipped |
| numerical_continuity | SKIP | 0.0s | skipped |

## Project

- **Path:** F:\PrognosticMeta
- **Type:** browser_app
- **Stack:** css, html, javascript
- **Test command:** `python -m pytest tests/test_portability_contracts.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-12-22 | UNVERIFIED | 2/6 | 2.9s | cb121ecce957f7e5 |
| 2026-12-23 | UNVERIFIED | 2/6 | 4.1s | 2db12eedd82890fb |
| 2026-12-24 | UNVERIFIED | 2/6 | 5.5s | f1259ea6a682afcb |
| 2026-12-25 | UNVERIFIED | 2/6 | 3.8s | 95991b6a02fb2fb4 |
| 2026-12-26 | UNVERIFIED | 2/6 | 2.7s | 8b8337b7b34b8dd1 |
| 2026-12-28 | UNVERIFIED | 2/6 | 12.0s | d33b7b0adb068a60 |
| 2026-12-29 | UNVERIFIED | 2/6 | 3.1s | 6832ad7b61c3bd2f |
| 2026-12-30 | UNVERIFIED | 2/6 | 2.7s | ecbb448d9b301409 |
| 2026-12-31 | UNVERIFIED | 2/6 | 2.6s | 66ea9e64de779d7a |
| 2027-01-01 | REJECT | 2/6 | 108.9s | 463f55c8446ab373 |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** js:js/code-generators.js: import timed out
js:js/selection-models.js: import timed out
