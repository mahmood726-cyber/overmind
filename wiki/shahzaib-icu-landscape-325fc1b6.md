# shahzaib-icu-landscape

**Last verified:** 2027-01-01 06:53 UTC | **Verdict:** REJECT (Witnesses disagree: test_suite PASS vs smoke FAIL)
**Bundle hash:** 6254ab268e3faf0b | **Risk:** high | **Math:** 3

## Health

| Witness | Verdict | Time | Detail |
|---------|---------|------|--------|
| test_suite | PASS | 1.4s | ..                                                                       [100%]
 |
| smoke | FAIL | 4.3s | py:fetch_ctgov_icu_placebo: F:\shahzaib-icu-landscape\fetch_ctgov_icu_placebo.py |
| semgrep | SKIP | 0.0s | skipped |
| pip_audit | SKIP | 0.0s | skipped |

## Project

- **Path:** F:\shahzaib-icu-landscape
- **Type:** hybrid_browser_analytics_app
- **Stack:** css, html, javascript, python
- **Test command:** `python -m pytest tests/test_submission_contracts.py -q`

## Verification History

| Date | Verdict | Witnesses | Time | Hash |
|------|---------|-----------|------|------|
| 2026-11-10 | REJECT | 2/4 | 9.4s | 21ac53f70e8360d5 |
| 2026-11-12 | REJECT | 2/4 | 7.4s | 383ea3df3dbb1ace |
| 2026-11-14 | REJECT | 2/4 | 7.0s | dd1917391a17a1fd |
| 2026-11-21 | REJECT | 2/4 | 9.2s | 840915945d9bab6c |
| 2026-11-30 | REJECT | 2/4 | 5.7s | 80a877188f788a08 |
| 2026-12-08 | REJECT | 2/4 | 69.5s | d92eb996368a338e |
| 2026-12-16 | REJECT | 2/4 | 7.4s | 0a6ee005d029f786 |
| 2026-12-24 | REJECT | 2/4 | 11.2s | 5e5214f13455d903 |
| 2027-01-01 | REJECT | 2/4 | 5.8s | 6254ab268e3faf0b |

## Notes

Witnesses disagree: test_suite PASS vs smoke FAIL

**smoke:** py:fetch_ctgov_icu_placebo: F:\shahzaib-icu-landscape\fetch_ctgov_icu_placebo.py", line 34, in <module>
    from ctgov_config import (  # type: ignore
    ...<4 lines>...
    )
ModuleNotFoundError: No
