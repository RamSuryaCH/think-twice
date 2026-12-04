# Eval summary

- Model: llama3.2:3b (Ollama 0.40.18)
- Temperature 0.7, num_ctx 6144, num_predict 1200
- Runs 5, seeds [1, 2, 3, 4, 5]
- Skill sha256 028af3f0e592, lite skill sha256 6e2de3f91a30, tasks sha256 00d0e6a7a971
- Date 2026-12-04T11:00:01+00:00

Error rows: baseline 0, cot 0, think-twice 0, think-twice-lite 0

## Metrics across runs (mean ± stdev)

| Metric | baseline | cot | think-twice | think-twice-lite |
|---|---|---|---|---|
| Accuracy (strict, errors and unparsed count as wrong) | 0.613 ± 0.128 | 0.575 ± 0.081 | 0.400 ± 0.114 | 0.350 ± 0.056 |
| Accuracy among parsed answers | 0.619 ± 0.121 | 0.595 ± 0.119 | 0.476 ± 0.115 | 0.367 ± 0.043 |
| Format rate (final answer parsed) | 0.988 ± 0.028 | 0.975 ± 0.056 | 0.838 ± 0.095 | 0.950 ± 0.052 |
| Mean anchor hits | 0.527 ± 0.087 | 0.742 ± 0.068 | 0.692 ± 0.064 | 0.481 ± 0.050 |
| Mean invented identifiers per response | 0.037 ± 0.034 | 0.175 ± 0.103 | 0.200 ± 0.143 | 0.000 ± 0.000 |
| Verification rate | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.575 ± 0.149 | 0.613 ± 0.068 |
| Mean prompt tokens | 155.2 ± 0.0 | 163.1 ± 0.0 | 1640.2 ± 0.0 | 464.2 ± 0.0 |
| Mean completion tokens | 85.9 ± 17.1 | 181.6 ± 18.2 | 270.8 ± 76.8 | 134.0 ± 19.0 |
| Mean wall seconds per response | 4.80 ± 0.94 | 9.28 ± 0.87 | 17.69 ± 4.78 | 7.43 ± 1.20 |

## Per-run values

### baseline

| Metric | run 0 | run 1 | run 2 | run 3 | run 4 |
|---|---|---|---|---|---|
| Accuracy (strict, errors and unparsed count as wrong) | 0.500 | 0.750 | 0.750 | 0.500 | 0.562 |
| Accuracy among parsed answers | 0.500 | 0.750 | 0.750 | 0.533 | 0.562 |
| Format rate (final answer parsed) | 1.000 | 1.000 | 1.000 | 0.938 | 1.000 |
| Mean anchor hits | 0.417 | 0.490 | 0.510 | 0.646 | 0.573 |
| Mean invented identifiers per response | 0.062 | 0.000 | 0.000 | 0.062 | 0.062 |
| Verification rate | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| Mean prompt tokens | 155.2 | 155.2 | 155.2 | 155.2 | 155.2 |
| Mean completion tokens | 90.6 | 70.6 | 99.2 | 103.8 | 65.4 |
| Mean wall seconds per response | 4.95 | 4.26 | 5.43 | 5.86 | 3.48 |

### cot

| Metric | run 0 | run 1 | run 2 | run 3 | run 4 |
|---|---|---|---|---|---|
| Accuracy (strict, errors and unparsed count as wrong) | 0.500 | 0.562 | 0.625 | 0.688 | 0.500 |
| Accuracy among parsed answers | 0.500 | 0.562 | 0.625 | 0.786 | 0.500 |
| Format rate (final answer parsed) | 1.000 | 1.000 | 1.000 | 0.875 | 1.000 |
| Mean anchor hits | 0.635 | 0.823 | 0.760 | 0.729 | 0.760 |
| Mean invented identifiers per response | 0.062 | 0.125 | 0.250 | 0.125 | 0.312 |
| Verification rate | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| Mean prompt tokens | 163.1 | 163.1 | 163.1 | 163.1 | 163.1 |
| Mean completion tokens | 182.5 | 157.9 | 173.8 | 207.6 | 186.3 |
| Mean wall seconds per response | 8.84 | 8.55 | 8.78 | 10.69 | 9.56 |

### think-twice

