# Using the adversarial-code-audit skill

This document instructs agents, orchestrators, and subagents on how to delegate to or invoke the `adversarial-code-audit` skill across agent conversations.

## When to delegate to this skill

Delegate to this skill when:
- Running deep red-team or edge-case audits on high-risk code, APIs, infrastructure, or agent workflows.
- Performing production-readiness checks where passing existing tests is insufficient.
- Executing bounded iterative root-cause repair with persistent round tracking.

Do **not** use this skill for:
- Small, routine implementation tasks or cosmetic edits.
- Quick style or formatting feedback.

## Required context to pass

The calling agent must provide:
1. Target revision / commit hash or uncommitted diff scope.
2. Authority mode (`review` read-only vs. `repair` allowing bounded local fixes).
3. Risk tier (`focused`, `standard`, or `critical`) and applicable lenses.

## Invocation methods

### Method 1: Subagent delegation (multi-agent workflow)

When launching a subagent (via `invoke_subagent` or task runner):

```json
{
  "role": "Adversarial Reviewer",
  "prompt": "You are a specialist executing skills/adversarial-code-audit/SKILL.md.\n\nContext:\n<insert required context>\n\nInstructions:\nEstablish target revision and authority mode, select lenses from references/triage.md, run the Map -> Attack -> Substantiate -> Trace Cause -> Repair -> Verify -> Re-attack loop, optionally track state via `python skills/adversarial-code-audit/scripts/gauntlet.py`, and return a structured final report using templates/final-report.md."
}
```

### Method 2: Conversation prompt injection

If activating within a single conversation:

```text
Activate the adversarial-code-audit skill (skills/adversarial-code-audit/SKILL.md).
Establish target revision and authority mode, select lenses from references/triage.md, run the Map -> Attack -> Substantiate -> Trace Cause -> Repair -> Verify -> Re-attack loop, optionally track state via `python skills/adversarial-code-audit/scripts/gauntlet.py`, and return a structured final report using templates/final-report.md.
```

## Expected output format

The delegated agent must return:
1. Final verdict (`REVIEW_COMPLETE`, `PASS_WITHIN_SCOPE`, `PASS_WITH_EXCEPTIONS`, `BLOCKED`, or `BUDGET_EXHAUSTED`).
2. Verified findings with executable counterexamples or exact source traces.
3. Executed checks, unexecuted checks, and residual risks.

## Caller verification checklist

Before accepting the output, the calling agent must check:
- [ ] Excluded lenses have recorded justifications.
- [ ] Every confirmed finding cites exact source locations or counterexamples.
- [ ] Repaired targets underwent a fresh re-attack round.
