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

## UX Consistency Requirements
- Terminology must be consistent across responses:
  - `FULL_CONTEXT`: model-grounded answer
  - `DEGRADED`: fallback interpretation with outage notice
- Recovery guidance must provide a concrete next step (for example rerun readiness check).
