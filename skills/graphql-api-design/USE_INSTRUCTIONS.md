# Using the graphql-api-design skill

This document instructs agents, orchestrators, and subagents on how to delegate to or invoke the `graphql-api-design` skill across agent conversations.

## When to delegate to this skill

Delegate to this skill when:
- Design schema-first GraphQL APIs with DataLoader batching, pagination, authorization directives, and query depth limits.
- A workflow requires specialized `backend, apis & databases` guidance covered by `graphql-api-design`.

Do **not** use this skill for:
- Tasks unrelated to `graphql, api, schema`.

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
  "role": "GraphQL API Architect",
  "prompt": "You are a specialist executing skills/graphql-api-design/SKILL.md.\n\nTarget Scope:\n<insert files or scope>\n\nInstructions:\nDesign schema-first GraphQL APIs with DataLoader batching, pagination, authorization directives, and query depth limits. Follow all rules and constraints in skills/graphql-api-design/SKILL.md and return actionable findings or verified changes."
}
```

### Method 2: Conversation prompt injection

If activating within a single conversation:

```text
Activate the graphql-api-design skill (skills/graphql-api-design/SKILL.md).
Design schema-first GraphQL APIs with DataLoader batching, pagination, authorization directives, and query depth limits.
```

## Expected output format

The delegated agent must return:
1. **Summary & Artifacts**: Implemented changes, configurations, or structured audit findings with exact file paths.
2. **Verification Summary**: Commands or checks executed, outcomes, and any remaining limitations.

## Caller verification checklist

Before accepting the output, the calling agent must check:
- [ ] Deliverables follow all safety constraints and limitations defined in `skills/graphql-api-design/SKILL.md`.
- [ ] Any generated commands or code avoid hardcoded secrets or destructive defaults.
- [ ] Verification evidence matches the current workspace state.
