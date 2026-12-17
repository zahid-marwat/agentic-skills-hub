# Agents and workflows

This directory is reserved for reusable agent personas and multi-step orchestration workflows.

Keep an orchestration workflow here rather than inside `skills/` when it coordinates multiple skills or agents together rather than teaching one focused capability. When delegating to skills from an agent workflow, pass each skill's `skills/<slug>/USE_INSTRUCTIONS.md` alongside `skills/<slug>/SKILL.md` (see [spec/SKILL_SPEC.md](../spec/SKILL_SPEC.md)).
