# Benchmark Scoring Rubric v1

## Correctness
- 1.0: Answer is correct, complete, and aligned to expected model content.
- 0.5: Partially correct or missing key detail.
- 0.0: Incorrect or unsupported by model content.

## Evidence Coverage
- Required evidence per answer:
  - artifact path
  - package name
  - element name
- Score as covered only when all required evidence fields are present and valid.

## Aggregation
For each run:

$$
\text{correctnessPct} = \frac{\sum_i \text{correctnessScore}_i}{N}
$$

$$
\text{evidenceCoveragePct} = \frac{\text{answers with valid evidence}}{N}
$$

Where $N=30$.
