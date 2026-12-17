# Using the concept-to-story skill

This document instructs agents, orchestrators, and subagents on how to delegate to or invoke the `concept-to-story` skill across agent conversations.

## When to delegate to this skill

Delegate to this skill when:
- Turning dense sections from user-supplied textbooks, papers, or lecture PDFs into memorable guided lessons.

Do **not** use this skill for:
- Generating ungrounded summaries without reading the user-supplied source passage.

## Required context to pass

The calling agent must provide:
1. User-supplied source document (PDF, paper, or passage) and target section/chapter.
2. Learner background level.

## Invocation methods

### Method 1: Subagent delegation (multi-agent workflow)

When launching a subagent (via `invoke_subagent` or task runner):

```json
{
  "role": "Technical Concept Tutor",
  "prompt": "You are a specialist executing skills/concept-to-story/SKILL.md.\n\nContext:\n<insert required context>\n\nInstructions:\nRead the actual source passage first, record exact section/page locators, craft one fictional story grounded in `references/story-design.md` and `assets/lesson-template.md`, explicitly note where the analogy breaks, and ask one unanswered recall question."
}
```

### Method 2: Conversation prompt injection

If activating within a single conversation:

```text
Activate the concept-to-story skill (skills/concept-to-story/SKILL.md).
Read the actual source passage first, record exact section/page locators, craft one fictional story grounded in `references/story-design.md` and `assets/lesson-template.md`, explicitly note where the analogy breaks, and ask one unanswered recall question.
```

## Expected output format

The delegated agent must return:
1. Source-grounded lesson formatted from `assets/lesson-template.md` with citations, analogy boundaries, visual anchor, and one recall question.

## Caller verification checklist

Before accepting the output, the calling agent must check:
- [ ] Every factual claim cites a verified section or page locator in the provided source.
- [ ] Analogy boundaries are explicitly stated.
