# Using the docs-progressive-disclosure skill

This document instructs agents, orchestrators, and subagents on how to delegate to or invoke the `docs-progressive-disclosure` skill across agent conversations.

## When to delegate to this skill

Delegate to this skill when:
- Refactor bloated `AGENTS.md`, `CLAUDE.md`, or developer guides (>500 lines) that bloat agent context windows.

Do **not** use this skill for:
- Short, single-page READMEs under 200 lines.

## Required context to pass

The calling agent must provide:
1. Path to the monolithic Markdown documentation file.
2. Target directory structure and link conventions.

## Invocation methods

### Method 1: Subagent delegation (multi-agent workflow)

When launching a subagent (via `invoke_subagent` or task runner):

```json
{
  "role": "Documentation Architect",
  "prompt": "You are a specialist executing skills/docs-progressive-disclosure/SKILL.md.\n\nContext:\n<insert required context>\n\nInstructions:\nAnalyze line/token counts, design a slim index (~15-25% of original size) retaining purpose and quick reference, extract detail sections into subdirectories, and verify zero broken links."
}
```

### Method 2: Conversation prompt injection

If activating within a single conversation:

```text
Activate the docs-progressive-disclosure skill (skills/docs-progressive-disclosure/SKILL.md).
Analyze line/token counts, design a slim index (~15-25% of original size) retaining purpose and quick reference, extract detail sections into subdirectories, and verify zero broken links.
```

## Expected output format

The delegated agent must return:
1. Slimmed index file, extracted topic files, and before/after line & token comparison.

## Caller verification checklist

Before accepting the output, the calling agent must check:
- [ ] No information was dropped during extraction — only reorganized.
- [ ] All relative markdown links resolve cleanly.
