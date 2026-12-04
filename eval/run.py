"""Run tasks through a local Ollama model under each condition and append raw results to JSONL.

Conditions: `baseline` (task prompt only), `cot` (task prompt plus a step-by-step instruction, no skill),
`think-twice` (SKILL.md as a system prompt) and `think-twice-lite` (the compact skill at
skills/think-twice-lite/SKILL.md as a system prompt).
Re-running with the same --out resumes: triples already graded without error are skipped. Existing rows
are never rewritten, and an existing meta.json is merged rather than replaced.
"""
import argparse
import datetime
import hashlib
import json
import os
import platform
import re
import sys
import time
import urllib.request

from grade import (anchor_hits, extract_final, extract_first_impulse, grade_answer,
                   grade_first_impulse, has_verification, invented_identifiers)

HERE = os.path.dirname(os.path.abspath(__file__))
CONDITIONS = ('baseline', 'cot', 'think-twice', 'think-twice-lite')
CONDITION_DEFINITIONS = {
    'baseline': 'Task prompt only, sent as a single user message.',
    'cot': 'Task prompt plus "Think step by step before answering." as a single user message. '
           'No skill: a control for the step-by-step instruction.',
    'think-twice': 'SKILL.md (frontmatter removed) as a system prompt, with the harness note, '
                   'followed by the task prompt as a user message.',
    'think-twice-lite': 'skills/think-twice-lite/SKILL.md (frontmatter removed) as a system prompt, '
                        'with the same harness note, followed by the task prompt as a user message.',
}
DEFAULT_CONDITIONS = 'baseline,cot,think-twice,think-twice-lite'
HARNESS_NOTE = ("You are in a chat with no tools and no file access. "
                "All context is in the user's message.")


def now_iso():
    return datetime.datetime.now().astimezone().isoformat(timespec='seconds')


def read_text(path):
    with open(path, encoding='utf-8') as f:
        return f.read()


def sha256_file(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def strip_frontmatter(text):
    """Remove a leading YAML frontmatter block delimited by --- lines."""
    return re.sub(r'\A---\r?\n.*?\r?\n---\r?\n', '', text, count=1, flags=re.S)


def meta_path_for(raw_path):
    """meta.json for the default output; `<stem>.meta.json` for other outputs,
    so a smoke run does not overwrite the metadata of a full run."""
    d, base = os.path.split(os.path.abspath(raw_path))
    if base == 'raw.jsonl':
        return os.path.join(d, 'meta.json')
    return os.path.join(d, os.path.splitext(base)[0] + '.meta.json')


def build_messages(condition, task, skill_text, skill_lite_text=None):
    if condition == 'baseline':
        return [{'role': 'user', 'content': task['prompt']}]
    if condition == 'cot':
        return [{'role': 'user', 'content': task['prompt'] + '\n\nThink step by step before answering.'}]
    if condition == 'think-twice':
        body = skill_text
    elif condition == 'think-twice-lite':
        if skill_lite_text is None:
            # Never fall back to the full skill: the lite condition must send only the lite text.
            raise ValueError('think-twice-lite needs the lite skill text')
        body = skill_lite_text
    else:
        raise ValueError(f'unknown condition: {condition}')
    system = HARNESS_NOTE + '\n\n' + body
    return [{'role': 'system', 'content': system}, {'role': 'user', 'content': task['prompt']}]


def chat(host, payload, timeout=600):
    req = urllib.request.Request(host + '/api/chat', data=json.dumps(payload).encode('utf-8'),
                                 headers={'Content-Type': 'application/json'}, method='POST')
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode('utf-8'))


def chat_with_retry(host, payload, retries=2):
    """One attempt plus `retries` more. Re-raises the last error."""
    for attempt in range(retries + 1):
        try:
            return chat(host, payload)
        except Exception:
            if attempt == retries:
                raise
            time.sleep(2)


def ollama_version(host):
    try:
        with urllib.request.urlopen(host + '/api/version', timeout=10) as resp:
            return json.loads(resp.read().decode('utf-8')).get('version')
    except Exception:
        return None


