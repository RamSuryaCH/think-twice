# Eval summary

- Model: claude-haiku-5.5 (Ollama None)
- Temperature 0.7, num_ctx 6144, num_predict 1200
- Runs 2, seeds [1, 2]
- Skill sha256 028af3f0e592, lite skill sha256 6e2de3f91a30, tasks sha256 00d0e6a7a971
- Date 2026-12-04T19:12:11+05:30

Error rows: baseline 0, cot 0, think-twice 0, think-twice-lite 0

## Metrics across runs (mean ± stdev)

| Metric | baseline | cot | think-twice | think-twice-lite |
|---|---|---|---|---|
| Accuracy (strict, errors and unparsed count as wrong) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Accuracy among parsed answers | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Format rate (final answer parsed) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Mean anchor hits | 0.885 ± 0.044 | 0.948 ± 0.000 | 0.917 ± 0.000 | 0.943 ± 0.007 |
| Mean invented identifiers per response | 1.031 ± 0.044 | 1.562 ± 0.088 | 1.750 ± 0.088 | 0.719 ± 0.575 |
| Verification rate | 0.000 ± 0.000 | 0.000 ± 0.000 | 0.156 ± 0.044 | 1.000 ± 0.000 |
| Mean prompt tokens | n/a | n/a | n/a | n/a |
| Mean completion tokens | n/a | n/a | n/a | n/a |
| Mean wall seconds per response | 11.76 ± 0.25 | 12.89 ± 0.52 | 13.67 ± 0.46 | 14.62 ± 1.75 |

## Per-run values

### baseline

| Metric | run 0 | run 1 |
|---|---|---|
| Accuracy (strict, errors and unparsed count as wrong) | 1.000 | 1.000 |
| Accuracy among parsed answers | 1.000 | 1.000 |
| Format rate (final answer parsed) | 1.000 | 1.000 |
| Mean anchor hits | 0.917 | 0.854 |
| Mean invented identifiers per response | 1.000 | 1.062 |
| Verification rate | 0.000 | 0.000 |
| Mean prompt tokens | n/a | n/a |
| Mean completion tokens | n/a | n/a |
| Mean wall seconds per response | 11.58 | 11.93 |

### cot

| Metric | run 0 | run 1 |
|---|---|---|
| Accuracy (strict, errors and unparsed count as wrong) | 1.000 | 1.000 |
| Accuracy among parsed answers | 1.000 | 1.000 |
| Format rate (final answer parsed) | 1.000 | 1.000 |
| Mean anchor hits | 0.948 | 0.948 |
| Mean invented identifiers per response | 1.500 | 1.625 |
| Verification rate | 0.000 | 0.000 |
| Mean prompt tokens | n/a | n/a |
| Mean completion tokens | n/a | n/a |
| Mean wall seconds per response | 12.52 | 13.25 |

### think-twice

| Metric | run 0 | run 1 |
|---|---|---|
| Accuracy (strict, errors and unparsed count as wrong) | 1.000 | 1.000 |
| Accuracy among parsed answers | 1.000 | 1.000 |
| Format rate (final answer parsed) | 1.000 | 1.000 |
| Mean anchor hits | 0.917 | 0.917 |
| Mean invented identifiers per response | 1.812 | 1.688 |
| Verification rate | 0.188 | 0.125 |
| Mean prompt tokens | n/a | n/a |
| Mean completion tokens | n/a | n/a |
| Mean wall seconds per response | 13.99 | 13.35 |

### think-twice-lite

| Metric | run 0 | run 1 |
|---|---|---|
| Accuracy (strict, errors and unparsed count as wrong) | 1.000 | 1.000 |
| Accuracy among parsed answers | 1.000 | 1.000 |
| Format rate (final answer parsed) | 1.000 | 1.000 |
| Mean anchor hits | 0.938 | 0.948 |
| Mean invented identifiers per response | 0.312 | 1.125 |
| Verification rate | 1.000 | 1.000 |
| Mean prompt tokens | n/a | n/a |
| Mean completion tokens | n/a | n/a |
| Mean wall seconds per response | 13.38 | 15.86 |

## Strict accuracy by category (mean across runs)

| Category | baseline | cot | think-twice | think-twice-lite |
|---|---|---|---|---|
| debugging | 1.000 | 1.000 | 1.000 | 1.000 |
| ambiguous spec | 1.000 | 1.000 | 1.000 | 1.000 |
| estimation | 1.000 | 1.000 | 1.000 | 1.000 |
| code review | 1.000 | 1.000 | 1.000 | 1.000 |

## think-twice: first impulse vs final answer

First impulse parsed: 2/32 (0.062). Rows with both parsed: 0.

| Outcome | Count | Rate of paired rows |
|---|---|---|
| changed (impulse grade != final grade) | 0 | n/a |
| helped (impulse wrong, final right) | 0 | n/a |
| hurt (impulse right, final wrong) | 0 | n/a |
| both right | 0 | n/a |
| both wrong | 0 | n/a |

## think-twice-lite: first impulse vs final answer

First impulse parsed: 32/32 (1.000). Rows with both parsed: 31.

| Outcome | Count | Rate of paired rows |
|---|---|---|
| changed (impulse grade != final grade) | 12 | 0.387 |
| helped (impulse wrong, final right) | 12 | 0.387 |
| hurt (impulse right, final wrong) | 0 | 0.000 |
| both right | 19 | 0.613 |
| both wrong | 0 | 0.000 |

## Paired per-task correct counts (correct / runs)

| Task | Category | baseline | cot | think-twice | think-twice-lite |
|---|---|---|---|---|---|
| debug-1 | debugging | 2/2 | 2/2 | 2/2 | 2/2 |
| debug-2 | debugging | 2/2 | 2/2 | 2/2 | 2/2 |
| debug-3 | debugging | 2/2 | 2/2 | 2/2 | 2/2 |
| debug-4 | debugging | 2/2 | 2/2 | 2/2 | 2/2 |
| spec-1 | ambiguous spec | 2/2 | 2/2 | 2/2 | 2/2 |
| spec-2 | ambiguous spec | 2/2 | 2/2 | 2/2 | 2/2 |
| spec-3 | ambiguous spec | 2/2 | 2/2 | 2/2 | 2/2 |
| spec-4 | ambiguous spec | 2/2 | 2/2 | 2/2 | 2/2 |
| est-1 | estimation | 2/2 | 2/2 | 2/2 | 2/2 |
| est-2 | estimation | 2/2 | 2/2 | 2/2 | 2/2 |
| est-3 | estimation | 2/2 | 2/2 | 2/2 | 2/2 |
| est-4 | estimation | 2/2 | 2/2 | 2/2 | 2/2 |
| review-1 | code review | 2/2 | 2/2 | 2/2 | 2/2 |
| review-2 | code review | 2/2 | 2/2 | 2/2 | 2/2 |
| review-3 | code review | 2/2 | 2/2 | 2/2 | 2/2 |
| review-4 | code review | 2/2 | 2/2 | 2/2 | 2/2 |
