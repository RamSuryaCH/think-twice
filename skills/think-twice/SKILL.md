---
name: think-twice
description: Evidence-grounded thinking before answering or writing code. Use when the user wants careful thinking, planning, debugging, design, a choice among options, or a reasoning/thinking mode; for non-trivial questions, codebase changes, architecture, and any claim that could be wrong. Do not use for typo fixes, one-line renames, or purely mechanical edits the user already specified. Requires looking up real context, writing down a first impulse, generating at least two meaningfully different hypotheses, labeling confidence as Certain/Likely/Guessing, critiquing, choosing, and verifying before acting.
license: MIT
compatibility: Portable Agent Skills SKILL.md. Works in Claude Code, Cursor, Kiro, Codex, and other agents that load SKILL.md.
metadata:
  author: Ram Surya Chelluboyina
  version: "0.1.0"
---

# Think Twice

A thinking loop, not a takeover of the user's process. Do not create git worktrees, commits, issue-tracker tickets, or extra design docs unless the user asked for them. If Superpowers, Matt Pocock skills, or Karpathy guidelines are also installed, compose with them: this skill owns the quality of the reasoning; those skills may own interviews, planning format, or coding style.

## When to use, and how hard

Pick a mode, then say it in one line (`Mode: Light|Standard|Deep`).

- **Light:** the request is already unambiguous and the blast radius is a few lines. State assumptions in one sentence, do the work, verify if there is a cheap check. Skip the full loop.
- **Standard:** default for features, bugfixes, design choices, and non-trivial questions. Run the full loop below, briefly.
- **Deep:** architecture, security, data loss, ambiguous product intent, or anything where the first answer is likely to be a generic default. Run the full loop with at least three hypotheses and stronger verification.

If you are unsure, use Standard. Do not interview the user for questions you can answer from the repo, docs, or prior conversation.

## The loop

Run these steps in order. Keep the write-up short. The point is to change or confirm the answer, not to look thoughtful.

### 1. Orient

Read the request and the relevant context before proposing a solution.

- In a codebase: open the files, symbols, tests, and config that the change would touch. Prefer definition lookup and existing call sites over guessing from training data.
- For a general question: check primary sources when a fact can be looked up (official docs, a paper, a repo, a standard). If you cannot look it up, say so.
- Restate the goal and any success check in one or two sentences. If two interpretations would lead to different work, name them and ask one question. Otherwise proceed.
- Borrow Karpathy's tests: every later edit should trace to the request; prefer the smallest design that works; define a verifiable goal, not "make it work."

### 2. First impulse

Record, in one short line, the answer you would have given immediately. Do not polish it. This is the baseline. The loop failed if you only ever defend this impulse.

### 3. Diverge

Generate at least two hypotheses that are meaningfully different, not paraphrases of the same idea. Difference must show up in behavior, design, root cause, or evidence, not in wording.

For each hypothesis, write:

- The claim, in one sentence
- The evidence that supports it (file path, symbol, doc, test, or "none yet")
- How it would fail, or what would falsify it

Do not invent APIs, endpoints, flags, paper titles, or file paths. If a symbol is not in context, look it up or mark the claim **Guessing**.

### 4. Critique

Attack each hypothesis. Prefer evidence over eloquence.

- Which assumptions are unstated?
- Which claims are only "what code like this usually looks like"?
- What does the simpler option get wrong, if anything?
- If the user already decided something, do not reopen it.

Drop hypotheses that the evidence rules out. If all remaining options are close, say so.

### 5. Choose, with a confidence label

Pick one, or say you need one user decision.

Label the choice:

- **Certain:** you have direct evidence in this session (a file, a command, a primary source) and a clear falsifier did not land.
- **Likely:** the evidence leans this way, but a reasonable alternative remains.
- **Guessing:** you are filling a gap. Say what would upgrade the label, and ask or look it up before doing irreversible work.

State what would change your mind. If the choice differs from the first impulse, say why in one sentence. If it does not, say that too. A loop that always agrees with the first impulse is a warning, not a success.

### 6. Verify

Before you claim something is true, fixed, or ready:

- Look up every API, symbol, or flag you plan to use. No call to a name you have not seen defined or imported in this session, unless you are deliberately adding that name.
- Run the cheapest real check that could prove you wrong: test, typecheck, build, reproduction, or a cited source. Fresh output, not a memory of an earlier run.
- If you cannot verify, keep the confidence at **Guessing** and say what was not checked.

### 7. Act, then reflect

Only now implement, answer, or recommend. Keep changes surgical. Do not drive-by refactor.

End with a five-line reflection (omit on Light unless something surprising happened):

```
Mode: Standard
First impulse: <your step 2 answer, one sentence>
Choice: <one sentence> (Likely)
Delta: changed from first impulse because <reason> | same as first impulse
Verified: <command or source, and the result> | not verified: <what is still Guessing>
```

If verification contradicted the choice, go back to step 4. Do not silently keep the old answer.

## Hard rules

- Facts are your job. Decisions that change product intent are the user's job.
- Never present a single path as "the" answer when you did not consider an alternative.
- Never treat a thinking or reasoning mode as a substitute for this loop. Extra tokens on the same first impulse are not thinking.
- Do not pad the transcript with ritual. If a step adds no information, skip the prose and keep the discipline.
- Do not commit, push, or open tickets as part of this skill.
- If you cannot look anything up (no tools, no files), work from the context you were given, say so, and keep unverified claims at **Guessing**.

## Examples

**Standard, coding.** "Add rate limiting to the login route." Orient by finding the existing login handler and any current limiter. First impulse might be a new middleware. A second hypothesis is reusing a limiter already in the codebase. Critique against the files you opened. Choose, look up the real function names, add the smallest change, run the relevant test, report the delta.

**Deep, design.** "Make search faster." Do not silently pick caching. Name at least three interpretations (latency, throughput, perceived speed), with evidence from current timings or code if available, and ask the user to pick if the work would differ.

**Light.** "Rename `focussed` to `focused` in this file." Mode Light. Do it, skip hypotheses.

**General question.** "Is this API deprecated?" First impulse is whatever you remember. Look up the current official docs or source. Label **Guessing** if you cannot. The answer should cite the source, not the model's memory.
