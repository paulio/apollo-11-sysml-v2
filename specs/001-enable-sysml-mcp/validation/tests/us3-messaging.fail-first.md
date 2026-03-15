# US3 Fail-First Degraded Messaging Checks

## Negative Checks
- [ ] FAIL when `degradedReason` is omitted.
- [ ] FAIL when `recoveryAction` is omitted.
- [ ] FAIL when status vocabulary differs from contract terms.

## Positive Checks
- [ ] PASS when every degraded response has outage reason + clear recovery action.
