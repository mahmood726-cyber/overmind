# captain2

**Last verified:** 2026-11-09 03:35 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** 051ea41977cccafb | **Risk:** high | **Math:** 7

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 4.3s | ....................                                                     [100%]
 |
| smoke | FAIL | 26.0s | py:evidence.ordered_contrast.blind_reading.orient_compare: dered_contrast\blind_ |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |

## Project

- **Path:** F:\captain2
- **Type:** python_tool
- **Stack:** python
- **Test command:** `python -m pytest tests/test_invalidation.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-09 | REJECT | 2/4 | 30.3s | 051ea41977cccafb |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:evidence.ordered_contrast.blind_reading.orient_compare: dered_contrast\blind_reading\orient_compare.py", line 7, in <module>
    import contrast_order as co  # noqa: E402
    ^^^^^^^^^^^^^^^^^^^^^^
