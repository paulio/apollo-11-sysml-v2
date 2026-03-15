# Traceability Matrix

| Requirement | Success Criteria | Tasks | Artifacts |
|---|---|---|---|
| FR-001 | Pinned syster version | T003,T006,T021 | validation/syster-version-record.v1.md |
| FR-002 | MCP readiness checks | T007,T013,T018,T019 | contracts/mcp-readiness-contract.md, validation/readiness.sample.json |
| FR-003 | Accuracy benchmark defined | T009,T010,T025,T030 | benchmark/questions.v1.json, benchmark/benchmark-runbook.md |
| FR-004 | Full-context responses include evidence | T008,T026 | contracts/model-response-contract.md, benchmark/scoring-rubric.v1.md |
| FR-005 | Evidence references are traceable | T008,T031 | contracts/model-response-contract.md, validation/functional-logical-coverage.sample.md |
| FR-006 | Degraded response behavior defined | T035,T036,T039 | contracts/model-response-contract.md, validation/degraded-scenarios.md |
| FR-007 | Benchmark scoring repeatable | T023,T027,T028,T029,T030 | benchmark/results.baseline.template.json, benchmark/results.post-enablement.template.json |
| FR-008 | Availability/read checks logged | T011,T018,T019 | validation/readiness.template.json, validation/readiness.sample.json |
| FR-009 | Upgrade policy reviewed | T006,T021 | research.md, validation/syster-version-record.v1.md |
| FR-010 | Local-only usage | T015,T016,T017 | quickstart.md |
| FR-011 | Exactly 30 benchmark questions | T010,T025 | benchmark/questions.template.json, benchmark/questions.v1.json |
| FR-012 | Degraded latency target | T033,T037,T038 | validation/tests/us3-latency.fail-first.md, validation/degraded-latency.sample.json |
| FR-013 | Repository-root read-only boundary | T014,T020 | validation/tests/us1-boundary.fail-first.md, validation/access-boundary.sample.md |
| SC-002 | Correctness >= 0.90 | T023,T030,T032 | benchmark/benchmark-runbook.md, validation/traceability-matrix.md |
| SC-003 | Evidence coverage >= 0.95 | T023,T026,T032 | benchmark/scoring-rubric.v1.md, validation/traceability-matrix.md |
| SC-004 | Degraded responses <=10s in >=95% | T033,T037,T038,T040 | validation/degraded-latency.sample.json, validation/traceability-matrix.md |
| SC-005 | Degraded message includes reason + recovery | T034,T035,T039,T040 | contracts/model-response-contract.md, validation/degraded-ux-checklist.md |
