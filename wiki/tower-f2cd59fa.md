# Tower

**Last verified:** 2026-11-14 03:13 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** 1eb20cbac351239f | **Risk:** high | **Math:** 3

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 1.8s | .                                                                        [100%]
 |
| smoke | FAIL | 12.1s | py:addons.dagster.definitions: led. Activate tower/.venv_addons and install requ |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |

## Project

- **Path:** F:\Tower
- **Type:** browser_app
- **Stack:** css, html, javascript
- **Test command:** `python -m pytest tests/test_portability_contracts.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-10 | REJECT | 2/4 | 18.6s | 1866352fb4ac2671 |
| 2026-11-12 | REJECT | 2/4 | 13.6s | 4571c03a184fd37e |
| 2026-11-14 | REJECT | 2/4 | 13.9s | 1eb20cbac351239f |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:addons.dagster.definitions: led. Activate tower/.venv_addons and install requirements_orchestration.txt"
    ) from e
RuntimeError: Dagster is not installed. Activate tower/.venv_addons and install
