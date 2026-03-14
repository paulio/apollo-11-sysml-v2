# Quickstart: Enable and Validate SysML MCP

## Goal
Enable local SysML MCP interpretation for this repository with a pinned `syster` version, then validate readiness, fallback behavior, and benchmark accuracy.

## Prerequisites
- Local clone of this repository.
- VS Code with Copilot chat enabled.
- Local execution permissions for repository scripts.
- Maintainer-approved pinned `syster` version selected for this branch.

## Step 1: Confirm repository context
1. Open the repository root in VS Code.
2. Confirm key model files are present (`Apollo11Model.sysml` and package directories).

## Step 2: Configure pinned SysML MCP dependency
1. Add/update local MCP configuration to point to `syster` at the approved pinned version.
2. Ensure configuration enforces:
   - Local-only execution
   - Repository-root path boundary
   - Read-only model operations
3. Record the pinned version and date in feature notes for upgrade traceability.

## Step 3: Run readiness validation
1. Execute MCP availability check.
2. Execute a model-read smoke test against:
   - One mission package artifact (for example from `Purpose/` or `Execution/`)
   - One technical package artifact (from `Technical/`)
3. Verify validation output includes pass/fail status and diagnostics.
4. Save validation output as a `ValidationResult` record.

## Step 4: Validate response contracts
1. Issue at least one model question in healthy mode.
2. Confirm response includes:
   - `contextMode=FULL_CONTEXT`
   - Artifact evidence references (repository paths + model elements)
3. Simulate MCP outage/unavailability.
4. Confirm degraded response includes:
   - `contextMode=DEGRADED`
   - Clear outage reason
   - Recovery action
   - Returned within 10 seconds target

## Step 5: Run benchmark comparison
1. Use the fixed, versioned 30-question benchmark set.
2. Run baseline scoring (without MCP, or prior known baseline if already captured).
3. Run post-enablement scoring with MCP active.
4. Record:
   - Correctness percentage (target >= 90%)
   - Evidence coverage percentage (target >= 95%)
   - Degraded-mode latency compliance (target >= 95% under 10s)

## Step 6: Document and hand off
1. Capture readiness and benchmark outcomes under this feature directory.
2. Confirm pinned `syster` version, upgrade policy, and rollback approach are documented.
3. Proceed to task breakdown (`tasks.md`) once all gates pass.
