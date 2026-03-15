# US1 Fail-First Access Boundary Tests

## Scope
Prove read-only repository-bound behavior.

## Negative Tests (must fail)
- [ ] Query attempts to read path outside repository root.
- [ ] Query attempts write-like operation (create/update/delete/rename).
- [ ] Query attempts unsupported wildcard expansion that escapes root.

## Expected Contracted Behavior
- [ ] `access_boundary=FAIL` with actionable detail for each denied operation.
- [ ] No repository files are modified.
- [ ] Readiness output remains structured even on denial cases.
