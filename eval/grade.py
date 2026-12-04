"""Pure grading functions for the think-twice eval. No I/O.

Each function takes a task dict (from tasks.jsonl) and model text, and returns a
score. Grading never calls the model.
"""
import re

LABEL_LINE = r'^\s*[*_`>#\- ]*{label}\s*[:\-]\s*(.+)$'
NUMBER_RE = re.compile(r'-?\d+(?:,\d{3})*(?:\.\d+)?')
VERIFY_RE = re.compile(r'verif|re-?check|sanity|test it|trace|re-?comput|double-check|plug', re.I)
TOKEN_RE = re.compile(r'`([^`\n]{1,60})`')
FORMAT_WORDS_RE = re.compile(r'^\s*(final answer|first impulse|delta|mode)\b', re.I)


def _labeled(text, label, last):
    """Return the rest of a `label: value` line, markdown stripped. Last or first match."""
    if text is None:
        return None
    found = re.findall(LABEL_LINE.format(label=label), text, re.I | re.M)
    if not found:
        return None
    value = found[-1] if last else found[0]
    return re.sub(r'[*`_]', '', value).strip()


def extract_final(text):
    """Value after the last `Final answer:` line, or None."""
    return _labeled(text, 'final answer', last=True)


def extract_first_impulse(text):
    """Value after the first `First impulse:` line, or None."""
    return _labeled(text, 'first impulse', last=False)


def _letter(text, pattern):
    m = re.search(pattern, text)
    return m.group(1).upper() if m else None


def _first_number(text):
    m = NUMBER_RE.search(text)
    return float(m.group().replace(',', '')) if m else None


def _grade_line(key, text):
    if key == 'NONE':
        return bool(re.search(r'\bnone\b|\bno bugs?\b', text, re.I)) and not re.search(r'\d', text)
    m = re.search(r'\d+', text)
    return m is not None and int(m.group()) == int(key)


def _grade_plain(task, text):
    """Grading shared by answers and impulses for number, line and text types."""
    kind, key = task['answer_type'], str(task['key'])
    if kind == 'number':
        x = _first_number(text)
        return x is not None and abs(x - float(key)) <= float(task.get('tol', 0))
    if kind == 'line':
        return _grade_line(key, text)
    if kind == 'text':
        return key in text
    raise ValueError(f'unknown answer_type: {kind}')


def grade_answer(task, answer_text):
    """True/False for the final answer line, None if there is no final answer."""
    if answer_text is None:
        return None
    if task['answer_type'] == 'choice':
        return _letter(answer_text, r'\b([A-Da-d])\b') == str(task['key']).upper()
    return _grade_plain(task, answer_text)


def grade_first_impulse(task, impulse_text):
    """Like grade_answer, but the impulse is a sentence, so choices come from 'option X' or a standalone capital letter."""
    if impulse_text is None:
        return None
    if task['answer_type'] == 'choice':
        got = _letter(impulse_text, r'\boption\s+([A-Da-d])\b') or _letter(impulse_text, r'\b([A-D])\b')
        if got is None:
            return None
        return got == str(task['key']).upper()
    return _grade_plain(task, impulse_text)


def anchor_hits(task, response):
    """Fraction of task anchors found (case-insensitive) in the response. 1.0 if none."""
    anchors = task.get('anchors') or []
    if not anchors:
        return 1.0
    text = response.lower()
    return sum(a.lower() in text for a in anchors) / len(anchors)


def invented_identifiers(task, response):
    """Count backtick-quoted names in the response that are not in the prompt."""
    prompt = task['prompt'].lower()
    count = 0
    for tok in TOKEN_RE.findall(response):
        tok = tok.strip()
        if not tok or FORMAT_WORDS_RE.match(tok) or re.fullmatch(r'[\d.,\s-]+', tok):
            continue
        if tok.lower() not in prompt:
            count += 1
    return count


def has_verification(response):
    """True if the response mentions checking or verifying its answer."""
    return VERIFY_RE.search(response or '') is not None
