# Contract: MCP Readiness Validation

## Purpose
Define the minimum validation interface and acceptance criteria for SysML MCP availability and scoped model-read readiness.

## Inputs
- `configuration`: `MCPToolingConfiguration`
- `checkScope`:
  - Availability check
  - Model-read check
  - Access-boundary check (repo-root + read-only)

## Output Schema
```json
{
  "validationId": "string",
  "timestampUtc": "ISO-8601 datetime",
  "status": "PASS|FAIL",
  "durationMs": 0,
  "checks": [
    {
      "name": "availability|model_read|access_boundary",
      "status": "PASS|FAIL",
      "detail": "string"
    }
  ],
  "details": "string"
}
```

## Rules
- `status=PASS` only when all required checks are `PASS`.
- `model_read` must return structured model output (not raw file concatenation only).
- `access_boundary` fails if any path escapes repository root or any write operation is attempted.

## Failure Contract
- On failure, return at least one failed check with actionable detail.
- Failure output must still be emitted in a structured form (no silent failure).
