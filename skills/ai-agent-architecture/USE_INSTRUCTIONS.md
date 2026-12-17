# Using the ai-agent-architecture skill

This document instructs agents, orchestrators, and subagents on how to delegate to or invoke the `ai-agent-architecture` skill across agent conversations.

## When to delegate to this skill

Delegate to this skill when:
- Architect production agentic systems covering planning loops, tool orchestration, guardrails, and failure recovery.
- A workflow requires specialized `ai, agents & context engineering` guidance covered by `ai-agent-architecture`.

Do **not** use this skill for:
- Tasks unrelated to `agents, architecture, planning`.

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
  "role": "AI Systems Architect",
  "prompt": "You are a specialist executing skills/ai-agent-architecture/SKILL.md.\n\nTarget Scope:\n<insert files or scope>\n\nInstructions:\nArchitect production agentic systems covering planning loops, tool orchestration, guardrails, and failure recovery. Follow all rules and constraints in skills/ai-agent-architecture/SKILL.md and return actionable findings or verified changes."
}
```

### Method 2: Conversation prompt injection

If activating within a single conversation:

```text
Activate the ai-agent-architecture skill (skills/ai-agent-architecture/SKILL.md).
Architect production agentic systems covering planning loops, tool orchestration, guardrails, and failure recovery.
```

## Expected output format

The delegated agent must return:
1. **Summary & Artifacts**: Implemented changes, configurations, or structured audit findings with exact file paths.
2. **Verification Summary**: Commands or checks executed, outcomes, and any remaining limitations.

## Caller verification checklist

Before accepting the output, the calling agent must check:
- [ ] Deliverables follow all safety constraints and limitations defined in `skills/ai-agent-architecture/SKILL.md`.
- [ ] Any generated commands or code avoid hardcoded secrets or destructive defaults.
- [ ] Verification evidence matches the current workspace state.
