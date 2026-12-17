# Agent Skill Specification

This document defines the canonical layout, metadata, and agent-delegation format for **Agentic Skills Hub**.

## Directory Structure

Every approved skill lives in its own flat directory under `skills/<slug>/`:

```text
skills/
  <slug>/
    SKILL.md               # Required — agent instructions with YAML frontmatter
    metadata.json          # Required — structured provenance, licensing, and catalog metadata
    USE_INSTRUCTIONS.md    # Required — cross-agent & cross-conversation delegation guide
    LICENSE                # Required for third-party skills when upstream provides one
    references/            # Optional — on-demand domain docs and checklists
    scripts/               # Optional — verified standard-library helper scripts
    templates/             # Optional — reusable output templates
```

`<slug>` must be lowercase `kebab-case` (`^[a-z0-9]+(?:-[a-z0-9]+)*$`) and match both the directory name and `metadata.json`'s `name` field.

## Naming Conventions

All skill slugs must be self-explanatory and consistent across the catalog:
- Use descriptive `<domain>-<capability>` or `<verb>-<noun>` lowercase kebab-case (2–4 words), such as `git-worktree-cleanup`, `sast-security-scanning`, or `neon-postgres-patterns`.
- Never use numeric prefixes (`00-*`), duplicated words (`accessibility-*-accessibility-*`), cryptic internal codenames, or client/author branding suffixes (`*-claude-skill`, `*-skill`, `*-devsec`, `*-yylo`).
- Keep original upstream project names or aliases in `metadata.json`'s `display_name` when helpful.

## `SKILL.md` Format

`SKILL.md` starts with YAML frontmatter (`name` and `description` required; `slug`, `category`, `framework`, `verification`, `source` recommended) followed by a Markdown body with an H1 heading, workflow, constraints, verification steps, and a link to `[USE_INSTRUCTIONS.md](USE_INSTRUCTIONS.md)`.

## `metadata.json` Schema

Required fields validated by `scripts/validate-skills.py`:

| Field | Type | Description |
|---|---|---|
| `name` | string | Lowercase kebab-case slug matching `skills/<slug>/` |
| `description` | string | Concise, specific summary of what the skill does and when to apply it |
| `category` | string | Canonical category (e.g., `Code Quality & Review`, `Frontend & UI Design`, `Developer Tools`, `Security & Verification`, `Templates & Workflows`, `Runbooks & Diagnostics`) |
| `tags` | string[] | Searchable keywords |
| `source_repository` | URL | HTTP(S) source repository URL |
| `original_path` | string | Path within the source repository |
| `author` | string | Original author or organization |
| `license` | string | SPDX or explicit license identifier |
| `source_commit` | string \| null | Upstream commit SHA or release tag |
| `date_added` | string | ISO date (`YYYY-MM-DD`) added |
| `last_verified` | string | ISO date (`YYYY-MM-DD`) last verified |
| `adapted` | boolean | Whether instructions or scripts were modified from upstream |
| `supported_agents` | string[] | Verified agent runtimes (`Claude Code`, `Codex`, `Cursor`, `Gemini CLI`, `GitHub Copilot`, etc.) |
| `admission_status` | string | Must be `Approved` for skills under `skills/` |

Optional enrichment fields used by catalog and endpoint generators:
- `display_name` (string): Human-readable title
- `framework` (string): Primary runtime target (`Multi-Framework`, `Claude Code`, `Codex`, `React`, etc.)
- `verification` (string): `listed` or `security_reviewed`
- `upstream_source` (URL): Original upstream project URL if curated via an aggregator

## `USE_INSTRUCTIONS.md` Format

Every skill includes `USE_INSTRUCTIONS.md` documenting:
- When to delegate (and when not to)
- Required context inputs
- Subagent JSON prompt and single-conversation prompt injection snippets
- Expected output format and caller verification checklist

## Machine-Readable Endpoints

Generated automatically by `python scripts/build-index.py`:
- `skills.json` / `skills-index.json` — canonical skill catalog
- `codex.json` — Codex-oriented manifest
- `openclaw.json` — OpenClaw-oriented manifest
- `llms.txt` — concise discovery summary for LLM agents
- `CATALOG.md` / `SKILLS_INDEX.md` — browsable Markdown indexes
- `categories/` & `industries/` — category and workflow collection views
