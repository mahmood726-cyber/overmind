# Tower

**Last verified:** 2026-11-10 04:23 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** 1866352fb4ac2671 | **Risk:** high | **Math:** 3

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 1.7s | .                                                                        [100%]
 |
| smoke | FAIL | 16.9s | py:addons.dagster.definitions: led. Activate tower/.venv_addons and install requ |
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

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:addons.dagster.definitions: led. Activate tower/.venv_addons and install requirements_orchestration.txt"
    ) from e
RuntimeError: Dagster is not installed. Activate tower/.venv_addons and install
