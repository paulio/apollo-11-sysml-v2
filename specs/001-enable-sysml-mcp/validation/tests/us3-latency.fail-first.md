# US3 Fail-First Degraded Latency Checks

## Negative Checks
- [ ] FAIL when degraded response latency exceeds 10000ms.
- [ ] FAIL when latency field is missing.
- [ ] FAIL when compliance percentage calculation is absent.

## Positive Checks
- [ ] PASS when degraded responses meet <= 10000ms in at least 95% of cases.
