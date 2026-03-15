# US1 Fail-First Readiness Tests

## Scope
Validate that readiness checks fail before proper MCP configuration and pass only after local read-only setup is correct.

## Negative Tests (must fail first)
- [ ] MCP executable missing -> `availability=FAIL`.
- [ ] MCP version not pinned -> readiness rejected.
- [ ] Mission package read returns unstructured output -> `model_read=FAIL`.
- [ ] Technical package read returns unstructured output -> `model_read=FAIL`.

## Positive Exit Tests
- [ ] Mission package (`Purpose/MissionPackage.sysml`) returns structured model elements.
- [ ] Technical package (`Technical/TechnicalComponentsPackage.sysml`) returns structured model elements.
- [ ] Aggregate status becomes `PASS` only when all checks pass.
