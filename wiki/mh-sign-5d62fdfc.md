# mh-sign

**Last verified:** 2026-11-10 04:23 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** c4b73db21f8048b6 | **Risk:** high | **Math:** 7

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 4.2s | ....................                                                     [100%]
 |
| smoke | FAIL | 31.3s | py:evidence.ordered_contrast.blind_reading.orient_compare: dered_contrast\blind_ |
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

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:evidence.ordered_contrast.blind_reading.orient_compare: dered_contrast\blind_reading\orient_compare.py", line 7, in <module>
    import contrast_order as co  # noqa: E402
    ^^^^^^^^^^^^^^^^^^^^^^