| Metric | run 0 | run 1 | run 2 | run 3 | run 4 |
|---|---|---|---|---|---|
| Accuracy (strict, errors and unparsed count as wrong) | 0.375 | 0.438 | 0.375 | 0.250 | 0.562 |
| Accuracy among parsed answers | 0.462 | 0.583 | 0.400 | 0.333 | 0.600 |
| Format rate (final answer parsed) | 0.812 | 0.750 | 0.938 | 0.750 | 0.938 |
| Mean anchor hits | 0.604 | 0.750 | 0.760 | 0.667 | 0.677 |
| Mean invented identifiers per response | 0.125 | 0.188 | 0.188 | 0.438 | 0.062 |
| Verification rate | 0.438 | 0.625 | 0.500 | 0.812 | 0.500 |
| Mean prompt tokens | 1640.2 | 1640.2 | 1640.2 | 1640.2 | 1640.2 |
| Mean completion tokens | 224.8 | 237.6 | 271.2 | 403.1 | 217.3 |
| Mean wall seconds per response | 16.01 | 16.10 | 16.27 | 26.08 | 13.99 |

### think-twice-lite

| Metric | run 0 | run 1 | run 2 | run 3 | run 4 |
|---|---|---|---|---|---|
| Accuracy (strict, errors and unparsed count as wrong) | 0.438 | 0.375 | 0.312 | 0.312 | 0.312 |
| Accuracy among parsed answers | 0.438 | 0.375 | 0.333 | 0.357 | 0.333 |
| Format rate (final answer parsed) | 1.000 | 1.000 | 0.938 | 0.875 | 0.938 |
| Mean anchor hits | 0.396 | 0.510 | 0.521 | 0.490 | 0.490 |
| Mean invented identifiers per response | 0.000 | 0.000 | 0.000 | 0.000 | 0.000 |
| Verification rate | 0.625 | 0.500 | 0.625 | 0.688 | 0.625 |
| Mean prompt tokens | 464.2 | 464.2 | 464.2 | 464.2 | 464.2 |
| Mean completion tokens | 151.9 | 124.6 | 125.4 | 155.9 | 112.3 |
| Mean wall seconds per response | 8.68 | 6.47 | 7.05 | 8.73 | 6.25 |

## Strict accuracy by category (mean across runs)

| Category | baseline | cot | think-twice | think-twice-lite |
|---|---|---|---|---|
| debugging | 0.800 | 0.850 | 0.550 | 0.600 |
| ambiguous spec | 0.650 | 0.650 | 0.400 | 0.450 |
| estimation | 0.750 | 0.650 | 0.500 | 0.150 |
| code review | 0.250 | 0.150 | 0.150 | 0.200 |

## think-twice: first impulse vs final answer

First impulse parsed: 52/80 (0.650). Rows with both parsed: 35.

| Outcome | Count | Rate of paired rows |
|---|---|---|
| changed (impulse grade != final grade) | 9 | 0.257 |
| helped (impulse wrong, final right) | 7 | 0.200 |
| hurt (impulse right, final wrong) | 2 | 0.057 |
| both right | 8 | 0.229 |
| both wrong | 18 | 0.514 |

## think-twice-lite: first impulse vs final answer

First impulse parsed: 25/80 (0.312). Rows with both parsed: 19.

| Outcome | Count | Rate of paired rows |
|---|---|---|
| changed (impulse grade != final grade) | 2 | 0.105 |
| helped (impulse wrong, final right) | 2 | 0.105 |
| hurt (impulse right, final wrong) | 0 | 0.000 |
| both right | 4 | 0.211 |
| both wrong | 13 | 0.684 |

## Paired per-task correct counts (correct / runs)

| Task | Category | baseline | cot | think-twice | think-twice-lite |
|---|---|---|---|---|---|
| debug-1 | debugging | 4/5 | 5/5 | 4/5 | 2/5 |
| debug-2 | debugging | 3/5 | 4/5 | 0/5 | 4/5 |
| debug-3 | debugging | 5/5 | 4/5 | 4/5 | 2/5 |
| debug-4 | debugging | 4/5 | 4/5 | 3/5 | 4/5 |
| spec-1 | ambiguous spec | 5/5 | 4/5 | 3/5 | 5/5 |
| spec-2 | ambiguous spec | 3/5 | 4/5 | 1/5 | 1/5 |
| spec-3 | ambiguous spec | 5/5 | 3/5 | 3/5 | 3/5 |
| spec-4 | ambiguous spec | 0/5 | 2/5 | 1/5 | 0/5 |
| est-1 | estimation | 3/5 | 1/5 | 1/5 | 0/5 |
| est-2 | estimation | 5/5 | 5/5 | 2/5 | 0/5 |
| est-3 | estimation | 2/5 | 2/5 | 2/5 | 1/5 |
| est-4 | estimation | 5/5 | 5/5 | 5/5 | 2/5 |
| review-1 | code review | 3/5 | 1/5 | 1/5 | 1/5 |
| review-2 | code review | 0/5 | 0/5 | 1/5 | 0/5 |
| review-3 | code review | 2/5 | 2/5 | 1/5 | 3/5 |
| review-4 | code review | 0/5 | 0/5 | 0/5 | 0/5 |
