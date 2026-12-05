# Eval summary

- Model: claude-sonnet-5.5 (Ollama None)
- Temperature 0.7, num_ctx 6144, num_predict 1200
- Runs 1, seeds [1]
- Skill sha256 028af3f0e592, lite skill sha256 6e2de3f91a30, tasks sha256 16ea48430c1b
- Date 2026-12-04T21:33:07+05:30

Error rows: baseline 0, cot 0, think-twice 0, think-twice-lite 0

## Metrics across runs (mean ± stdev)

| Metric | baseline | cot | think-twice | think-twice-lite |
|---|---|---|---|---|
| Accuracy (strict, errors and unparsed count as wrong) | 0.947 ± 0.000 | 0.895 ± 0.000 | 0.974 ± 0.000 | 1.000 ± 0.000 |
| Accuracy among parsed answers | 0.947 ± 0.000 | 0.895 ± 0.000 | 0.974 ± 0.000 | 1.000 ± 0.000 |
| Format rate (final answer parsed) | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 | 1.000 ± 0.000 |
| Mean anchor hits | 0.662 ± 0.000 | 0.715 ± 0.000 | 0.632 ± 0.000 | 0.658 ± 0.000 |
| Mean invented identifiers per response | 0.053 ± 0.000 | 0.237 ± 0.000 | 0.132 ± 0.000 | 0.132 ± 0.000 |
| Verification rate | 0.184 ± 0.000 | 0.132 ± 0.000 | 0.868 ± 0.000 | 1.000 ± 0.000 |
| Mean prompt tokens | n/a | n/a | n/a | n/a |
| Mean completion tokens | n/a | n/a | n/a | n/a |
| Mean wall seconds per response | 44.32 ± 0.00 | 37.40 ± 0.00 | 38.59 ± 0.00 | 32.66 ± 0.00 |

## Per-run values

### baseline

| Metric | run 0 |
|---|---|
| Accuracy (strict, errors and unparsed count as wrong) | 0.947 |
| Accuracy among parsed answers | 0.947 |
| Format rate (final answer parsed) | 1.000 |
| Mean anchor hits | 0.662 |
| Mean invented identifiers per response | 0.053 |
| Verification rate | 0.184 |
| Mean prompt tokens | n/a |
| Mean completion tokens | n/a |
| Mean wall seconds per response | 44.32 |

### cot

| Metric | run 0 |
|---|---|
| Accuracy (strict, errors and unparsed count as wrong) | 0.895 |
| Accuracy among parsed answers | 0.895 |
| Format rate (final answer parsed) | 1.000 |
| Mean anchor hits | 0.715 |
| Mean invented identifiers per response | 0.237 |
| Verification rate | 0.132 |
| Mean prompt tokens | n/a |
| Mean completion tokens | n/a |
| Mean wall seconds per response | 37.40 |

### think-twice

| Metric | run 0 |
|---|---|
| Accuracy (strict, errors and unparsed count as wrong) | 0.974 |
| Accuracy among parsed answers | 0.974 |
| Format rate (final answer parsed) | 1.000 |
| Mean anchor hits | 0.632 |
| Mean invented identifiers per response | 0.132 |
| Verification rate | 0.868 |
| Mean prompt tokens | n/a |
| Mean completion tokens | n/a |
| Mean wall seconds per response | 38.59 |

### think-twice-lite

| Metric | run 0 |
|---|---|
| Accuracy (strict, errors and unparsed count as wrong) | 1.000 |
| Accuracy among parsed answers | 1.000 |
| Format rate (final answer parsed) | 1.000 |
| Mean anchor hits | 0.658 |
| Mean invented identifiers per response | 0.132 |
| Verification rate | 1.000 |
| Mean prompt tokens | n/a |
| Mean completion tokens | n/a |
| Mean wall seconds per response | 32.66 |

## Strict accuracy by category (mean across runs)

| Category | baseline | cot | think-twice | think-twice-lite |
|---|---|---|---|---|
| combinatorics | 1.000 | 1.000 | 1.000 | 1.000 |
| simulation | 1.000 | 0.667 | 1.000 | 1.000 |
| code tracing | 0.875 | 0.875 | 1.000 | 1.000 |
| text | 1.000 | 1.000 | 1.000 | 1.000 |
| modular | 0.500 | 0.500 | 0.500 | 1.000 |
| calendar | 1.000 | 1.000 | 1.000 | 1.000 |
| graph | 1.000 | 1.000 | 1.000 | 1.000 |
| logic | 1.000 | 1.000 | 1.000 | 1.000 |
| reading | 1.000 | 1.000 | 1.000 | 1.000 |

