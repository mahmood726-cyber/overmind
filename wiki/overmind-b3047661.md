# overmind

**Last verified:** 2026-11-09 00:05 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke, numerical FAIL)
**Bundle hash:** 6d5504dde7dd84ea | **Risk:** high | **Math:** 20

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 100.2s | .....                                                                    [100%]
 |
| smoke | FAIL | 26.2s | py:mkpayload:             output=stdout, stderr=stderr) |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |
| numerical | FAIL | 0.0s | Failed to start: [WinError 2] The system cannot find the file specified |
| numerical_continuity | SKIP | 0.0s | skipped |

## Project

- **Path:** C:\overmind
- **Type:** python_tool
- **Stack:** python
- **Test command:** `python -m pytest tests/integration/test_cli_smoke.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-05-05 | CERTIFIED | 5/6 | 47.4s | 9733c1652bc60c41 |
| 2026-05-09 | CERTIFIED | 5/6 | 70.6s | 2fe2e134a1f37d04 |
| 2026-05-10 | CERTIFIED | 5/6 | 50.3s | 81e0c357e415f430 |
| 2026-05-12 | CERTIFIED | 5/6 | 67.8s | 643d03aea4a02786 |
| 2026-05-13 | CERTIFIED | 5/6 | 65.1s | af28a139dda6e421 |
| 2026-05-14 | CERTIFIED | 5/6 | 125.0s | 2a920b3826a9c7c8 |
| 2026-05-15 | CERTIFIED | 5/6 | 201.3s | c64581e48754edfb |
| 2026-05-16 | CERTIFIED | 5/6 | 94.3s | 6d92f7c303458eb5 |
| 2026-05-17 | CERTIFIED | 5/6 | 97.9s | 24c2f8e75644a927 |
| 2026-11-09 | REJECT | 3/6 | 126.4s | 6d5504dde7dd84ea |

## Notes

Witnesses disagree: test_suite PASS vs smoke, numerical FAIL

**smoke:** py:mkpayload:             output=stdout, stderr=stderr)
subprocess.CalledProcessError: Command '['git', '-C', 'C:\\Users\\User\\f1000-p19\\allmeta', 'cat-file', 'commit', 'HEAD']' returned non-zero ex

**numerical:** Failed to start: [WinError 2] The system cannot find the file specified
