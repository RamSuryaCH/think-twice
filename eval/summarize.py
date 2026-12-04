"""Summarize raw eval results into Markdown tables, printed and written to a file.

Metrics are computed per (condition, run) first, then reported as mean ± sample stdev
across runs (population stdev when there is only one run).
"""
import argparse
import json
import os
import statistics
import sys

from run import meta_path_for

HERE = os.path.dirname(os.path.abspath(__file__))
METRICS = [
    ('accuracy_strict', 'Accuracy (strict, errors and unparsed count as wrong)', 3),
    ('accuracy_when_parsed', 'Accuracy among parsed answers', 3),
    ('format_rate', 'Format rate (final answer parsed)', 3),
    ('anchor_hits', 'Mean anchor hits', 3),
    ('invented_ids', 'Mean invented identifiers per response', 3),
    ('verification_rate', 'Verification rate', 3),
    ('prompt_tokens', 'Mean prompt tokens', 1),
    ('completion_tokens', 'Mean completion tokens', 1),
    ('wall_s', 'Mean wall seconds per response', 2),
]


def load_rows(path):
    """Read JSONL rows. When a triple appears more than once (a retry after an error), keep the last."""
    latest = {}
    with open(path, encoding='utf-8') as f:
        for line in f:
            if line.strip():
                row = json.loads(line)
                latest[(row['condition'], row['task_id'], row['run'])] = row
    return list(latest.values())


def is_ok(row):
    return 'error' not in row


def mean_of(rows, key):
    vals = [float(r[key]) for r in rows if r.get(key) is not None]
    return statistics.fmean(vals) if vals else None


def run_metrics(rows):
    """Metrics for one condition and one run. Error rows count as wrong and unparsed."""
    good = [r for r in rows if is_ok(r)]
    parsed = [r for r in good if r.get('format_ok')]
    n = len(rows)
    correct = sum(r.get('correct') is True for r in rows)
    return {
        'accuracy_strict': correct / n if n else None,
        'accuracy_when_parsed': (sum(r.get('correct') is True for r in parsed) / len(parsed)
                                 if parsed else None),
        'format_rate': sum(bool(r.get('format_ok')) for r in rows) / n if n else None,
        'anchor_hits': mean_of(good, 'anchor_hits'),
        'invented_ids': mean_of(good, 'invented_ids'),
        'verification_rate': mean_of(good, 'verification'),
        'prompt_tokens': mean_of(good, 'prompt_tokens'),
        'completion_tokens': mean_of(good, 'completion_tokens'),
        'wall_s': mean_of(good, 'wall_s'),
    }


def spread(vals):
    """(mean, stdev) over non-None values. Sample stdev if n > 1, else population stdev."""
    vals = [v for v in vals if v is not None]
    if not vals:
        return None, None
    sd = statistics.stdev(vals) if len(vals) > 1 else statistics.pstdev(vals)
    return statistics.fmean(vals), sd


def fmt(value, digits):
    return 'n/a' if value is None else f'{value:.{digits}f}'


def fmt_spread(mean, sd, digits):
    if mean is None:
        return 'n/a'
    return f'{mean:.{digits}f} ± {sd:.{digits}f}'


def md_table(headers, rows):
    lines = ['| ' + ' | '.join(headers) + ' |', '|' + '|'.join('---' for _ in headers) + '|']
    lines += ['| ' + ' | '.join(str(c) for c in r) + ' |' for r in rows]
    return '\n'.join(lines)


def ordered_unique(items):
    return list(dict.fromkeys(items))


PREFERRED_ORDER = ('baseline', 'cot', 'think-twice', 'think-twice-lite')
THINK_TWICE_CONDITIONS = ('think-twice', 'think-twice-lite')


def condition_order(rows):
    """Conditions present in rows, as columns: baseline, cot, think-twice, think-twice-lite, then any others in file order."""
    rank = {c: i for i, c in enumerate(PREFERRED_ORDER)}
    present = ordered_unique(r['condition'] for r in rows)
    return sorted(present, key=lambda c: rank.get(c, len(rank)))


def runs_of(rows, condition):
    return sorted({r['run'] for r in rows if r['condition'] == condition})


def category_accuracy(rows, condition, category):
    """Strict accuracy per run for one category, averaged across runs."""
    per_run = []
    for run in runs_of(rows, condition):
        rs = [r for r in rows if r['condition'] == condition and r['run'] == run
              and r.get('category') == category]
        if rs:
            per_run.append(sum(r.get('correct') is True for r in rs) / len(rs))
    return statistics.fmean(per_run) if per_run else None


