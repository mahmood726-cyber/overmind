# Sentinel

**Last verified:** 2026-11-22 06:45 UTC | **Verdict:** FAIL (All witnesses FAIL: test_suite, smoke)
**Bundle hash:** e780dc22e306b5c4 | **Risk:** high | **Math:** 3

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | FAIL | 122.4s | Timed out after 120s |
| smoke | FAIL | 62.7s | py:sentinel.cli.explain: import timed out |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |

## Project

- **Path:** F:\Sentinel
- **Type:** python_tool
- **Stack:** python
- **Test command:** `python -m pytest tests/unit/test_cli_smoke.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-10 | CERTIFIED | 2/4 | 24.1s | 0f309842e36bc502 |
| 2026-11-12 | CERTIFIED | 2/4 | 22.8s | 491c503b050170d5 |
| 2026-11-14 | CERTIFIED | 2/4 | 19.9s | 521c79cafeb2b24b |
| 2026-11-15 | CERTIFIED | 2/4 | 26.3s | 0901ef6d6aadd889 |
| 2026-11-16 | CERTIFIED | 2/4 | 19.5s | b2af736e9fcb144a |
| 2026-11-17 | CERTIFIED | 2/4 | 19.8s | b95a77931ee455be |
| 2026-11-18 | CERTIFIED | 2/4 | 91.4s | c271777bdc12ad47 |
| 2026-11-19 | CERTIFIED | 2/4 | 24.9s | 51484bcf4a7b9075 |
| 2026-11-21 | CERTIFIED | 2/4 | 27.8s | 8f2365154282c987 |
| 2026-11-22 | FAIL | 2/4 | 185.1s | e780dc22e306b5c4 |

## Notes

All witnesses FAIL: test_suite, smoke

**test_suite:** Timed out after 120s

**smoke:** py:sentinel.cli.explain: import timed out
