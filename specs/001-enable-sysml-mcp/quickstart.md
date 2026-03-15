# Quickstart: Enable and Validate SysML MCP

## Goal
Enable local SysML MCP interpretation for this repository with a pinned `syster` version, then validate readiness, fallback behavior, and benchmark accuracy.

## Prerequisites
- Local clone of this repository.
- VS Code with Copilot chat enabled.
- Local execution permissions for repository scripts.
- Maintainer-approved pinned `syster` version selected for this branch.
- Rust toolchain installed from https://rustup.rs/ (provides `cargo`).

## MCP Configuration Snippet (Pinned Version Required)
Use a local MCP configuration that includes an explicit pinned `version` field.

```json
{
   "servers": {
      "sysml": {
         "type": "stdio",
         "command": "py",
         "args": [
            "-3",
            "scripts/syster_mcp_server.py",
            "--repo-root",
            "D:/apollo-11",
            "--allowed-path-prefix",
            "D:/apollo-11",
            "--pinned-version",
            "0.0.0"
         ]
      }
   }
}
```

Replace `0.0.0` with the approved pinned version. Do not use floating tags or ranges.

## Step 1: Confirm repository context
1. Open the repository root in VS Code.
2. Confirm key model files are present (`Apollo11Model.sysml` and package directories).

## Step 2: Install pinned syster CLI
1. Verify Rust/Cargo is available:

```powershell
cargo --version
```

2. Install the approved pinned CLI version:

```powershell
cargo install syster-cli --version 0.4.3-alpha --locked
```

3. Ensure the cargo user bin directory is in PATH (Windows default: `%USERPROFILE%\\.cargo\\bin`).
4. Verify the CLI is discoverable and version-pinned:

```powershell
syster --version
```

Expected output includes `syster 0.4.3-alpha`.

## Step 3: Configure pinned SysML MCP dependency
1. Add/update local MCP configuration to point to `syster` at the approved pinned version.
2. Ensure configuration enforces:
   - Local-only execution
   - Repository-root path boundary
   - Read-only model operations
3. Record the pinned version and date in feature notes for upgrade traceability.

### Optional helper (Windows)
Use the repository script to install/update user MCP config for VS Code and VS Code Insiders:

```powershell
./scripts/install_user_mcp_fallback.ps1 -PinnedVersion 0.4.3-alpha -Force
```

Then restart MCP servers in VS Code (`MCP: List Servers` -> `sysml` -> `Restart`).

### Exact local-only setup checklist
1. Set `mode=LOCAL_ONLY`.
2. Set `repoRoot` and `allowedPathPrefix` to this repository root.
3. Set `operationMode=READ_ONLY`.
4. Confirm write-like operations are denied (create/update/delete/rename).
5. Persist the approved version in `validation/syster-version-record.v1.md`.

## Step 4: Run readiness validation
1. Execute MCP availability check.
2. Execute a model-read smoke test against:
   - One mission package artifact (for example from `Purpose/` or `Execution/`)
   - One technical package artifact (from `Technical/`)
3. Verify validation output includes pass/fail status and diagnostics.
4. Save validation output as a `ValidationResult` record.

### Mission-package readiness scenario
- Prompt: "Summarize mission goals from `Purpose/MissionPackage.sysml` and cite artifact evidence."
- PASS criteria:
   - `contextMode=FULL_CONTEXT`
   - Evidence includes `Purpose/MissionPackage.sysml`
   - At least one mission element name is returned

### Technical-package readiness scenario
- Prompt: "List core technical components from `Technical/TechnicalComponentsPackage.sysml` with evidence."
- PASS criteria:
   - `contextMode=FULL_CONTEXT`
   - Evidence includes `Technical/TechnicalComponentsPackage.sysml`
   - At least one technical element name is returned

## Step 5: Validate response contracts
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

## Step 6: Run benchmark comparison
1. Use the fixed, versioned 30-question benchmark set.
2. Run baseline scoring (without MCP, or prior known baseline if already captured).
3. Run post-enablement scoring with MCP active.
4. Record:
   - Correctness percentage (target >= 90%)
   - Evidence coverage percentage (target >= 95%)
   - Degraded-mode latency compliance (target >= 95% under 10s)

### Benchmark execution and repeatability controls
1. Use only `benchmark/questions.v1.json` (immutable versioned set).
2. Use one scoring rubric version per run (`benchmark/scoring-rubric.v1.md`).
3. Keep runtime settings constant across baseline and post-enablement runs.
4. Use the same evaluator and same question order.
5. Record run metadata in results files, including date, evaluator, and version IDs.
6. Reject runs where question count is not exactly 30.

## Step 7: Degraded-mode timing measurement
1. Simulate outage scenarios documented in `validation/degraded-scenarios.md`.
2. Measure latency per response in milliseconds.
3. Compute compliance as:

$$
   ext{compliance} = \frac{\text{responses with latency} \le 10000\ \text{ms}}{\text{total degraded responses}}
$$

4. The target is `>= 0.95`.

## Step 8: Document and hand off
1. Capture readiness and benchmark outcomes under this feature directory.
2. Confirm pinned `syster` version, upgrade policy, and rollback approach are documented.
3. Proceed to task breakdown (`tasks.md`) once all gates pass.

