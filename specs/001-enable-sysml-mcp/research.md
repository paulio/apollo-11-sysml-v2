# Research: Enable SysML MCP Model Interpretation

## Decision 1: MCP deployment model is local-only
- Decision: Run SysML MCP tooling only on the maintainer's local checked-out repository.
- Rationale: Satisfies FR-010 and reduces network, tenancy, and data-exposure risk while keeping setup deterministic.
- Alternatives considered: Shared remote MCP service (rejected due to added operational complexity and policy mismatch).

## Decision 2: SysML MCP dependency strategy uses pinned `syster`
- Decision: Pin `syster` to a specific version and require explicit maintainer review for upgrades.
- Rationale: Aligns with FR-001 and FR-009, avoids silent behavior drift, and supports reproducible troubleshooting.
- Alternatives considered: Floating latest version (rejected due to non-deterministic behavior and rollback difficulty).

## Decision 3: Access boundary is repository-root + read-only operations
- Decision: Limit MCP operations to read-only model interpretation under repository root paths.
- Rationale: Enforces least privilege and directly satisfies FR-013.
- Alternatives considered: Broader filesystem read access (rejected due to security and traceability concerns).

## Decision 4: Readiness verification is contract-driven and logged
- Decision: Define a readiness contract with deterministic checks for tool availability, model read success, and scoped access validation, then log outcomes.
- Rationale: Supports FR-002 and FR-008 with auditable evidence.
- Alternatives considered: Ad hoc manual spot-checking (rejected due to inconsistent outcomes and weak traceability).

## Decision 5: Response contract includes explicit context mode and artifact evidence
- Decision: All model answers carry a `contextMode` (`FULL_CONTEXT` or `DEGRADED`) and evidence references to SysML artifact paths.
- Rationale: Satisfies FR-004 and FR-005 and provides stable user-facing semantics.
- Alternatives considered: Free-form prose-only responses (rejected because evidence can be omitted and status is ambiguous).

## Decision 6: Degraded-mode behavior has strict latency and recovery messaging
- Decision: On MCP outage, return a degraded response within 10 seconds with outage reason and recovery action.
- Rationale: Satisfies FR-006 and FR-012 and keeps user workflows moving.
- Alternatives considered: Waiting indefinitely for MCP retries (rejected due to poor UX and budget violations).

## Decision 7: Accuracy validation uses a fixed, versioned benchmark of 30 questions
- Decision: Store and use a fixed benchmark set of 30 model questions for before/after comparison.
- Rationale: Satisfies FR-011 and SC-002 while enabling reproducible quality measurement.
- Alternatives considered: Dynamic or ad hoc question selection (rejected due to non-repeatable scoring).

## Decision 8: Project testing approach combines scenario tests and benchmark scoring
- Decision: Use scenario-driven readiness/fallback tests plus benchmark correctness scoring and evidence-coverage measurement.
- Rationale: Meets constitution testing and performance gates without introducing unnecessary runtime infrastructure.
- Alternatives considered: Benchmark-only validation (rejected because outage and degraded UX behavior would be under-tested).

## Pinned Syster Dependency Policy

### Policy
- `syster` must be pinned to one exact semantic version.
- Allowed: `1.2.3`.
- Not allowed: `^1.2.3`, `~1.2.3`, `latest`, branch tags.
- Any change to pinned version requires maintainer review and approval before merge.

### Upgrade Review Checklist
- [ ] Proposed version is exact and immutable.
- [ ] Changelog reviewed for breaking behavior in model reads.
- [ ] Readiness checks rerun and recorded as PASS.
- [ ] Benchmark rerun against the same 30-question suite.
- [ ] Degraded-mode latency and messaging revalidated.
- [ ] Rollback version and rollback procedure documented.
- [ ] Approval captured in `validation/syster-version-record.v1.md`.