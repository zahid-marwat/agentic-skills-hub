# Using the lighthouse-performance-gate skill

This document instructs agents, orchestrators, and subagents on how to delegate to or invoke the `lighthouse-performance-gate` skill across agent conversations.

## When to delegate to this skill

Delegate to this skill when:
- Evaluate and optimize Core Web Vitals (LCP, INP, CLS) against automated Lighthouse CI budgets.
- A workflow requires specialized `frontend & ui design` guidance covered by `lighthouse-performance-gate`.

Do **not** use this skill for:
- Tasks unrelated to `lighthouse, core-web-vitals, lcp`.

## Required context to pass

The calling agent must provide:
1. **Target files or scope**: Relevant code, configuration, infrastructure manifests, or specification paths.
2. **Goal & constraints**: Expected outcome, runtime stack, and non-functional limits.
3. **Verification status**: Any test, lint, or diagnostic outputs already gathered.

## Invocation methods

### Method 1: Subagent delegation (multi-agent workflow)

When launching a subagent (via `invoke_subagent` or task runner):

```json
{
  "role": "Web Performance Auditor",
  "prompt": "You are a specialist executing skills/lighthouse-performance-gate/SKILL.md.\n\nTarget Scope:\n<insert files or scope>\n\nInstructions:\nEvaluate and optimize Core Web Vitals (LCP, INP, CLS) against automated Lighthouse CI budgets. Follow all rules and constraints in skills/lighthouse-performance-gate/SKILL.md and return actionable findings or verified changes."
}
```

### Method 2: Conversation prompt injection

If activating within a single conversation:

```text
Activate the lighthouse-performance-gate skill (skills/lighthouse-performance-gate/SKILL.md).
Evaluate and optimize Core Web Vitals (LCP, INP, CLS) against automated Lighthouse CI budgets.
```

## Expected output format

The delegated agent must return:
1. **Summary & Artifacts**: Implemented changes, configurations, or structured audit findings with exact file paths.
2. **Verification Summary**: Commands or checks executed, outcomes, and any remaining limitations.

## Caller verification checklist

Before accepting the output, the calling agent must check:
- [ ] Deliverables follow all safety constraints and limitations defined in `skills/lighthouse-performance-gate/SKILL.md`.
- [ ] Any generated commands or code avoid hardcoded secrets or destructive defaults.
- [ ] Verification evidence matches the current workspace state.
