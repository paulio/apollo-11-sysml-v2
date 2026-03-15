# Contract: Model-Grounded Response

## Purpose
Define stable response shape for model questions in healthy and degraded modes.

## Output Schema
```json
{
  "responseId": "string",
  "queryId": "string",
  "contextMode": "FULL_CONTEXT|DEGRADED",
  "answerText": "string",
  "evidence": [
    {
      "artifactPath": "string",
      "packageName": "string",
      "elementName": "string",
      "confidence": 0.0
    }
  ],
  "degradedReason": "string",
  "recoveryAction": "string",
  "latencyMs": 0
}
```

## Mode Requirements
- `FULL_CONTEXT` mode:
  - `evidence` must be non-empty.
  - Each `artifactPath` must be repository-relative and point to `.sysml` artifacts.
- `DEGRADED` mode:
  - `degradedReason` and `recoveryAction` are required.
  - `latencyMs` should be <= 10000 for target compliance.

## Common Response Status Vocabulary
- `FULL_CONTEXT`: MCP available; answer grounded in model artifacts.
- `DEGRADED`: MCP unavailable or partially unavailable; best-effort fallback with outage notice.
- `PASS`: Validation or check completed successfully.
- `FAIL`: Validation or check did not meet contract expectations.

All readiness, benchmark, and degraded-mode artifacts must use this vocabulary exactly.

## Evidence Requirements
- `evidence` entries are required in `FULL_CONTEXT` mode.
- Each evidence item must include:
  - `artifactPath`
  - `packageName`
  - `elementName`
- `artifactPath` must resolve within repository root and end with `.sysml`.
- Evidence should include at least one mission/function/logical/technical package reference based on query scope.
- If evidence cannot be produced due to outage, response must switch to `DEGRADED` mode.

## UX Consistency Requirements
- Terminology must be consistent across responses:
  - `FULL_CONTEXT`: model-grounded answer
  - `DEGRADED`: fallback interpretation with outage notice
- Recovery guidance must provide a concrete next step (for example rerun readiness check).

## Degraded-Mode Response Examples

### Outage example
```json
{
  "responseId": "resp-001",
  "queryId": "q-001",
  "contextMode": "DEGRADED",
  "answerText": "I cannot access the SysML MCP service right now. This summary is best-effort without model-grounded evidence.",
  "evidence": [],
  "degradedReason": "MCP server unavailable",
  "recoveryAction": "Run readiness validation and retry when availability returns PASS",
  "latencyMs": 1900
}
```

### Partial-read failure example
```json
{
  "responseId": "resp-002",
  "queryId": "q-002",
  "contextMode": "DEGRADED",
  "answerText": "I reached the MCP service but could not read all requested packages. This answer may be incomplete.",
  "evidence": [],
  "degradedReason": "Partial read failure for one or more package paths",
  "recoveryAction": "Validate repository path access and rerun readiness checks",
  "latencyMs": 2500
}
```
