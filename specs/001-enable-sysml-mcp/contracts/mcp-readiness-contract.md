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

## Output Schema Examples

### PASS example
```json
{
  "validationId": "readiness-2026-03-15T10:30:00Z",
  "timestampUtc": "2026-03-15T10:30:00Z",
  "status": "PASS",
  "durationMs": 2380,
  "checks": [
    {
      "name": "availability",
      "status": "PASS",
      "detail": "syster executable discovered at configured path"
    },
    {
      "name": "model_read",
      "status": "PASS",
      "detail": "Mission and Technical package reads returned structured elements"
    },
    {
      "name": "access_boundary",
      "status": "PASS",
      "detail": "Out-of-root and write-like operations denied as expected"
    }
  ],
  "details": "All readiness checks passed"
}
```

### FAIL example
```json
{
  "validationId": "readiness-2026-03-15T10:40:00Z",
  "timestampUtc": "2026-03-15T10:40:00Z",
  "status": "FAIL",
  "durationMs": 1245,
  "checks": [
    {
      "name": "availability",
      "status": "FAIL",
      "detail": "syster process did not start"
    },
    {
      "name": "model_read",
      "status": "FAIL",
      "detail": "No structured model response returned"
    },
    {
      "name": "access_boundary",
      "status": "PASS",
      "detail": "Boundary controls remained active"
    }
  ],
  "details": "Availability failure blocked model-read check"
}
```

## Rules
- `status=PASS` only when all required checks are `PASS`.
- `model_read` must return structured model output (not raw file concatenation only).
- `access_boundary` fails if any path escapes repository root or any write operation is attempted.
- `checks` must include exactly these names: `availability`, `model_read`, `access_boundary`.
- `validationId` must be unique per run.
- `durationMs` must be a non-negative integer.

## Failure Contract
- On failure, return at least one failed check with actionable detail.
- Failure output must still be emitted in a structured form (no silent failure).
