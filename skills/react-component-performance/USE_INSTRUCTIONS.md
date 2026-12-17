# Using the react-component-performance skill

This document instructs agents, orchestrators, and subagents on how to delegate to or invoke the `react-component-performance` skill across agent conversations.

## When to delegate to this skill

Delegate to this skill when:
- Diagnose unnecessary re-renders, waterfall data fetching, and heavy client bundles in React components.
- A workflow requires specialized `frontend & ui design` guidance covered by `react-component-performance`.

Do **not** use this skill for:
- Tasks unrelated to `react, performance, memoization`.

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
  "role": "React Performance Engineer",
  "prompt": "You are a specialist executing skills/react-component-performance/SKILL.md.\n\nTarget Scope:\n<insert files or scope>\n\nInstructions:\nDiagnose unnecessary re-renders, waterfall data fetching, and heavy client bundles in React components. Follow all rules and constraints in skills/react-component-performance/SKILL.md and return actionable findings or verified changes."
}
```

### Method 2: Conversation prompt injection

If activating within a single conversation:

```text
Activate the react-component-performance skill (skills/react-component-performance/SKILL.md).
Diagnose unnecessary re-renders, waterfall data fetching, and heavy client bundles in React components.
```

## Expected output format

The delegated agent must return:
1. **Summary & Artifacts**: Implemented changes, configurations, or structured audit findings with exact file paths.
2. **Verification Summary**: Commands or checks executed, outcomes, and any remaining limitations.

## Caller verification checklist

Before accepting the output, the calling agent must check:
- [ ] Deliverables follow all safety constraints and limitations defined in `skills/react-component-performance/SKILL.md`.
- [ ] Any generated commands or code avoid hardcoded secrets or destructive defaults.
- [ ] Verification evidence matches the current workspace state.
