# _premerge-verify

**Last verified:** 2026-12-01 03:11 UTC | **Verdict:** UNVERIFIED (2/2 witnesses PASS but numerical witness SKIPPED (baseline missing) — NOT a release pass (upgraded after retry))
**Bundle hash:** 770a28e4f0f7e335 | **Risk:** high | **Math:** 13

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 35.8s | .....                                                                    [100%]
 |
| smoke | PASS | 15.9s | 40 modules imported OK |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |
| numerical | SKIP | 0.0s | skipped |
| numerical_continuity | SKIP | 0.0s | skipped |

## Project

- **Path:** C:\Projects\_premerge-verify
- **Type:** python_tool
- **Stack:** python
- **Test command:** `python -m pytest tests/integration/test_cli_smoke.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-18 | UNVERIFIED | 2/6 | 45.9s | 1e8e97308bb71365 |
| 2026-11-19 | UNVERIFIED | 2/6 | 23.7s | de5ddf3791a43c5a |
| 2026-11-21 | UNVERIFIED | 2/6 | 28.3s | e37a98a218c67643 |
| 2026-11-22 | FAIL | 2/6 | 790.9s | bf126464a34d4543 |
| 2026-11-23 | UNVERIFIED | 2/6 | 62.7s | 807d673ce70ce159 |
| 2026-11-24 | UNVERIFIED | 2/6 | 86.7s | 9eb457e967aef293 |
| 2026-11-26 | UNVERIFIED | 2/6 | 37.3s | 61d7c384458db41a |
| 2026-11-27 | UNVERIFIED | 2/6 | 46.4s | b1b003d6d61ddad4 |
| 2026-11-30 | UNVERIFIED | 2/6 | 20.8s | 521ab37dc15db42f |
| 2026-12-01 | UNVERIFIED | 2/6 | 51.7s | 770a28e4f0f7e335 |
