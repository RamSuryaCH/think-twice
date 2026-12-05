# Eval summary

- Model: claude-haiku-5.5 (Ollama None)
- Temperature 0.7, num_ctx 6144, num_predict 1200
- Runs 1, seeds [1]
- Skill sha256 028af3f0e592, lite skill sha256 6e2de3f91a30, tasks sha256 16ea48430c1b
- Date 2026-12-04T21:33:07+05:30

Error rows: baseline 0, cot 0, think-twice 0, think-twice-lite 0

## Metrics across runs (mean ± stdev)

| Metric | baseline | cot | think-twice | think-twice-lite |
|---|---|---|---|---|
| Accuracy (strict, errors and unparsed count as wrong) | 0.763 ± 0.000 | 0.816 ± 0.000 | 0.842 ± 0.000 | 0.737 ± 0.000 |
| Accuracy among parsed answers | 0.763 ± 0.000 | 0.816 ± 0.000 | 0.842 ± 0.000 | 0.737 ± 0.000 |
| Format rate (final answer parsed) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Mean anchor hits | 0.579 ± 0.000 | 0.570 ± 0.000 | 0.636 ± 0.000 | 0.605 ± 0.000 |
| Mean invented identifiers per response | 0.105 ± 0.000 | 0.316 ± 0.000 | 0.737 ± 0.000 | 0.000 ± 0.000 |
| Verification rate | 0.184 ± 0.000 | 0.211 ± 0.000 | 0.632 ± 0.000 | 1.000 ± 0.000 |
| Mean prompt tokens | n/a | n/a | n/a | n/a |
| Mean completion tokens | n/a | n/a | n/a | n/a |
| Mean wall seconds per response | 36.68 ± 0.00 | 49.68 ± 0.00 | 41.96 ± 0.00 | 27.13 ± 0.00 |

## Per-run values

### baseline

| Metric | run 0 |
|---|---|
| Accuracy (strict, errors and unparsed count as wrong) | 0.763 |
| Accuracy among parsed answers | 0.763 |
| Format rate (final answer parsed) | 1.000 |
| Mean anchor hits | 0.579 |
| Mean invented identifiers per response | 0.105 |
| Verification rate | 0.184 |
| Mean prompt tokens | n/a |
| Mean completion tokens | n/a |
| Mean wall seconds per response | 36.68 |

### cot

| Metric | run 0 |
|---|---|
| Accuracy (strict, errors and unparsed count as wrong) | 0.816 |
| Accuracy among parsed answers | 0.816 |
| Format rate (final answer parsed) | 1.000 |
| Mean anchor hits | 0.570 |
| Mean invented identifiers per response | 0.316 |
| Verification rate | 0.211 |
| Mean prompt tokens | n/a |
| Mean completion tokens | n/a |
| Mean wall seconds per response | 49.68 |

### think-twice

| Metric | run 0 |
|---|---|
| Accuracy (strict, errors and unparsed count as wrong) | 0.842 |
| Accuracy among parsed answers | 0.842 |
| Format rate (final answer parsed) | 1.000 |
| Mean anchor hits | 0.636 |
| Mean invented identifiers per response | 0.737 |
| Verification rate | 0.632 |
| Mean prompt tokens | n/a |
| Mean completion tokens | n/a |
| Mean wall seconds per response | 41.96 |

### think-twice-lite

| Metric | run 0 |
|---|---|
| Accuracy (strict, errors and unparsed count as wrong) | 0.737 |
| Accuracy among parsed answers | 0.737 |
| Format rate (final answer parsed) | 1.000 |
| Mean anchor hits | 0.605 |
| Mean invented identifiers per response | 0.000 |
| Verification rate | 1.000 |
| Mean prompt tokens | n/a |
| Mean completion tokens | n/a |
| Mean wall seconds per response | 27.13 |

## Strict accuracy by category (mean across runs)

| Category | baseline | cot | think-twice | think-twice-lite |
|---|---|---|---|---|
| combinatorics | 0.875 | 1.000 | 1.000 | 0.875 |
| simulation | 0.667 | 0.667 | 0.667 | 0.500 |
| code tracing | 0.750 | 0.500 | 0.875 | 0.625 |
| text | 0.400 | 0.800 | 0.400 | 0.400 |
| modular | 1.000 | 1.000 | 1.000 | 1.000 |
| calendar | 1.000 | 1.000 | 1.000 | 1.000 |
| graph | 1.000 | 1.000 | 1.000 | 1.000 |
| logic | 0.800 | 1.000 | 1.000 | 1.000 |
| reading | 1.000 | 1.000 | 1.000 | 1.000 |

