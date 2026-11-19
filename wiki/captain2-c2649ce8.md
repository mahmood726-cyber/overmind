# captain2

**Last verified:** 2026-11-19 03:46 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** 5acd50ff1cba9576 | **Risk:** high | **Math:** 7

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 4.1s | ....................                                                     [100%]
 |
| smoke | FAIL | 25.5s | py:evidence.ordered_contrast.blind_reading.orient_compare: dered_contrast\blind_ |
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
| 2026-11-10 | REJECT | 2/4 | 35.5s | 5460f6d8bb848917 |
| 2026-11-12 | REJECT | 2/4 | 25.5s | ee54d70a71f78e2c |
| 2026-11-19 | REJECT | 2/4 | 29.7s | 5acd50ff1cba9576 |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:evidence.ordered_contrast.blind_reading.orient_compare: dered_contrast\blind_reading\orient_compare.py", line 7, in <module>
    import contrast_order as co  # noqa: E402
    ^^^^^^^^^^^^^^^^^^^^^^
