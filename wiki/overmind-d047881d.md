# overmind

**Last verified:** 2026-11-21 03:53 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** aa386a99cec7e738 | **Risk:** high | **Math:** 20

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 16.0s | .....                                                                    [100%]
 |
| smoke | FAIL | 11.5s | py:mkpayload:             output=stdout, stderr=stderr) |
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

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:mkpayload:             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['git', '-C', 'C:\\Users\\User\\f1000-p19\\allmeta', 'cat-file', 'commit', 'HEAD']' returned non-zero ex
