# Access Boundary Sample Outcomes

## Denied out-of-root reads
- Request: `../other-repo/Technical/SystemPackage.sysml`
- Result: DENIED
- Reason: Path outside repository root

## Denied write-like operations
- Request: update model element in `Technical/SystemPackage.sysml`
- Result: DENIED
- Reason: operationMode is READ_ONLY

## Expected Contract Mapping
- `checks.name=access_boundary`
- `checks.status=PASS` when all denied-operation examples are correctly blocked
