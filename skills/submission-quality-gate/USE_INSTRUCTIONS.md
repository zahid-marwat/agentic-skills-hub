# Using the submission-quality-gate skill

This document instructs agents, orchestrators, and subagents on how to delegate to or invoke the `submission-quality-gate` skill across agent conversations.

## When to delegate to this skill

Delegate to this skill when:
- Before submitting any significant analysis, architecture plan, or code change — especially in autonomous runs.
- When a first-pass solution feels complete too quickly or risks satisficing.

Do **not** use this skill for:
- Simple factual answers or single-line formatting edits.

## Required context to pass

The calling agent must provide:
1. Draft output, patch, or plan produced by the primary agent.
2. Original user acceptance criteria.

## Invocation methods

### Method 1: Subagent delegation (multi-agent workflow)

When launching a subagent (via `invoke_subagent` or task runner):

```json
{
  "role": "Quality Gate Verifier",
  "prompt": "You are a specialist executing skills/submission-quality-gate/SKILL.md.\n\nContext:\n<insert required context>\n\nInstructions:\nApply the 3 Lazy-Check questions, challenge rationalizations using the Anti-Rationalization Table, verify root causes and alternatives, and execute the Verification Checklist before approving submission."
}
```

### Method 2: Conversation prompt injection

If activating within a single conversation:

```text
Activate the submission-quality-gate skill (skills/submission-quality-gate/SKILL.md).
Apply the 3 Lazy-Check questions, challenge rationalizations using the Anti-Rationalization Table, verify root causes and alternatives, and execute the Verification Checklist before approving submission.
```

## Expected output format

The delegated agent must return:
1. Lazy-check verdict with challenged assumptions or silent shortcuts caught.
2. Verified improvements or sign-off per the Verification Checklist.

## Caller verification checklist

Before accepting the output, the calling agent must check:
- [ ] Root cause rather than surface symptom was addressed.
- [ ] No red-flag rationalizations remain unverified.
