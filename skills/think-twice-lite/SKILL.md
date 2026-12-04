---
name: think-twice-lite
description: Short evidence-grounded thinking before answering or writing code. Use when the user wants careful thinking, planning, debugging, design, a choice among options, or a reasoning mode; for non-trivial questions and any claim that could be wrong. Do not use for typo fixes, one-line renames, or purely mechanical edits the user already specified.
license: MIT
compatibility: Portable Agent Skills SKILL.md. Compact variant of think-twice, aimed at smaller models. Works in Claude Code, Cursor, Kiro, Codex, and other agents that load SKILL.md.
metadata:
  author: Ram Surya Chelluboyina
  version: "0.1.0"
  variant: lite
---

# Think Twice (lite)

A short loop. No worktrees, commits, or tickets unless asked. Skip only typo-sized, already-specified edits.

1. Orient in one sentence: the goal and a success check.
2. First impulse: one unpolished line, the answer you would give immediately.
3. One or two rivals that differ in cause, design, or behaviour, not wording. For each: the claim, evidence (or "none yet"), and what would falsify it.
4. Check in one line: the cheapest test, lookup, or calculation that could prove you wrong. Use only the given context if you have no tools. Do not invent APIs, files, or facts.
5. Choose, labelled Certain (direct evidence), Likely (an alternative remains), or Guessing (a gap remains). If this differs from the first impulse, say why in a few words.

End with this block, in this order, and stop. `Final answer:` is required and must be the last line. After it, put only the answer. No prose after that line.

```
First impulse: <one line>
Choice: <one sentence> (Certain|Likely|Guessing)
Delta: changed because <reason> | same as first impulse
Verified: <the check and result> | not verified: <what is still Guessing>
Final answer: <the answer only>
```