## think-twice: first impulse vs final answer

First impulse parsed: 11/38 (0.289). Rows with both parsed: 11.

| Outcome | Count | Rate of paired rows |
|---|---|---|
| changed (impulse grade != final grade) | 8 | 0.727 |
| helped (impulse wrong, final right) | 8 | 0.727 |
| hurt (impulse right, final wrong) | 0 | 0.000 |
| both right | 2 | 0.182 |
| both wrong | 1 | 0.091 |

## think-twice-lite: first impulse vs final answer

First impulse parsed: 38/38 (1.000). Rows with both parsed: 38.

| Outcome | Count | Rate of paired rows |
|---|---|---|
| changed (impulse grade != final grade) | 8 | 0.211 |
| helped (impulse wrong, final right) | 8 | 0.211 |
| hurt (impulse right, final wrong) | 0 | 0.000 |
| both right | 20 | 0.526 |
| both wrong | 10 | 0.263 |

## Paired per-task correct counts (correct / runs)

| Task | Category | baseline | cot | think-twice | think-twice-lite |
|---|---|---|---|---|---|
| sim-1 | combinatorics | 1/1 | 1/1 | 1/1 | 1/1 |
| sim-2 | combinatorics | 1/1 | 1/1 | 1/1 | 1/1 |
| sim-3 | simulation | 0/1 | 0/1 | 0/1 | 0/1 |
| sim-4 | simulation | 1/1 | 1/1 | 1/1 | 1/1 |
| sim-5 | simulation | 1/1 | 1/1 | 1/1 | 1/1 |
| sim-6 | simulation | 1/1 | 1/1 | 1/1 | 1/1 |
| sim-7 | simulation | 0/1 | 0/1 | 0/1 | 0/1 |
| code-1 | code tracing | 1/1 | 1/1 | 1/1 | 1/1 |
| code-2 | code tracing | 1/1 | 0/1 | 1/1 | 0/1 |
| code-3 | text | 1/1 | 1/1 | 1/1 | 1/1 |
| code-4 | code tracing | 1/1 | 0/1 | 1/1 | 1/1 |
| code-5 | code tracing | 1/1 | 0/1 | 1/1 | 1/1 |
| count-1 | code tracing | 1/1 | 1/1 | 1/1 | 1/1 |
| count-2 | combinatorics | 1/1 | 1/1 | 1/1 | 1/1 |
| count-3 | text | 0/1 | 1/1 | 0/1 | 0/1 |
| count-4 | combinatorics | 0/1 | 1/1 | 1/1 | 0/1 |
| count-5 | combinatorics | 1/1 | 1/1 | 1/1 | 1/1 |
| count-6 | combinatorics | 1/1 | 1/1 | 1/1 | 1/1 |
| count-7 | code tracing | 1/1 | 1/1 | 1/1 | 0/1 |
| count-8 | code tracing | 0/1 | 1/1 | 1/1 | 1/1 |
| count-9 | combinatorics | 1/1 | 1/1 | 1/1 | 1/1 |
| mod-1 | modular | 1/1 | 1/1 | 1/1 | 1/1 |
| mod-2 | calendar | 1/1 | 1/1 | 1/1 | 1/1 |
| text-1 | text | 0/1 | 1/1 | 0/1 | 0/1 |
| text-2 | text | 0/1 | 0/1 | 0/1 | 0/1 |
| text-3 | text | 1/1 | 1/1 | 1/1 | 1/1 |
| text-4 | simulation | 1/1 | 1/1 | 1/1 | 0/1 |
| graph-1 | modular | 1/1 | 1/1 | 1/1 | 1/1 |
| graph-2 | graph | 1/1 | 1/1 | 1/1 | 1/1 |
| logic-1 | logic | 1/1 | 1/1 | 1/1 | 1/1 |
| logic-2 | logic | 1/1 | 1/1 | 1/1 | 1/1 |
| logic-3 | logic | 1/1 | 1/1 | 1/1 | 1/1 |
| logic-4 | logic | 1/1 | 1/1 | 1/1 | 1/1 |
| logic-5 | combinatorics | 1/1 | 1/1 | 1/1 | 1/1 |
| logic-6 | logic | 0/1 | 1/1 | 1/1 | 1/1 |
| policy-1 | reading | 1/1 | 1/1 | 1/1 | 1/1 |
| policy-2 | reading | 1/1 | 1/1 | 1/1 | 1/1 |
| code-6 | code tracing | 0/1 | 0/1 | 0/1 | 0/1 |
