# Using the multi-lens-review skill

This document instructs agents, orchestrators, and subagents on how to delegate to or invoke the `multi-lens-review` skill across agent conversations.

## When to delegate to this skill

Delegate to this skill when:
- Reviewing non-trivial PRs or diffs where correctness, security, and test gaps all matter.
- Replacing a single generic review pass with independent, focused review frames.

Do **not** use this skill for:
- Tiny, mechanical diffs or documentation-only edits.

## Required context to pass

The calling agent must provide:
1. PR diff (`git diff`) and list of changed files.
2. Intended behavior or linked issue/spec.
3. Current test suite execution status.

## Invocation methods

### Method 1: Subagent delegation (multi-agent workflow)

When launching a subagent (via `invoke_subagent` or task runner):

```json
{
  "role": "Multi-Lens Reviewer",
  "prompt": "You are a specialist executing skills/multi-lens-review/SKILL.md.\n\nContext:\n<insert required context>\n\nInstructions:\nRun three independent review passes (Correctness, Security, Test Coverage) against the diff, deduplicate overlapping findings, verify evidence against actual files, and emit the calibrated Findings report."
}
```

### Method 2: Conversation prompt injection

If activating within a single conversation:

```text
Activate the multi-lens-review skill (skills/multi-lens-review/SKILL.md).
Run three independent review passes (Correctness, Security, Test Coverage) against the diff, deduplicate overlapping findings, verify evidence against actual files, and emit the calibrated Findings report.
```

## Expected output format

The delegated agent must return:
1. Deduplicated findings conforming to the Finding Schema (severity, location, evidence, minimal fix).
2. Lens coverage summary confirming all three lenses were applied.

## Caller verification checklist

Before accepting the output, the calling agent must check:
- [ ] All three lenses (correctness, security, test coverage) ran independently.
- [ ] Duplicate findings across lenses are merged rather than repeated.
- [ ] Every finding cites verified lines in the current diff.
