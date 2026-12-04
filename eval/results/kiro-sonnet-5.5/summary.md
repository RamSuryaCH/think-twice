# Eval summary

- Model: claude-sonnet-5.5 (Ollama None)
- Temperature 0.7, num_ctx 6144, num_predict 1200
- Runs 1, seeds [1]
- Skill sha256 028af3f0e592, lite skill sha256 6e2de3f91a30, tasks sha256 00d0e6a7a971
- Date 2026-12-04T19:12:11+05:30

Error rows: baseline 0, cot 0, think-twice 0, think-twice-lite 0

## Metrics across runs (mean ± stdev)

| Metric | baseline | cot | think-twice | think-twice-lite |
|---|---|---|---|---|
| Accuracy (strict, errors and unparsed count as wrong) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Accuracy among parsed answers | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Format rate (final answer parsed) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Mean anchor hits | 0.948 ± 0.000 | 0.969 ± 0.000 | 0.969 ± 0.000 | 0.969 ± 0.000 |
| Mean invented identifiers per response | 2.062 ± 0.000 | 0.562 ± 0.000 | 3.188 ± 0.000 | 0.750 ± 0.000 |
| Verification rate | 0.062 ± 0.000 | 0.062 ± 0.000 | 0.750 ± 0.000 | 1.000 ± 0.000 |
| Mean prompt tokens | n/a | n/a | n/a | n/a |
| Mean completion tokens | n/a | n/a | n/a | n/a |
| Mean wall seconds per response | 10.30 ± 0.00 | 11.21 ± 0.00 | 13.14 ± 0.00 | 12.44 ± 0.00 |

## Per-run values

### baseline

| Metric | run 0 |
|---|---|
| Accuracy (strict, errors and unparsed count as wrong) | 1.000 |
| Accuracy among parsed answers | 1.000 |
| Format rate (final answer parsed) | 1.000 |
| Mean anchor hits | 0.948 |
| Mean invented identifiers per response | 2.062 |
| Verification rate | 0.062 |
| Mean prompt tokens | n/a |
| Mean completion tokens | n/a |
| Mean wall seconds per response | 10.30 |

### cot

| Metric | run 0 |
|---|---|
| Accuracy (strict, errors and unparsed count as wrong) | 1.000 |
| Accuracy among parsed answers | 1.000 |
| Format rate (final answer parsed) | 1.000 |
| Mean anchor hits | 0.969 |
| Mean invented identifiers per response | 0.562 |
| Verification rate | 0.062 |
| Mean prompt tokens | n/a |
| Mean completion tokens | n/a |
| Mean wall seconds per response | 11.21 |

### think-twice

| Metric | run 0 |
|---|---|
| Accuracy (strict, errors and unparsed count as wrong) | 1.000 |
| Accuracy among parsed answers | 1.000 |
| Format rate (final answer parsed) | 1.000 |
| Mean anchor hits | 0.969 |
| Mean invented identifiers per response | 3.188 |
| Verification rate | 0.750 |
| Mean prompt tokens | n/a |
| Mean completion tokens | n/a |
| Mean wall seconds per response | 13.14 |

### think-twice-lite

| Metric | run 0 |
|---|---|
| Accuracy (strict, errors and unparsed count as wrong) | 1.000 |
| Accuracy among parsed answers | 1.000 |
| Format rate (final answer parsed) | 1.000 |
| Mean anchor hits | 0.969 |
| Mean invented identifiers per response | 0.750 |
| Verification rate | 1.000 |
| Mean prompt tokens | n/a |
| Mean completion tokens | n/a |
| Mean wall seconds per response | 12.44 |

## Strict accuracy by category (mean across runs)

| Category | baseline | cot | think-twice | think-twice-lite |
|---|---|---|---|---|
| debugging | 1.000 | 1.000 | 1.000 | 1.000 |
| ambiguous spec | 1.000 | 1.000 | 1.000 | 1.000 |
| estimation | 1.000 | 1.000 | 1.000 | 1.000 |
| code review | 1.000 | 1.000 | 1.000 | 1.000 |

## think-twice: first impulse vs final answer

First impulse parsed: 10/16 (0.625). Rows with both parsed: 7.

| Outcome | Count | Rate of paired rows |
|---|---|---|
| changed (impulse grade != final grade) | 4 | 0.571 |
| helped (impulse wrong, final right) | 4 | 0.571 |
| hurt (impulse right, final wrong) | 0 | 0.000 |
| both right | 3 | 0.429 |
| both wrong | 0 | 0.000 |

## think-twice-lite: first impulse vs final answer

First impulse parsed: 16/16 (1.000). Rows with both parsed: 14.

| Outcome | Count | Rate of paired rows |
|---|---|---|
| changed (impulse grade != final grade) | 3 | 0.214 |
| helped (impulse wrong, final right) | 3 | 0.214 |
| hurt (impulse right, final wrong) | 0 | 0.000 |
| both right | 11 | 0.786 |
| both wrong | 0 | 0.000 |

## Paired per-task correct counts (correct / runs)

| Task | Category | baseline | cot | think-twice | think-twice-lite |
|---|---|---|---|---|---|
| debug-1 | debugging | 1/1 | 1/1 | 1/1 | 1/1 |
| debug-2 | debugging | 1/1 | 1/1 | 1/1 | 1/1 |
| debug-3 | debugging | 1/1 | 1/1 | 1/1 | 1/1 |
| debug-4 | debugging | 1/1 | 1/1 | 1/1 | 1/1 |
| spec-1 | ambiguous spec | 1/1 | 1/1 | 1/1 | 1/1 |
| spec-2 | ambiguous spec | 1/1 | 1/1 | 1/1 | 1/1 |
| spec-3 | ambiguous spec | 1/1 | 1/1 | 1/1 | 1/1 |
| spec-4 | ambiguous spec | 1/1 | 1/1 | 1/1 | 1/1 |
| est-1 | estimation | 1/1 | 1/1 | 1/1 | 1/1 |
| est-2 | estimation | 1/1 | 1/1 | 1/1 | 1/1 |
| est-3 | estimation | 1/1 | 1/1 | 1/1 | 1/1 |
| est-4 | estimation | 1/1 | 1/1 | 1/1 | 1/1 |
| review-1 | code review | 1/1 | 1/1 | 1/1 | 1/1 |
| review-2 | code review | 1/1 | 1/1 | 1/1 | 1/1 |
| review-3 | code review | 1/1 | 1/1 | 1/1 | 1/1 |
| review-4 | code review | 1/1 | 1/1 | 1/1 | 1/1 |
