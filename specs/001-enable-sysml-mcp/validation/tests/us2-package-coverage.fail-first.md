# US2 Fail-First Package Coverage Checks

## Scope
Ensure benchmark exercises functional and logical package queries.

## Negative Checks
- [ ] FAIL when no question targets `Function/FunctionsPackage.sysml`.
- [ ] FAIL when no question targets `Logical/LogicalComponentsPackage.sysml`.
- [ ] FAIL when package references are missing in evidence.

## Positive Checks
- [ ] PASS when benchmark includes explicit functional + logical package prompts.
- [ ] PASS when scored outputs include matching evidence entries.
