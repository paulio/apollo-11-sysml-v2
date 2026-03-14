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
