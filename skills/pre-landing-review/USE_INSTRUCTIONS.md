# Using the pre-landing-review skill

This document instructs agents, orchestrators, and subagents on how to delegate to or invoke the `pre-landing-review` skill across agent conversations.

## When to delegate to this skill

Delegate to this skill when:
- Before committing changes larger than 100 lines or touching more than 5 files.
- Before landing changes to core infrastructure, public APIs, or storage layers.

Do **not** use this skill for:
- Trivial one-liner fixes or pure documentation updates.

## Required context to pass

The calling agent must provide:
1. `git diff --stat` and staged/unstaged patch.
2. Project test and lint commands.

## Invocation methods

### Method 1: Subagent delegation (multi-agent workflow)

When launching a subagent (via `invoke_subagent` or task runner):

```json
{
  "role": "Pre-Landing Reviewer",
  "prompt": "You are a specialist executing skills/pre-landing-review/SKILL.md.\n\nContext:\n<insert required context>\n\nInstructions:\nWalk through all 5 checklist sections (Edge Cases, Error Paths, Test Coverage, Documentation, Code Quality), run the stack smoke checks, and report any blockers before commit."
}
```

### Method 2: Conversation prompt injection

If activating within a single conversation:

```text
Activate the pre-landing-review skill (skills/pre-landing-review/SKILL.md).
Walk through all 5 checklist sections (Edge Cases, Error Paths, Test Coverage, Documentation, Code Quality), run the stack smoke checks, and report any blockers before commit.
```

## Expected output format

The delegated agent must return:
1. Completed 5-section checklist with pass/fail evidence.
2. List of resolved edge cases or remaining commit blockers.

## Caller verification checklist

Before accepting the output, the calling agent must check:
- [ ] Null/empty/boundary inputs and error paths were checked.
- [ ] Smoke tests and linters ran after the last edit.
