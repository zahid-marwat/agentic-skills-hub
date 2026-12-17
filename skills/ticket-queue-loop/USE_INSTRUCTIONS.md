# Using the ticket-queue-loop skill

This document instructs agents, orchestrators, and subagents on how to delegate to or invoke the `ticket-queue-loop` skill across agent conversations.

## When to delegate to this skill

Delegate to this skill when:
- Executing a backlog of vertical tickets iteratively where workers must not self-certify completion.

Do **not** use this skill for:
- Exploratory research or single-shot conversational edits.

## Required context to pass

The calling agent must provide:
1. Queue state under `.ralph/` (plan, items, loop configuration).
2. Baseline and item-level verification commands.

## Invocation methods

### Method 1: Subagent delegation (multi-agent workflow)

When launching a subagent (via `invoke_subagent` or task runner):

```json
{
  "role": "Loop Orchestrator",
  "prompt": "You are a specialist executing skills/ticket-queue-loop/SKILL.md.\n\nContext:\n<insert required context>\n\nInstructions:\nExecute one vertical ticket per fresh worker iteration, enforce path constraints, run baseline and current verification gates outside the worker on the immutable tree, and commit only on exit 0."
}
```

### Method 2: Conversation prompt injection

If activating within a single conversation:

```text
Activate the ticket-queue-loop skill (skills/ticket-queue-loop/SKILL.md).
Execute one vertical ticket per fresh worker iteration, enforce path constraints, run baseline and current verification gates outside the worker on the immutable tree, and commit only on exit 0.
```

## Expected output format

The delegated agent must return:
1. Per-iteration state update, external gate logs, and verified topic-branch commit.

## Caller verification checklist

Before accepting the output, the calling agent must check:
- [ ] Only one ticket was processed per iteration.
- [ ] Verification gate ran outside the worker context on the candidate tree.
