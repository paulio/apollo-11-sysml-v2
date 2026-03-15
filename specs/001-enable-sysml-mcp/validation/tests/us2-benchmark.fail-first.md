# US2 Fail-First Benchmark Checks

## Negative Checks
- [ ] FAIL when benchmark has fewer than 30 questions.
- [ ] FAIL when correctness threshold (< 0.90) is reported as pass.
- [ ] FAIL when evidence coverage threshold (< 0.95) is reported as pass.
- [ ] FAIL when score file omits `runMode`.

## Positive Checks
- [ ] PASS only when `questionCount=30` and thresholds are met.
- [ ] PASS only when each scored result maps to one benchmark ID.
