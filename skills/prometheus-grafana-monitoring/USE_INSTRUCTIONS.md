# Using the prometheus-grafana-monitoring skill

This document instructs agents, orchestrators, and subagents on how to delegate to or invoke the `prometheus-grafana-monitoring` skill across agent conversations.

## When to delegate to this skill

Delegate to this skill when:
- Set up Prometheus scrape configs, PromQL alerts, recording rules, and Grafana dashboards.
- A workflow requires specialized `devops, cloud & infrastructure` guidance covered by `prometheus-grafana-monitoring`.

Do **not** use this skill for:
- Tasks unrelated to `prometheus, grafana, observability`.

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
  "role": "Observability Engineer",
  "prompt": "You are a specialist executing skills/prometheus-grafana-monitoring/SKILL.md.\n\nTarget Scope:\n<insert files or scope>\n\nInstructions:\nSet up Prometheus scrape configs, PromQL alerts, recording rules, and Grafana dashboards. Follow all rules and constraints in skills/prometheus-grafana-monitoring/SKILL.md and return actionable findings or verified changes."
}
```

### Method 2: Conversation prompt injection

If activating within a single conversation:

```text
Activate the prometheus-grafana-monitoring skill (skills/prometheus-grafana-monitoring/SKILL.md).
Set up Prometheus scrape configs, PromQL alerts, recording rules, and Grafana dashboards.
```

## Expected output format

The delegated agent must return:
1. **Summary & Artifacts**: Implemented changes, configurations, or structured audit findings with exact file paths.
2. **Verification Summary**: Commands or checks executed, outcomes, and any remaining limitations.

## Caller verification checklist

Before accepting the output, the calling agent must check:
- [ ] Deliverables follow all safety constraints and limitations defined in `skills/prometheus-grafana-monitoring/SKILL.md`.
- [ ] Any generated commands or code avoid hardcoded secrets or destructive defaults.
- [ ] Verification evidence matches the current workspace state.
