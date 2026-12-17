# Using the git-commit-conventions skill

This document instructs agents, orchestrators, and subagents on how to delegate to or invoke the `git-commit-conventions` skill across agent conversations.

## When to delegate to this skill

Delegate to this skill when:
- Stage focused changes and craft clean, conventional commit messages that capture intent and scope.
- A workflow requires specialized `developer tools` guidance covered by `git-commit-conventions`.

Do **not** use this skill for:
- Tasks unrelated to `git, commits, conventional-commits`.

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
  "role": "Git Workflow Specialist",
  "prompt": "You are a specialist executing skills/git-commit-conventions/SKILL.md.\n\nTarget Scope:\n<insert files or scope>\n\nInstructions:\nStage focused changes and craft clean, conventional commit messages that capture intent and scope. Follow all rules and constraints in skills/git-commit-conventions/SKILL.md and return actionable findings or verified changes."
}
```

### Method 2: Conversation prompt injection

If activating within a single conversation:

```text
Activate the git-commit-conventions skill (skills/git-commit-conventions/SKILL.md).
Stage focused changes and craft clean, conventional commit messages that capture intent and scope.
```

## Expected output format

The delegated agent must return:
1. **Summary & Artifacts**: Implemented changes, configurations, or structured audit findings with exact file paths.
2. **Verification Summary**: Commands or checks executed, outcomes, and any remaining limitations.

## Caller verification checklist

Before accepting the output, the calling agent must check:
- [ ] Deliverables follow all safety constraints and limitations defined in `skills/git-commit-conventions/SKILL.md`.
- [ ] Any generated commands or code avoid hardcoded secrets or destructive defaults.
- [ ] Verification evidence matches the current workspace state.