def load_done(path):
    """Triples (condition, task_id, run) already graded without error."""
    done = set()
    if not os.path.exists(path):
        return done
    with open(path, encoding='utf-8') as f:
        for line in f:
            try:
                row = json.loads(line)
            except ValueError:
                continue  # a partial line left by an interrupted run
            if 'error' not in row:
                done.add((row['condition'], row['task_id'], row['run']))
    return done


def generate(args, condition, task, run, seed, skill_text, skill_lite_text=None):
    """Query the model once and return one result row, or an error row."""
    base = {'condition': condition, 'task_id': task['id'], 'category': task.get('category'),
            'run': run, 'seed': seed, 'model': args.model, 'temperature': args.temperature}
    payload = {
        'model': args.model,
        'messages': build_messages(condition, task, skill_text, skill_lite_text),
        'stream': False,
        'options': {'temperature': args.temperature, 'seed': seed, 'num_ctx': args.num_ctx,
                    'num_predict': args.num_predict, 'top_p': 0.9},
    }
    t0 = time.perf_counter()
    try:
        data = chat_with_retry(args.host, payload)
    except Exception as e:
        return {**base, 'error': f'{type(e).__name__}: {e}', 'timestamp': now_iso()}
    wall = time.perf_counter() - t0

    text = (data.get('message') or {}).get('content') or ''
    final = extract_final(text)
    impulse = extract_first_impulse(text)
    return {
        **base,
        'response': text,
        'final_answer': final,
        'first_impulse': impulse,
        'correct': grade_answer(task, final),
        'impulse_correct': grade_first_impulse(task, impulse),
        'format_ok': final is not None,
        'anchor_hits': anchor_hits(task, text),
        'invented_ids': invented_identifiers(task, text),
        'verification': has_verification(text),
        'prompt_tokens': data.get('prompt_eval_count'),
        'completion_tokens': data.get('eval_count'),
        'wall_s': round(wall, 3),
        'done_reason': data.get('done_reason'),
        'timestamp': now_iso(),
    }


def parse_args(argv=None):
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument('--model', default='llama3.2:3b')
    p.add_argument('--runs', type=int, default=5)
    p.add_argument('--seeds', default='1,2,3,4,5', help='comma list, at least --runs entries')
    p.add_argument('--temperature', type=float, default=0.7)
    p.add_argument('--num-ctx', type=int, default=6144)
    p.add_argument('--num-predict', type=int, default=1200)
    p.add_argument('--tasks', default=os.path.join(HERE, 'tasks.jsonl'))
    p.add_argument('--skill', default=os.path.join(HERE, '..', 'skills', 'think-twice', 'SKILL.md'))
    p.add_argument('--skill-lite', default=os.path.join(HERE, '..', 'skills', 'think-twice-lite', 'SKILL.md'))
    p.add_argument('--out', default=os.path.join(HERE, 'results', 'raw.jsonl'))
    p.add_argument('--limit', type=int, default=None, help='use only the first N tasks')
    p.add_argument('--conditions', default=DEFAULT_CONDITIONS)
    p.add_argument('--host', default='http://localhost:11434')
    args = p.parse_args(argv)
    args.seeds = [int(s) for s in args.seeds.split(',') if s.strip()]
    if len(args.seeds) < args.runs:
        p.error(f'--seeds has {len(args.seeds)} entries, need at least --runs={args.runs}')
    args.conditions = [c.strip() for c in args.conditions.split(',') if c.strip()]
    bad = set(args.conditions) - set(CONDITIONS)
    if bad:
        p.error(f'unknown condition(s): {", ".join(sorted(bad))}')
    if 'think-twice-lite' in args.conditions and not os.path.exists(args.skill_lite):
        p.error(f'lite skill file not found: {args.skill_lite}')
    args.host = args.host.rstrip('/')
    return args


def ordered_conditions(conditions):
    """Known conditions in CONDITIONS order, then any others in first-seen order."""
    rank = {c: i for i, c in enumerate(CONDITIONS)}
    return sorted(dict.fromkeys(conditions), key=lambda c: rank.get(c, len(rank)))


