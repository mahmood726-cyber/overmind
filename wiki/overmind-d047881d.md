# overmind

**Last verified:** 2026-12-29 03:08 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** 7ea604c689ca20de | **Risk:** high | **Math:** 20

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 10.6s | .....                                                                    [100%]
 |
| smoke | FAIL | 6.8s | py:mkpayload:             output=stdout, stderr=stderr) |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |
| numerical | SKIP | 0.0s | skipped |
| numerical_continuity | SKIP | 0.0s | skipped |

## Project

- **Path:** F:\overmind
- **Type:** python_tool
- **Stack:** python
- **Test command:** `python -m pytest tests/integration/test_cli_smoke.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-09 | REJECT | 2/6 | 29.5s | b64ae5da1e409e05 |
| 2026-11-10 | REJECT | 2/6 | 23.8s | 3fc9cf5b84762d8f |
| 2026-11-12 | REJECT | 2/6 | 21.9s | a637f483c22d5b5a |
| 2026-11-21 | REJECT | 2/6 | 27.5s | aa386a99cec7e738 |
| 2026-12-14 | REJECT | 2/6 | 16.4s | 6b17e9c50a8cd6d3 |
| 2026-12-29 | REJECT | 2/6 | 17.3s | 7ea604c689ca20de |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:mkpayload:             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['git', '-C', 'C:\\Users\\User\\f1000-p19\\allmeta', 'cat-file', 'commit', 'HEAD']' returned non-zero ex