## think-twice: first impulse vs final answer

First impulse parsed: 20/38 (0.526). Rows with both parsed: 20.

| Outcome | Count | Rate of paired rows |
|---|---|---|
| changed (impulse grade != final grade) | 13 | 0.650 |
| helped (impulse wrong, final right) | 13 | 0.650 |
| hurt (impulse right, final wrong) | 0 | 0.000 |
| both right | 7 | 0.350 |
| both wrong | 0 | 0.000 |

## think-twice-lite: first impulse vs final answer

First impulse parsed: 38/38 (1.000). Rows with both parsed: 38.

| Outcome | Count | Rate of paired rows |
|---|---|---|
| changed (impulse grade != final grade) | 31 | 0.816 |
| helped (impulse wrong, final right) | 31 | 0.816 |
| hurt (impulse right, final wrong) | 0 | 0.000 |
| both right | 7 | 0.184 |
| both wrong | 0 | 0.000 |

## Paired per-task correct counts (correct / runs)

| Task | Category | baseline | cot | think-twice | think-twice-lite |
|---|---|---|---|---|---|
| sim-1 | combinatorics | 1/1 | 1/1 | 1/1 | 1/1 |
| sim-2 | combinatorics | 1/1 | 1/1 | 1/1 | 1/1 |
| sim-3 | simulation | 1/1 | 1/1 | 1/1 | 1/1 |
| sim-4 | simulation | 1/1 | 0/1 | 1/1 | 1/1 |
| sim-5 | simulation | 1/1 | 1/1 | 1/1 | 1/1 |
| sim-6 | simulation | 1/1 | 1/1 | 1/1 | 1/1 |
| sim-7 | simulation | 1/1 | 1/1 | 1/1 | 1/1 |
| code-1 | code tracing | 1/1 | 1/1 | 1/1 | 1/1 |
| code-2 | code tracing | 1/1 | 1/1 | 1/1 | 1/1 |
| code-3 | text | 1/1 | 1/1 | 1/1 | 1/1 |
| code-4 | code tracing | 1/1 | 1/1 | 1/1 | 1/1 |
| code-5 | code tracing | 1/1 | 1/1 | 1/1 | 1/1 |
| count-1 | code tracing | 1/1 | 1/1 | 1/1 | 1/1 |
| count-2 | combinatorics | 1/1 | 1/1 | 1/1 | 1/1 |
| count-3 | text | 1/1 | 1/1 | 1/1 | 1/1 |
| count-4 | combinatorics | 1/1 | 1/1 | 1/1 | 1/1 |
| count-5 | combinatorics | 1/1 | 1/1 | 1/1 | 1/1 |
| count-6 | combinatorics | 1/1 | 1/1 | 1/1 | 1/1 |
| count-7 | code tracing | 1/1 | 1/1 | 1/1 | 1/1 |
| count-8 | code tracing | 0/1 | 0/1 | 1/1 | 1/1 |
| count-9 | combinatorics | 1/1 | 1/1 | 1/1 | 1/1 |
| mod-1 | modular | 1/1 | 1/1 | 1/1 | 1/1 |
| mod-2 | calendar | 1/1 | 1/1 | 1/1 | 1/1 |
| text-1 | text | 1/1 | 1/1 | 1/1 | 1/1 |
| text-2 | text | 1/1 | 1/1 | 1/1 | 1/1 |
| text-3 | text | 1/1 | 1/1 | 1/1 | 1/1 |
| text-4 | simulation | 1/1 | 0/1 | 1/1 | 1/1 |
| graph-1 | modular | 0/1 | 0/1 | 0/1 | 1/1 |
| graph-2 | graph | 1/1 | 1/1 | 1/1 | 1/1 |
| logic-1 | logic | 1/1 | 1/1 | 1/1 | 1/1 |
| logic-2 | logic | 1/1 | 1/1 | 1/1 | 1/1 |
| logic-3 | logic | 1/1 | 1/1 | 1/1 | 1/1 |
| logic-4 | logic | 1/1 | 1/1 | 1/1 | 1/1 |
| logic-5 | combinatorics | 1/1 | 1/1 | 1/1 | 1/1 |
| logic-6 | logic | 1/1 | 1/1 | 1/1 | 1/1 |
| policy-1 | reading | 1/1 | 1/1 | 1/1 | 1/1 |
| policy-2 | reading | 1/1 | 1/1 | 1/1 | 1/1 |
| code-6 | code tracing | 1/1 | 1/1 | 1/1 | 1/1 |
