# overmind

**Last verified:** 2026-11-10 04:23 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** 3fc9cf5b84762d8f | **Risk:** high | **Math:** 20

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 13.1s | .....                                                                    [100%]
 |
| smoke | FAIL | 10.7s | py:mkpayload:             output=stdout, stderr=stderr) |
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

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:mkpayload:             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['git', '-C', 'C:\\Users\\User\\f1000-p19\\allmeta', 'cat-file', 'commit', 'HEAD']' returned non-zero ex
