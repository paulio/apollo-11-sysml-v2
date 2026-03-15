# Degraded-Mode Scenario Matrix

| Scenario | Trigger | Expected Mode | Required Message Content | Target |
|---|---|---|---|---|
| Outage | MCP process unavailable | DEGRADED | outage reason + recovery action | <= 10s |
| Intermittent timeout | MCP request timeout | DEGRADED | timeout reason + retry guidance | <= 10s |
| Partial read failure | one package path unreadable | DEGRADED | partial-read reason + validation action | <= 10s |
