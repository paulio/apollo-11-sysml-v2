# Readiness Runbook

## Purpose
Execute and triage local SysML MCP readiness checks.

## Procedure
1. Verify pinned `syster` version is recorded.
2. Verify configuration is local-only and read-only.
3. Run availability check.
4. Run mission package read check.
5. Run technical package read check.
6. Run access boundary denials.
7. Save output to `validation/readiness.sample.json` (or a dated file).

## Triage Guide
- `availability=FAIL`: validate binary path, version pin, and startup arguments.
- `model_read=FAIL`: validate package path and structured response mode.
- `access_boundary=FAIL`: verify root-path and read-only guard settings.

## Completion Criteria
- All three checks are `PASS`.
- Output conforms to `contracts/mcp-readiness-contract.md`.