# Settings that define the original run. A resume keeps these values, and a warning shows any mismatch.
DECODING_KEYS = ('model', 'temperature', 'num_ctx', 'num_predict')


def write_meta(args):
    """Create meta.json, or merge into an existing one so the original run record is not lost."""
    path = meta_path_for(args.out)
    has_lite = os.path.exists(args.skill_lite)
    now = now_iso()
    if not os.path.exists(path):
        meta = {
            'model': args.model, 'temperature': args.temperature, 'num_ctx': args.num_ctx,
            'num_predict': args.num_predict, 'seeds': args.seeds, 'runs': args.runs,
            'conditions': ordered_conditions(args.conditions),
            'condition_definitions': {c: CONDITION_DEFINITIONS[c] for c in ordered_conditions(args.conditions)},
            'limit': args.limit, 'host': args.host,
            'python': platform.python_version(), 'platform': platform.platform(),
            'ollama_version': ollama_version(args.host), 'date': now,
            'skill_sha256': sha256_file(args.skill), 'tasks_sha256': sha256_file(args.tasks),
        }
        if has_lite:
            meta['skill_lite_sha256'] = sha256_file(args.skill_lite)
    else:
        with open(path, encoding='utf-8') as f:
            meta = json.load(f)  # raises on a corrupt file: better than overwriting the record
        for key in DECODING_KEYS:
            if key in meta and meta[key] != getattr(args, key):
                print(f'warning: --{key.replace("_", "-")} {getattr(args, key)!r} differs from '
                      f'{path} ({meta[key]!r}); keeping the original', file=sys.stderr)
        meta['conditions'] = ordered_conditions(list(meta.get('conditions', [])) + list(args.conditions))
        defs = dict(meta.get('condition_definitions') or {})
        for c in args.conditions:
            defs.setdefault(c, CONDITION_DEFINITIONS[c])
        meta['condition_definitions'] = defs
        fresh = {
            'model': args.model, 'temperature': args.temperature, 'num_ctx': args.num_ctx,
            'num_predict': args.num_predict, 'seeds': args.seeds, 'runs': args.runs,
            'limit': args.limit, 'host': args.host, 'python': platform.python_version(),
            'platform': platform.platform(), 'ollama_version': ollama_version(args.host),
            'date': now, 'skill_sha256': sha256_file(args.skill),
            'tasks_sha256': sha256_file(args.tasks),
        }
        for key, value in fresh.items():
            if key not in meta:
                meta[key] = value
        meta['updated'] = now
        if has_lite:
            # Always record the lite skill hash, so a lite resume is traceable even if the file changed.
            meta['skill_lite_sha256'] = sha256_file(args.skill_lite)
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(meta, f, indent=2)



def main(argv=None):
    args = parse_args(argv)
    with open(args.tasks, encoding='utf-8') as f:
        tasks = [json.loads(line) for line in f if line.strip()]
    if args.limit is not None:
        tasks = tasks[:args.limit]
    skill_text = strip_frontmatter(read_text(args.skill))
    skill_lite_text = (strip_frontmatter(read_text(args.skill_lite))
                       if 'think-twice-lite' in args.conditions else None)

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    write_meta(args)
    done = load_done(args.out)
    total = args.runs * len(tasks) * len(args.conditions)
    n = 0
    with open(args.out, 'a', encoding='utf-8') as out:
        # Run index is outermost so that an interrupted run keeps runs balanced.
        for run in range(args.runs):
            seed = args.seeds[run]
            for task in tasks:
                for condition in args.conditions:
                    n += 1
                    if (condition, task['id'], run) in done:
                        continue
                    row = generate(args, condition, task, run, seed, skill_text, skill_lite_text)
                    out.write(json.dumps(row) + '\n')
                    out.flush()
                    if 'error' in row:
                        status = 'error ' + row['error']
                    else:
                        status = (f"correct={row['correct']} format_ok={row['format_ok']} "
                                  f"wall={row['wall_s']}s")
                    print(f"[{n}/{total}] {condition} {task['id']} run={run} seed={seed} {status}",
                          file=sys.stderr)


if __name__ == '__main__':
    main()
