# Data Model: Enable SysML MCP Model Interpretation

## Entity: MCPToolingConfiguration
- Description: Repository-scoped configuration that controls local SysML MCP behavior.
- Fields:
  - `toolName` (string, required): Must be `syster`.
  - `toolVersion` (string, required): Pinned semantic version.
  - `executionMode` (enum, required): `LOCAL_ONLY`.
  - `repoRoot` (string, required): Absolute or workspace-relative repository root.
  - `allowedPathPrefix` (string, required): Must resolve under repository root.
  - `operationMode` (enum, required): `READ_ONLY`.
  - `upgradePolicy` (enum, required): `MAINTAINER_REVIEW_REQUIRED`.
- Validation rules:
  - `toolVersion` must be pinned (no ranges or floating tags).
  - `allowedPathPrefix` must be equal to or nested under `repoRoot`.
  - `operationMode` must reject write-capable operations.

## Entity: ValidationResult
- Description: Record of MCP availability and model-read readiness checks.
- Fields:
  - `validationId` (string, required): Unique identifier.
  - `timestampUtc` (datetime, required)
  - `status` (enum, required): `PASS` | `FAIL`.
  - `checks` (array, required): List of individual check outcomes.
  - `durationMs` (integer, required): End-to-end validation duration.
  - `details` (string, optional): Error or diagnostic summary.
- Validation rules:
  - `checks` must contain at least availability + model-read checks.
  - `status` is `PASS` only if all required checks pass.

## Entity: ModelQuery
- Description: A natural-language prompt requesting SysML-derived information.
- Fields:
  - `queryId` (string, required)
  - `questionText` (string, required)
  - `packagesInScope` (array, required): Mission/Function/Logical/Technical package hints.
  - `requestedAtUtc` (datetime, required)
- Validation rules:
  - `questionText` must be non-empty.
  - `packagesInScope` may be empty for broad queries but must stay within repository model domain.

## Entity: ModelGroundedResponse
- Description: User-facing answer generated with either full MCP context or degraded mode.
- Fields:
  - `responseId` (string, required)
  - `queryId` (string, required)
  - `contextMode` (enum, required): `FULL_CONTEXT` | `DEGRADED`.
  - `answerText` (string, required)
  - `evidence` (array, required in `FULL_CONTEXT` mode): Artifact references.
  - `degradedReason` (string, required in `DEGRADED` mode)
  - `recoveryAction` (string, required in `DEGRADED` mode)
  - `latencyMs` (integer, required)
- Validation rules:
  - `FULL_CONTEXT` requires at least one evidence item.
  - `DEGRADED` requires both `degradedReason` and `recoveryAction`.
  - `latencyMs` for degraded mode should satisfy <= 10000ms target.

## Entity: EvidenceReference
- Description: Traceable link to a SysML artifact used in the answer.
- Fields:
  - `artifactPath` (string, required): Repository-relative `.sysml` path.
  - `packageName` (string, required)
  - `elementName` (string, required)
  - `confidence` (number, optional): 0.0-1.0.
- Validation rules:
  - `artifactPath` must resolve within repository root.
  - `packageName` must match known package naming conventions.

## Entity: BenchmarkSuite
- Description: Versioned benchmark definition and outcomes for 30 fixed questions.
- Fields:
  - `suiteId` (string, required)
  - `version` (string, required)
  - `questionCount` (integer, required): Must equal 30.
  - `questions` (array, required)
  - `baselineScore` (number, optional)
  - `postEnablementScore` (number, optional)
  - `evidenceCoveragePct` (number, optional)
- Validation rules:
  - `questionCount` must equal length of `questions`.
  - `questionCount` must be exactly 30.
  - `postEnablementScore` target is >= 0.90.

## Relationships
- `MCPToolingConfiguration` 1..* `ValidationResult`
- `ModelQuery` 1..1 `ModelGroundedResponse`
- `ModelGroundedResponse` 1..* `EvidenceReference` when `contextMode=FULL_CONTEXT`
- `BenchmarkSuite` 1..* `ModelQuery`
- `BenchmarkSuite` aggregates scoring derived from related `ModelGroundedResponse` records

## State Transitions

### MCP readiness lifecycle
1. `NOT_CONFIGURED` -> `CONFIGURED_PINNED`
2. `CONFIGURED_PINNED` -> `READY` (after PASS validation)
3. `READY` -> `DEGRADED` (if availability/model-read checks fail)
4. `DEGRADED` -> `READY` (after successful recovery validation)

### Query-response lifecycle
1. `RECEIVED` -> `PROCESSING`
2. `PROCESSING` -> `FULL_CONTEXT_RESPONDED` or `DEGRADED_RESPONDED`
3. `*_RESPONDED` -> `RECORDED` (when evidence/latency metadata persisted for benchmark/observability)
