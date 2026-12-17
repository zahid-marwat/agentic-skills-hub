# Using the agent-memory-systems skill

This document instructs agents, orchestrators, and subagents on how to delegate to or invoke the `agent-memory-systems` skill across agent conversations.

## When to delegate to this skill

Delegate to this skill when:
- Architect short-term working memory, episodic logs, semantic stores, and temporal knowledge graphs for agents.
- A workflow requires specialized `ai, agents & context engineering` guidance covered by `agent-memory-systems`.

Do **not** use this skill for:
- Tasks unrelated to `memory, knowledge-graph, retrieval`.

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
  "role": "Agent Memory Architect",
  "prompt": "You are a specialist executing skills/agent-memory-systems/SKILL.md.\n\nTarget Scope:\n<insert files or scope>\n\nInstructions:\nArchitect short-term working memory, episodic logs, semantic stores, and temporal knowledge graphs for agents. Follow all rules and constraints in skills/agent-memory-systems/SKILL.md and return actionable findings or verified changes."
}
```

### Method 2: Conversation prompt injection

If activating within a single conversation:

```text
Activate the agent-memory-systems skill (skills/agent-memory-systems/SKILL.md).
Architect short-term working memory, episodic logs, semantic stores, and temporal knowledge graphs for agents.
```

## Expected output format

The delegated agent must return:
1. **Summary & Artifacts**: Implemented changes, configurations, or structured audit findings with exact file paths.
2. **Verification Summary**: Commands or checks executed, outcomes, and any remaining limitations.

## Caller verification checklist

Before accepting the output, the calling agent must check:
- [ ] Deliverables follow all safety constraints and limitations defined in `skills/agent-memory-systems/SKILL.md`.
- [ ] Any generated commands or code avoid hardcoded secrets or destructive defaults.
- [ ] Verification evidence matches the current workspace state.
