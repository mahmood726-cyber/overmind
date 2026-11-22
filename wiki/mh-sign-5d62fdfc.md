# mh-sign

**Last verified:** 2026-11-22 06:45 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** d3435966ada86604 | **Risk:** high | **Math:** 7

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 30.9s | ....................                                                     [100%]
 |
| smoke | FAIL | 95.1s | py:evidence.ordered_contrast.blind_reading.orient_compare: dered_contrast\blind_ |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |

## Project

- **Path:** F:\mh-sign
- **Type:** python_tool
- **Stack:** python
- **Test command:** `python -m pytest tests/test_invalidation.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-09 | REJECT | 2/4 | 30.2s | 93ef9a0afea9fdc8 |
| 2026-11-10 | REJECT | 2/4 | 35.6s | c4b73db21f8048b6 |
| 2026-11-12 | REJECT | 2/4 | 25.1s | cf6ba9e895b29784 |
| 2026-11-14 | REJECT | 2/4 | 27.4s | 008b9c4fa432829b |
| 2026-11-15 | REJECT | 2/4 | 28.9s | 636f3cfe1f3dfbd2 |
| 2026-11-22 | REJECT | 2/4 | 126.0s | d3435966ada86604 |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:evidence.ordered_contrast.blind_reading.orient_compare: dered_contrast\blind_reading\orient_compare.py", line 7, in <module>
    import contrast_order as co  # noqa: E402
    ^^^^^^^^^^^^^^^^^^^^^^
