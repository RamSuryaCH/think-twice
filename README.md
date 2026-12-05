# think-twice

A portable [Agent Skill](https://agentskills.io/specification) that makes an agent write down its first impulse, consider at least two different hypotheses, label confidence, and check the answer before acting. It then reports whether the final answer changed from that first impulse.

The main skill is one file, `skills/think-twice/SKILL.md`. It works in Claude Code, Cursor, Kiro, and Codex, and in any other agent that loads the Agent Skills `SKILL.md` format.

`skills/think-twice-lite/SKILL.md` is a compact sibling (about 150–300 tokens of body text) for smaller models or a tight context window. It keeps the same core moves and a strict final-answer block, and drops the long prose. It is a separate skill folder so the main `SKILL.md` stays portable and unchanged; the eval harness can also send the lite file on its own. Install either or both; see [docs/install.md](docs/install.md).

This is not a process takeover. It does not create git worktrees, commits, or tickets unless you ask. If you already use [obra/superpowers](https://github.com/obra/superpowers), [mattpocock/skills](https://github.com/mattpocock/skills), or [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills), keep them. This skill owns the quality of the reasoning; those tools can still own interviews, planning format, or coding style.

## The loop

1. **Orient.** Read the request and the real context. Restate the goal and a success check.
2. **First impulse.** Record the answer you would have given immediately.
3. **Diverge.** Write at least two hypotheses that differ in behaviour, design, or cause, each with evidence and a way it could be wrong.
4. **Critique.** Attack the hypotheses with evidence. Drop what the facts rule out.
5. **Choose.** Pick one, or ask the user when the work would differ. Label the choice **Certain**, **Likely**, or **Guessing**, and say what would change your mind.
6. **Verify.** Look up names and APIs. Run the cheapest real check that could prove you wrong.
7. **Act, then reflect.** Do the work. Report the mode, the first impulse, the choice, the delta, and what was verified.

Modes:

- **Light** — the request is already clear and the change is small. State assumptions, do the work, verify if a cheap check exists. Skip the full loop.
- **Standard** — the default for features, bug fixes, design choices, and non-trivial questions.
- **Deep** — architecture, security, data loss, or ambiguous intent. At least three hypotheses and a stronger check.

If the choice matches the first impulse, say so. A loop that always agrees with the first impulse is a warning, not a success.

## Install

Copy `skills/think-twice/` into the skills folder your tool reads. Paths below are from each tool's documentation as of 4 December 2026. Step-by-step commands and sources: [docs/install.md](docs/install.md).

| Tool | User-level folder |
|------|-------------------|
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/think-twice/` |
| [Cursor](https://cursor.com/docs/skills) | `~/.cursor/skills/think-twice/` |
| [Kiro](https://kiro.dev/docs/skills/) | `~/.kiro/skills/think-twice/` |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `~/.agents/skills/think-twice/` |

I have not verified these installs inside each tool.

## Examples

Worked transcripts are in [`examples/`](examples/). Each file is marked as **illustrative** (written by hand) or **real** (raw model output).

## Eval

[`eval/`](eval/) compares four conditions on the same 16 short tasks, the same local model, and the same seeds:

- **baseline** — the task prompt only
- **cot** — the task prompt plus "Think step by step before answering."
- **think-twice** — the full skill in the system message, then the task prompt
- **think-twice-lite** — the compact skill in the system message, then the task prompt

Tasks cover planted debugging bugs, ambiguous specs, estimation traps, and code-review bugs. Each item has an objective answer key. Grading is deterministic (no judge model). Metrics are correctness, how often the final answer differs from the stated first impulse and whether that change helped, how often the response mentions the evidence in the prompt, and prompt tokens, completion tokens, and wall time.

On `llama3.2:3b`, both think-twice and think-twice-lite were less accurate than a no-skill baseline and a step-by-step control. The lite variant used fewer tokens and followed the answer format more often than the full skill, but did not raise accuracy. Results, method, machine, and date: [eval/RESULTS.md](eval/RESULTS.md). Raw traces: [eval/results/raw.jsonl](eval/results/raw.jsonl).

The published numbers come from `llama3.2:3b` on a local Ollama server. A 3B model is a weak test. Larger models may differ. The results do not claim that either skill variant improves answers, or beats a baseline or any other skill, unless the numbers in `RESULTS.md` show it.

### Run the eval with xAI Grok (optional)

The harness has an optional `xai` backend that calls the [xAI Responses API](https://docs.x.ai/developers/rest-api-reference/inference/responses). It is off by default and needs your own key in `XAI_API_KEY`; the key is read only from the environment.

```bash
export XAI_API_KEY=...   # your key
python3 eval/run.py --backend xai --model grok-4.7 --runs 1 --out eval/results/xai-grok/raw.jsonl
```

The request sends the model, the messages, temperature and a max-output-token cap. It sends no seed, so repeated runs are not seed-matched. The backend is covered by offline unit tests only (`eval/test_xai_backend.py`); I have not yet run the eval against Grok, so there are no Grok results in this repository. Model names change, so check the [xAI model list](https://docs.x.ai/docs/models) first.

Rerun:

```bash
python3 -m unittest discover -s eval
python3 eval/run.py && python3 eval/summarize.py
```

Or `make test` and `make eval` if you have make. The runner resumes from rows already in `eval/results/raw.jsonl`. Default settings are in `eval/run.py`: five seeds (1–5), temperature 0.7, `num_ctx` 6144.

## Credits

The loop draws ideas from, and is meant to sit alongside:

- [obra/superpowers](https://github.com/obra/superpowers) (MIT) — prepare before acting, read the repo first, and do not claim success without a fresh check.
- [mattpocock/skills](https://github.com/mattpocock/skills) (MIT) — facts are the agent's job; product decisions are the user's. No process lock-in.
- [multica-ai/andrej-karpathy-skills](https://github.com/multica-ai/andrej-karpathy-skills) (README states MIT) — smallest design that works, edits that trace to the request, a verifiable goal.

The wording here is original. Nothing was copied from those projects beyond what their licences already allow.

The `SKILL.md` format follows the [Agent Skills specification](https://agentskills.io/specification).

## Status

v0.1.0. What is not verified:

- Install and auto-invocation in Claude Code, Cursor, Kiro, and Codex. The paths above are from their public docs, not from a test in each app.
- Behaviour on models larger than 3B.
- Production use as a default skill.

## License

[MIT](LICENSE), copyright 2026 Ram Surya Chelluboyina.