def think_twice_section(rows, condition='think-twice'):
    """First impulse versus final answer, for rows of one think-twice condition where both parsed."""
    tt = [r for r in rows if r['condition'] == condition and is_ok(r)]
    if not tt:
        return None
    paired = [r for r in tt if r.get('first_impulse') is not None and r.get('final_answer') is not None
              and r.get('correct') is not None and r.get('impulse_correct') is not None]
    imp_parsed = sum(r.get('first_impulse') is not None for r in tt)
    n = len(paired)

    def count(pred):
        c = sum(1 for r in paired if pred(r))
        return [c, f'{c / n:.3f}' if n else 'n/a']

    counts = {
        'changed (impulse grade != final grade)': count(lambda r: r['impulse_correct'] != r['correct']),
        'helped (impulse wrong, final right)': count(lambda r: r['impulse_correct'] is False and r['correct'] is True),
        'hurt (impulse right, final wrong)': count(lambda r: r['impulse_correct'] is True and r['correct'] is False),
        'both right': count(lambda r: r['impulse_correct'] is True and r['correct'] is True),
        'both wrong': count(lambda r: r['impulse_correct'] is False and r['correct'] is False),
    }
    lines = [f'First impulse parsed: {imp_parsed}/{len(tt)} '
             f'({imp_parsed / len(tt):.3f}). Rows with both parsed: {n}.', '',
             md_table(['Outcome', 'Count', 'Rate of paired rows'],
                      [[k, v[0], v[1]] for k, v in counts.items()])]
    return '\n'.join(lines)


def paired_section(rows, conditions):
    """Per task: correct count out of runs, for each condition."""
    tasks = ordered_unique(r['task_id'] for r in rows)
    body = []
    for task_id in tasks:
        cat = next(r.get('category') for r in rows if r['task_id'] == task_id)
        cells = []
        for cond in conditions:
            rs = [r for r in rows if r['task_id'] == task_id and r['condition'] == cond]
            if rs:
                cells.append(f"{sum(r.get('correct') is True for r in rs)}/{len(rs)}")
            else:
                cells.append('n/a')
        body.append([task_id, cat] + cells)
    return md_table(['Task', 'Category'] + conditions, body)


def build_report(rows, meta=None):
    conditions = condition_order(rows)
    out = ['# Eval summary', '']

    if meta:
        skill_line = f"- Skill sha256 {str(meta.get('skill_sha256'))[:12]}"
        if meta.get('skill_lite_sha256'):
            skill_line += f", lite skill sha256 {str(meta.get('skill_lite_sha256'))[:12]}"
        out += [f"- Model: {meta.get('model')} (Ollama {meta.get('ollama_version')})",
                f"- Temperature {meta.get('temperature')}, num_ctx {meta.get('num_ctx')}, "
                f"num_predict {meta.get('num_predict')}",
                f"- Runs {meta.get('runs')}, seeds {meta.get('seeds')}",
                skill_line + f", tasks sha256 {str(meta.get('tasks_sha256'))[:12]}",
                f"- Date {meta.get('date')}", '']
    else:
        out += ['(no meta file found)', '']
    errors = {c: sum(1 for r in rows if r['condition'] == c and not is_ok(r)) for c in conditions}
    out += ['Error rows: ' + ', '.join(f'{c} {errors[c]}' for c in conditions), '']

    # Metrics across runs.
    per_cond = {}
    for cond in conditions:
        runs = runs_of(rows, cond)
        per_run = [run_metrics([r for r in rows if r['condition'] == cond and r['run'] == run])
                   for run in runs]
        per_cond[cond] = (runs, per_run)

    out += ['## Metrics across runs (mean ± stdev)', '']
    body = []
    for key, label, digits in METRICS:
        cells = []
        for cond in conditions:
            vals = [m[key] for m in per_cond[cond][1]]
            cells.append(fmt_spread(*spread(vals), digits))
        body.append([label] + cells)
    out += [md_table(['Metric'] + conditions, body), '']

    out += ['## Per-run values', '']
    for cond in conditions:
        runs, per_run = per_cond[cond]
        body = [[label] + [fmt(m[key], digits) for m in per_run] for key, label, digits in METRICS]
        out += [f'### {cond}', '', md_table(['Metric'] + [f'run {r}' for r in runs], body), '']

    categories = ordered_unique(r.get('category') for r in rows)
    out += ['## Strict accuracy by category (mean across runs)', '']
    body = [[cat] + [fmt(category_accuracy(rows, c, cat), 3) for c in conditions] for cat in categories]
    out += [md_table(['Category'] + conditions, body), '']

    for cond in THINK_TWICE_CONDITIONS:
        if cond in conditions:
            section = think_twice_section(rows, cond)
            if section:
                out += [f'## {cond}: first impulse vs final answer', '', section, '']

    out += ['## Paired per-task correct counts (correct / runs)', '',
            paired_section(rows, conditions), '']
    return '\n'.join(out)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument('--raw', default=os.path.join(HERE, 'results', 'raw.jsonl'))
    p.add_argument('--out', default=os.path.join(HERE, 'results', 'summary.md'))
    args = p.parse_args(argv)
    if not os.path.exists(args.raw):
        p.error(f'raw file not found: {args.raw}')
    rows = load_rows(args.raw)
    meta_file = meta_path_for(args.raw)
    meta = None
    if os.path.exists(meta_file):
        with open(meta_file, encoding='utf-8') as f:
            meta = json.load(f)
    report = build_report(rows, meta)
    print(report)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, 'w', encoding='utf-8') as f:
        f.write(report)
    print(f'wrote {args.out}', file=sys.stderr)


if __name__ == '__main__':
    main()
