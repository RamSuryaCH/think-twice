# Install

think-twice is one folder: `skills/think-twice/` with a single `SKILL.md`. It follows the open [Agent Skills format](https://agentskills.io/specification) (YAML frontmatter with `name` and `description`, then Markdown). The folder name must match `name`, so keep it as `think-twice`.

Get the files:

```bash
git clone https://github.com/RamSuryaCH/think-twice.git
cd think-twice
```

Then copy the `skills/think-twice` folder to the place your tool reads. Use the user-level path to have it in every project, or the project-level path to keep it in one repo.

| Tool | User-level | Project-level | Invoke by hand |
|------|-----------|---------------|----------------|
| Claude Code | `~/.claude/skills/think-twice/` | `.claude/skills/think-twice/` | `/think-twice` |
| Cursor | `~/.cursor/skills/think-twice/` or `~/.agents/skills/think-twice/` | `.cursor/skills/think-twice/` or `.agents/skills/think-twice/` | `/think-twice` |
| Kiro | `~/.kiro/skills/think-twice/` | `.kiro/skills/think-twice/` | `/think-twice` |
| Codex | `~/.agents/skills/think-twice/` | `.agents/skills/think-twice/` | `$think-twice` or `/skills` |

## Claude Code

```bash
mkdir -p ~/.claude/skills
cp -r skills/think-twice ~/.claude/skills/
```

Claude Code reads `SKILL.md` from `~/.claude/skills/<name>/` (personal) and `.claude/skills/<name>/` (project). It uses `description` to decide when to load the skill. Source: [Extend Claude with skills](https://code.claude.com/docs/en/skills).

## Cursor

```bash
mkdir -p ~/.cursor/skills
cp -r skills/think-twice ~/.cursor/skills/
```

Cursor discovers skills in `.agents/skills/`, `.cursor/skills/`, `~/.agents/skills/` and `~/.cursor/skills/`, and also reads the Claude and Codex skill folders for compatibility. Source: [Cursor Agent Skills](https://cursor.com/docs/skills).

## Kiro

```bash
mkdir -p ~/.kiro/skills
cp -r skills/think-twice ~/.kiro/skills/
```

Kiro loads skills from `.kiro/skills/` (workspace) and `~/.kiro/skills/` (global). Kiro CLI 3.7.1 or later also reads `.agents/skills/` and `~/.agents/skills/`. If you use a custom Kiro agent, custom agents do not load skills by default: add `"skill://.kiro/skills/*/SKILL.md"` to the agent's `resources`. Source: [Kiro Agent Skills](https://kiro.dev/docs/skills/).

## Codex

```bash
mkdir -p ~/.agents/skills
cp -r skills/think-twice ~/.agents/skills/
```

Codex scans `.agents/skills` from the working directory up to the repository root, and `~/.agents/skills` for user-wide skills. Restart Codex if the skill does not show up. Source: [Build skills](https://learn.chatgpt.com/docs/build-skills).


## think-twice-lite

`skills/think-twice-lite/` is a compact sibling of the main skill, for smaller models or a tight context window. It is a separate Agent Skills folder (`name: think-twice-lite`), so the main `SKILL.md` stays the full portable skill and does not have to be split at install time.

Copy that folder instead of, or as well as, `skills/think-twice/`. The paths are the same, with `think-twice-lite` as the folder name:

```bash
cp -r skills/think-twice-lite ~/.claude/skills/
# or ~/.cursor/skills/  ~/.kiro/skills/  ~/.agents/skills/
```

Invoke it as `/think-twice-lite` (Claude Code, Cursor, Kiro) or `$think-twice-lite` (Codex).
## Notes

- The frontmatter fields `license`, `compatibility` and `metadata` are optional in the spec. If a tool complains about one, delete that line; nothing in the body depends on them.
- The skill loads on its own when the task matches the description. To force it, invoke it by name (see the table).
- Paths and discovery rules are taken from each tool's documentation as of 4 December 2026. They change, so check the linked page if a tool does not pick the skill up. I have not run an install in each of these tools; see [Status](../README.md#status).
