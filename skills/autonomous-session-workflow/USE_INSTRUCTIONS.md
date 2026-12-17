# Using the autonomous-session-workflow skill

This document instructs agents, orchestrators, and subagents on how to delegate to or invoke the `autonomous-session-workflow` skill across agent conversations.

## When to delegate to this skill

Delegate to this skill when:
- Running unattended or scheduled agent sessions selecting work from a backlog or issue queue.
- Coordinating concurrent agent sessions to avoid duplicate work.

Do **not** use this skill for:
- Short, interactive single-turn Q&A with a human operator.

## Required context to pass

The calling agent must provide:
1. Repository identity files (`AGENTS.md`, `CLAUDE.md`) and active task queue/backlog.
2. Current `git status` and recent session logs or journals.

## Invocation methods

### Method 1: Subagent delegation (multi-agent workflow)

When launching a subagent (via `invoke_subagent` or task runner):

```json
{
  "role": "Autonomous Session Coordinator",
  "prompt": "You are a specialist executing skills/autonomous-session-workflow/SKILL.md.\n\nContext:\n<insert required context>\n\nInstructions:\nExecute Phases 1 through 5 strictly in order: Context Load, Tiered Work-Selection, Coordination Claim, Execute, and Persist-Learning."
}
```

### Method 2: Conversation prompt injection

If activating within a single conversation:

```text
Activate the autonomous-session-workflow skill (skills/autonomous-session-workflow/SKILL.md).
Execute Phases 1 through 5 strictly in order: Context Load, Tiered Work-Selection, Coordination Claim, Execute, and Persist-Learning.
```

## Expected output format

The delegated agent must return:
1. Selected task claim record, shipped artifacts, verification logs, and persisted session learning entry.

## Caller verification checklist

Before accepting the output, the calling agent must check:
- [ ] Work item was explicitly claimed before execution to prevent collisions.
- [ ] Session learnings and handoff state were persisted before exit.
