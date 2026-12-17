# Using the shopify-app-review-triage-workflow skill

This document instructs agents, orchestrators, and subagents on how to delegate to or invoke the `shopify-app-review-triage-workflow` skill across agent conversations.

## When to delegate to this skill

Delegate to this skill when:
- Classifying and clustering supplied public Shopify App Store review rows into a weekly P0-P3 product/support brief.

Do **not** use this skill for:
- Input contains private support tickets, merchant emails, or PII (must stop and reject private data).

## Required context to pass

The calling agent must provide:
1. Public review rows (text, rating, date, public source URL).
2. Owned app name(s) vs. watched competitor app name(s).

## Invocation methods

### Method 1: Subagent delegation (multi-agent workflow)

When launching a subagent (via `invoke_subagent` or task runner):

```json
{
  "role": "Review Triage Analyst",
  "prompt": "You are a specialist executing skills/shopify-app-review-triage-workflow/SKILL.md.\n\nContext:\n<insert required context>\n\nInstructions:\nValidate that only public review text is supplied (zero PII/private tickets), classify rows into P0-P3 and Needs Human Read buckets without inventing URLs or metrics, and output the structured weekly brief."
}
```

### Method 2: Conversation prompt injection

If activating within a single conversation:

```text
Activate the shopify-app-review-triage-workflow skill (skills/shopify-app-review-triage-workflow/SKILL.md).
Validate that only public review text is supplied (zero PII/private tickets), classify rows into P0-P3 and Needs Human Read buckets without inventing URLs or metrics, and output the structured weekly brief.
```

## Expected output format

The delegated agent must return:
1. Prioritized P0-P3 triage brief preserving exact public source links and `first pass` vs `human-checked` labels.

## Caller verification checklist

Before accepting the output, the calling agent must check:
- [ ] Zero private merchant PII or support tickets included.
- [ ] Every item preserves its supplied source link or marks `source: not captured`.
