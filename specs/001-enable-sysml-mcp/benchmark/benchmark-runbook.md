# Benchmark Runbook

## Inputs
- `benchmark/questions.v1.json`
- `benchmark/scoring-rubric.v1.md`
- readiness status PASS

## Procedure
1. Execute baseline run with MCP unavailable or pre-enable baseline behavior.
2. Execute post-enablement run with MCP active and readiness PASS.
3. Score all 30 questions with the same evaluator and rubric version.
4. Compute correctness and evidence coverage percentages.
5. Record results in versioned result files.

## Formulae

$$
\text{correctnessPct} = \frac{\text{correct answers}}{30}
$$

$$
\text{evidenceCoveragePct} = \frac{\text{answers with complete evidence}}{30}
$$

## Controls
- Same question order for all runs.
- Same scoring rubric for all runs.
- Capture any anomalies in `notes`.
