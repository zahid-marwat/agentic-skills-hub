# Using the laravel-multi-tenancy skill

This document instructs agents, orchestrators, and subagents on how to delegate to or invoke the `laravel-multi-tenancy` skill across agent conversations.

## When to delegate to this skill

Delegate to this skill when:
- Designing or debugging multi-tenant Laravel SaaS apps using `stancl/tenancy` v3.
- Configuring tenant identification middleware, DB/cache/queue bootstrappers, or tenant-scoped tests.

Do **not** use this skill for:
- Non-Laravel or single-tenant PHP projects.

## Required context to pass

The calling agent must provide:
1. Laravel version, `stancl/tenancy` version, and isolation model (multi-DB vs single-DB).
2. Target models, routes, jobs, or migrations.

## Invocation methods

### Method 1: Subagent delegation (multi-agent workflow)

When launching a subagent (via `invoke_subagent` or task runner):

```json
{
  "role": "Laravel Tenancy Specialist",
  "prompt": "You are a specialist executing skills/laravel-multi-tenancy/SKILL.md.\n\nContext:\n<insert required context>\n\nInstructions:\nConsult `skills/laravel-multi-tenancy/SKILL.md` and `references/production-patterns.md`, implement tenant-safe models, bootstrappers, and queued job handling (avoiding `SerializesModels` leaks), and provide isolated test cases."
}
```

### Method 2: Conversation prompt injection

If activating within a single conversation:

```text
Activate the laravel-multi-tenancy skill (skills/laravel-multi-tenancy/SKILL.md).
Consult `skills/laravel-multi-tenancy/SKILL.md` and `references/production-patterns.md`, implement tenant-safe models, bootstrappers, and queued job handling (avoiding `SerializesModels` leaks), and provide isolated test cases.
```

## Expected output format

The delegated agent must return:
1. Tenant-safe Laravel implementation and configuration changes.
2. Verification notes covering queue isolation and bootstrapper cleanup.

## Caller verification checklist

Before accepting the output, the calling agent must check:
- [ ] Queued jobs pass scalar IDs rather than tenant-scoped models via `SerializesModels`.
- [ ] Unique validation rules and indexes are properly tenant-scoped.
