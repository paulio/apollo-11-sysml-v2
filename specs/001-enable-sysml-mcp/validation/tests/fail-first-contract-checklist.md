# Fail-First Contract Checklist

## MCP Readiness Contract
- [ ] FAIL when `checks` is missing required `availability` entry.
- [ ] FAIL when `status=PASS` and any check has `status=FAIL`.
- [ ] FAIL when `access_boundary` allows out-of-root path.

## Model Response Contract
- [ ] FAIL when `contextMode=FULL_CONTEXT` and `evidence` is empty.
- [ ] FAIL when `contextMode=DEGRADED` and `degradedReason` missing.
- [ ] FAIL when `contextMode=DEGRADED` and `recoveryAction` missing.

## Benchmark Contract
- [ ] FAIL when `questionCount != 30`.
- [ ] FAIL when question IDs are not unique.
- [ ] FAIL when result percentages are outside `[0.0, 1.0]`.

## Exit Criteria
- [ ] All fail-first checks were executed against negative fixtures.
- [ ] Any contract drift has an accompanying update and rationale.
