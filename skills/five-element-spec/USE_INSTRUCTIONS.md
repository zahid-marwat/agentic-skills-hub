# Using the five-element-spec skill

This document instructs agents, orchestrators, and subagents on how to delegate to or invoke the `five-element-spec` skill across agent conversations.

## When to delegate to this skill

Delegate to this skill when:
- Before implementing a feature or GitHub issue with ambiguous requirements.
- When multi-agent teams need an explicit binary done/not-done contract prior to coding.

Do **not** use this skill for:
- Urgent, fully specified one-line bug fixes.

## Required context to pass

The calling agent must provide:
1. Raw user request, issue description, or product brief.
2. Relevant codebase paths and constraints.

## Invocation methods

### Method 1: Subagent delegation (multi-agent workflow)

When launching a subagent (via `invoke_subagent` or task runner):

```json
{
  "role": "Technical Spec Author",
  "prompt": "You are a specialist executing skills/five-element-spec/SKILL.md.\n\nContext:\n<insert required context>\n\nInstructions:\nProduce a complete Five-Element Spec (Problem, Scope with explicit non-goals, testable Acceptance Criteria, Edge Cases, and two-sentence Success Criterion) without writing implementation code yet."
}
```

### Method 2: Conversation prompt injection

If activating within a single conversation:

```text
Activate the five-element-spec skill (skills/five-element-spec/SKILL.md).
Produce a complete Five-Element Spec (Problem, Scope with explicit non-goals, testable Acceptance Criteria, Edge Cases, and two-sentence Success Criterion) without writing implementation code yet.
```

## Expected output format

The delegated agent must return:
1. Completed Five-Element Spec document ready for approval or delegation.

## Caller verification checklist

Before accepting the output, the calling agent must check:
- [ ] Scope explicitly states both in-scope deliverables and out-of-scope non-goals.
- [ ] Acceptance criteria are concrete and testable.
