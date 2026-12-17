# Using the clean-closed-issue-worktrees skill

This document instructs agents, orchestrators, and subagents on how to delegate to or invoke the `clean-closed-issue-worktrees` skill across agent conversations.

## When to delegate to this skill

Delegate to this skill when:
- Auditing stale Git worktrees in a multi-branch or multi-agent workspace.
- Cleaning up worktrees tied to closed GitHub/GitLab issues after explicit user confirmation.

Do **not** use this skill for:
- Unattended automatic deletion without user confirmation.

## Required context to pass

The calling agent must provide:
1. Target repository path and GitHub/GitLab repository URL.
2. Whether user has only requested scanning (Phase 1) or confirmed removal (Phase 2).

## Invocation methods

### Method 1: Subagent delegation (multi-agent workflow)

When launching a subagent (via `invoke_subagent` or task runner):

```json
{
  "role": "Git Worktree Auditor",
  "prompt": "You are a specialist executing skills/clean-closed-issue-worktrees/SKILL.md.\n\nContext:\n<insert required context>\n\nInstructions:\nRun Phase 1 read-only scan using `python skills/clean-closed-issue-worktrees/scripts/worktree_cleanup.py`, verify closed issue states via provider tools, classify confidence, and present exact removal proposals for user confirmation before Phase 2."
}
```

### Method 2: Conversation prompt injection

If activating within a single conversation:

```text
Activate the clean-closed-issue-worktrees skill (skills/clean-closed-issue-worktrees/SKILL.md).
Run Phase 1 read-only scan using `python skills/clean-closed-issue-worktrees/scripts/worktree_cleanup.py`, verify closed issue states via provider tools, classify confidence, and present exact removal proposals for user confirmation before Phase 2.
```

## Expected output format

The delegated agent must return:
1. Read-only audit table grouping worktrees into Recommended, Needs Review, and Active/Skip.
2. Execution report (only after explicit user confirmation in a follow-up turn).

## Caller verification checklist

Before accepting the output, the calling agent must check:
- [ ] No worktree, branch, or file was deleted during Phase 1 scan.
- [ ] Main worktree, dirty worktrees, and active agent worktrees were protected.
