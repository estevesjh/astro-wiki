# Agents — Astro LLM Wiki

Skills for this repository live in `.agents/skills/llm-wiki/` — a tool-neutral location compatible with Antigravity (`agy`), Claude Code, and Codex.

**At the start of every session, read `.agents/skills/llm-wiki/SKILL.md` and `wiki/SCHEMA.md` before doing anything else.**

## Key Rules

1. **`raw/` is strictly read-only.** It symlinks to the local `mcp-ads-arxiv/library/` corpus. Never edit, rename, or delete anything in `raw/` or `$DEV_NOTES_PAPERS`.
2. **All wiki operations go through `wiki.py`** (or follow `wiki/SCHEMA.md` and `wiki/tables/SCHEMA.md` verbatim).
3. **Default LLM backend is `agy`** (`LLM_PROVIDER=agy`, using `gemini-4-hydrogen-medium` / `gemini-4-hydrogen-high`). Launch an interactive session via `./start-agy.sh`.
4. **Verify before finishing:** Run `python3 .agents/skills/llm-wiki/scripts/wiki.py lint` and `./check-filenames.sh --all` after edits.
