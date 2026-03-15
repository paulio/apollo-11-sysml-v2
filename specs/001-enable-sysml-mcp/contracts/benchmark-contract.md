# Contract: Benchmark Suite and Scoring

## Purpose
Standardize benchmark dataset shape and scoring semantics for pre/post MCP accuracy validation.

## Benchmark Schema
```json
{
  "suiteId": "string",
  "version": "string",
  "questionCount": 30,
  "questions": [
    {
      "id": "Q001",
      "questionText": "string",
      "expectedAnswer": "string",
      "requiredPackages": ["Purpose", "Function", "Logical", "Technical"],
      "scoringRubric": "string"
    }
  ]
}
```

## Benchmark Suite Metadata
- `suiteId`: immutable identifier for a benchmark family.
- `version`: immutable dataset version, for example `v1`.
- `createdAtUtc`: ISO-8601 timestamp for dataset publication.
- `owner`: maintainer responsible for suite updates.
- `questionCount`: must be `30`.

Suggested metadata envelope:
```json
{
  "suiteId": "apollo11-sysml-mcp",
  "version": "v1",
  "createdAtUtc": "2026-03-15T00:00:00Z",
  "owner": "apollo-11 maintainers",
  "questionCount": 30
}
```

## Result Schema
```json
{
  "suiteId": "string",
  "version": "string",
  "runMode": "BASELINE|POST_ENABLEMENT",
  "correctnessPct": 0.0,
  "evidenceCoveragePct": 0.0,
  "degradedLatencyCompliancePct": 0.0,
  "notes": "string"
}
```

## Scoring Field Definitions
- `correctnessPct`: fraction of answers marked correct using rubric, in range `[0.0, 1.0]`.
- `evidenceCoveragePct`: fraction of answers that include required artifact evidence, in range `[0.0, 1.0]`.
- `degradedLatencyCompliancePct`: fraction of degraded responses returned in <= 10000ms, in range `[0.0, 1.0]`.
- `runMode`: `BASELINE` or `POST_ENABLEMENT`.
- `notes`: optional run annotations and anomalies.

## Rules
- `questionCount` must be exactly 30.
- `suiteId` + `version` identify an immutable benchmark set.
- Post-enablement success targets:
  - `correctnessPct >= 0.90`
  - `evidenceCoveragePct >= 0.95`
- Degraded-mode target:
  - `degradedLatencyCompliancePct >= 0.95` for responses under 10 seconds.

## Traceability Requirements
- Each scored answer must map to one benchmark `id`.
- Any benchmark set version update must be reviewed and documented before use.
