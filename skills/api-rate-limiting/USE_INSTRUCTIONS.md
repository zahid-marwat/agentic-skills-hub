# Using the api-rate-limiting skill

This document instructs agents, orchestrators, and subagents on how to delegate to or invoke the `api-rate-limiting` skill across agent conversations.

## When to delegate to this skill

Delegate to this skill when:
- Implement bounded exponential backoff with jitter, Retry-After handling, circuit breakers, and idempotency keys.
- A workflow requires specialized `backend, apis & databases` guidance covered by `api-rate-limiting`.

Do **not** use this skill for:
- Tasks unrelated to `api, rate-limiting, backoff`.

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
  "role": "API Reliability Engineer",
  "prompt": "You are a specialist executing skills/api-rate-limiting/SKILL.md.\n\nTarget Scope:\n<insert files or scope>\n\nInstructions:\nImplement bounded exponential backoff with jitter, Retry-After handling, circuit breakers, and idempotency keys. Follow all rules and constraints in skills/api-rate-limiting/SKILL.md and return actionable findings or verified changes."
}
```

### Method 2: Conversation prompt injection

If activating within a single conversation:

```text
Activate the api-rate-limiting skill (skills/api-rate-limiting/SKILL.md).
Implement bounded exponential backoff with jitter, Retry-After handling, circuit breakers, and idempotency keys.
```

## Expected output format

The delegated agent must return:
1. **Summary & Artifacts**: Implemented changes, configurations, or structured audit findings with exact file paths.
2. **Verification Summary**: Commands or checks executed, outcomes, and any remaining limitations.

## Caller verification checklist

Before accepting the output, the calling agent must check:
- [ ] Deliverables follow all safety constraints and limitations defined in `skills/api-rate-limiting/SKILL.md`.
- [ ] Any generated commands or code avoid hardcoded secrets or destructive defaults.
- [ ] Verification evidence matches the current workspace state.
