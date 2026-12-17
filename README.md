<div align="center">

# Agentic Skills Hub

### Curated, attribution-verified, and security-scanned skills for AI coding agents

[![Validation](https://github.com/zahid-marwat/agentic-skills-hub/actions/workflows/validate.yml/badge.svg)](https://github.com/zahid-marwat/agentic-skills-hub/actions/workflows/validate.yml)
[![Security Scan](https://github.com/zahid-marwat/agentic-skills-hub/actions/workflows/security-scan.yml/badge.svg)](https://github.com/zahid-marwat/agentic-skills-hub/actions/workflows/security-scan.yml)
![Skills](https://img.shields.io/badge/skills-19-6366f1?style=flat-square)
![Categories](https://img.shields.io/badge/categories-6-0ea5e9?style=flat-square)
![Collections](https://img.shields.io/badge/collections-5-14b8a6?style=flat-square)
![Security Reviewed](https://img.shields.io/badge/security--reviewed-19-10b981?style=flat-square)
[![License: MIT](https://img.shields.io/badge/license-MIT-f59e0b?style=flat-square)](LICENSE)

**[Catalog](CATALOG.md) · [Categories](categories/README.md) · [Workflow Collections](industries/README.md) · [Skill Spec](spec/SKILL_SPEC.md) · [Verification](verification/README.md) · [Contributing](CONTRIBUTING.md)**

*19 approved skills · 6 categories · 5 workflow collections · Every skill includes `SKILL.md`, `metadata.json`, and `USE_INSTRUCTIONS.md`*

</div>

---

## What is this?

**Agentic Skills Hub** is an open, curated library of reusable, production-ready skills for AI coding agents and orchestrators (Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot, and OpenClaw).

Unlike unverified prompt dumps, every skill in this hub:
- Lives in a portable `skills/<slug>/` directory following the [Agent Skill Specification](spec/SKILL_SPEC.md).
- Includes a dedicated **`USE_INSTRUCTIONS.md`** telling other agents or conversations exact triggers, required inputs, subagent prompt templates, and caller verification checklists.
- Carries verifiable provenance and license evidence in **`metadata.json`** (see [Intake Policy](docs/skill-intake-policy.md)).
- Passes automated schema validation and regex-based security pattern scanning ([`verification/`](verification/README.md)).

---

## Quick Start

```bash
# Clone the hub and search skills locally
git clone https://github.com/zahid-marwat/agentic-skills-hub.git
cd agentic-skills-hub

# Search by keyword, category, tag, or framework
python scripts/search-skills.py review
python scripts/search-skills.py --category "Frontend & UI Design"
python scripts/search-skills.py --tag security
python scripts/search-skills.py --framework Codex

# Install a skill into your agent's discovery path
cp -R skills/gauntlet ~/.agent-skills/gauntlet
```

For multi-agent delegation, pass the skill's `USE_INSTRUCTIONS.md` alongside `SKILL.md` to your orchestrator or subagent runner. See [Installing Skills](docs/installing-skills.md) for platform notes.

---

## Featured Skill

**[Gauntlet](skills/gauntlet/)** — Evidence-driven adversarial review and bounded root-cause repair of code, designs, APIs, infrastructure, and agent workflows, complete with 8 domain lenses, templates, and a standard-library Python SQLite ledger.

---

## Workflow & Industry Collections

Curated cross-cutting skill bundles built from [`scripts/industry-collections.json`](scripts/industry-collections.json):

| | Collection | Picks | Summary |
|---|---|:---:|---|
| ✅ | [**Code Review, Adversarial Audit & QA**](industries/code-review-and-qa.md) | 5 | Skeptical diff reviews, multi-lens audits, red-team falsification, pre-landing checks, and self-push verification gates. |
| 🎨 | [**Frontend Craft, Design Systems & Accessibility**](industries/frontend-design-systems.md) | 4 | Anti-AI-slop design floors, curated visual themes, design intelligence catalogs, UI critiques, and React WCAG accessibility. |
| 🤖 | [**Autonomous Agents & Spec-Driven Engineering**](industries/autonomous-agent-workflows.md) | 4 | Multi-phase autonomous session loops, ticket-queue verification, five-element scoping specs, and progressive context optimization. |
| 🛡️ | [**Security Hygiene, Diagnostics & Developer Ops**](industries/security-ops-and-diagnostics.md) | 4 | Trust-boundary secure coding, deterministic debugging, safe Git worktree cleanup, and multi-tenant architecture patterns. |
| 📚 | [**Technical Learning & Product Feedback Triage**](industries/knowledge-and-triage.md) | 2 | Source-grounded pedagogy for dense technical material and structured P0-P3 triage of public customer review data. |

See [industries/README.md](industries/README.md) for the full collections index.

---

## Categories

| | Category | Skills | Description |
|---|---|:---:|---|
| ✅ | [**Code Quality & Review**](categories/code-quality-review/) | **5** | Skeptical diff reviews, adversarial audits, multi-lens checks, and pre-landing gates. |
| 📄 | [**Templates & Workflows**](categories/templates-workflows/) | **6** | Autonomous session orchestration, scoping specs, progressive disclosure, and triage workflows. |
| 🎨 | [**Frontend & UI Design**](categories/frontend-ui-design/) | **4** | Anti-AI-slop design floors, design intelligence catalogs, UI critiques, and React accessibility. |
| 🛠️ | [**Developer Tools**](categories/developer-tools/) | **2** | Git worktree hygiene, framework architecture patterns, and developer workflow helpers. |
| 📋 | [**Runbooks & Diagnostics**](categories/runbooks-diagnostics/) | **1** | Deterministic debugging playbooks, root-cause isolation, and diagnostic checklists. |
| 🛡️ | [**Security & Verification**](categories/security-verification/) | **1** | Trust-boundary secure coding, defensive validation, and verification gates. |

---

## Recently Added & Featured Skills

| Skill | Category | What it helps with | Guide |
|---|---|---|--- |
| [Gauntlet](skills/gauntlet/) | Code Quality & Review | Adversarial review and bounded root-cause repair with 8 domain lenses and SQLite ledger | [Use](skills/gauntlet/USE_INSTRUCTIONS.md) |
| [Multi-Lens Review](skills/multi-lens-review/) | Code Quality & Review | Three-pass PR review (correctness, security, test coverage) with deduplication | [Use](skills/multi-lens-review/USE_INSTRUCTIONS.md) |
| [Pre-Landing Self-Review](skills/pre-landing-review/) | Code Quality & Review | Pre-commit checklist for edge cases, error paths, tests, and smoke checks | [Use](skills/pre-landing-review/USE_INSTRUCTIONS.md) |
| [Self-Push](skills/self-push/) | Code Quality & Review | Lazy-check quality gate forcing root-cause verification before submission | [Use](skills/self-push/USE_INSTRUCTIONS.md) |
| [Autonomous Session Workflow](skills/autonomous-session-workflow/) | Templates & Workflows | 5-phase repeatable structure for unattended autonomous agent runs | [Use](skills/autonomous-session-workflow/USE_INSTRUCTIONS.md) |
| [Five-Element Spec](skills/five-element-spec/) | Templates & Workflows | Scope vague issues into testable acceptance criteria before coding | [Use](skills/five-element-spec/USE_INSTRUCTIONS.md) |
| [Progressive Disclosure](skills/progressive-disclosure/) | Templates & Workflows | Split bloated docs into slim indexes + detail directories (40-60% token savings) | [Use](skills/progressive-disclosure/USE_INSTRUCTIONS.md) |
| [Ralph Loop](skills/ralph-loop/) | Templates & Workflows | Self-verifying ticket-queue agent loop with external verification gates | [Use](skills/ralph-loop/USE_INSTRUCTIONS.md) |
| [Clean Closed Issue Worktrees](skills/clean-closed-issue-worktrees/) | Developer Tools | Safe scan-confirm-execute cleanup of Git worktrees tied to closed issues | [Use](skills/clean-closed-issue-worktrees/USE_INSTRUCTIONS.md) |
| [Hallmark](skills/hallmark/) | Frontend & UI Design | Anti-AI-slop design system with 50 themes and mechanical `sloplint.mjs` linter | [Use](skills/hallmark/USE_INSTRUCTIONS.md) |

Browse all **19 approved skills** in **[CATALOG.md](CATALOG.md)** or **[SKILLS_INDEX.md](SKILLS_INDEX.md)**.

---

## Skill Anatomy

Every skill lives in `skills/<slug>/`:

```text
skills/<slug>/
  SKILL.md               # Core instructions, workflow, and constraints
  metadata.json          # Provenance, license, category, tags, and admission status
  USE_INSTRUCTIONS.md    # Cross-agent & cross-conversation delegation guide
  references/            # Optional on-demand checklists and reference docs
  scripts/               # Optional verified standard-library helpers
```

---

## Machine-Readable Agent Endpoints

Generated deterministically by `python scripts/build-index.py`:

| File | Purpose |
|---|---|
| [`skills.json`](skills.json) | Canonical catalog JSON with summary counts and full metadata |
| [`skills-index.json`](skills-index.json) | Flat JSON array for CLI search and scripts |
| [`codex.json`](codex.json) | Codex-oriented discovery manifest |
| [`openclaw.json`](openclaw.json) | OpenClaw-oriented discovery manifest |
| [`llms.txt`](llms.txt) | Concise LLM-readable repository overview |

---

## Repository Structure

```text
skills/          Canonical flat skill packages (skills/<slug>/)
categories/      Generated category indexes (categories/<category>/README.md)
industries/      Generated cross-cutting workflow collections
verification/    Security criteria, patterns.json, and regression fixtures
spec/            Canonical Agent Skill Specification (spec/SKILL_SPEC.md)
sources/         External ecosystem provenance and pending review records
scripts/         Validation, security scanning, search, and index generators
templates/       Starter templates for new skills and agents
docs/            Intake policy, installation, and contributor guides
agents/          Reusable agent personas and orchestration workflows
instructions/    Shared repository conventions
```

---

## Trust & Intake Governance

| Tier | Meaning |
|---|---|
| 📋 **Listed** (`listed`) | Provenance, license, and schema validated under [`AGENTS.md`](AGENTS.md) |
| 🛡️ **Security Reviewed** (`security_reviewed`) | Cleared by [`scripts/security_scan.py`](scripts/security_scan.py) + manual script audit |

External skills are **never** blindly copied. Every external import requires license verification, duplicate checking, and security review before admission (see [`docs/skill-intake-policy.md`](docs/skill-intake-policy.md)). Unverified catalogs or stubs remain referenced in [`sources/`](sources/README.md).

---

## Submit a Skill & Local Checks

1. Copy [`templates/skill/`](templates/skill/) to `skills/<slug>/`.
2. Author `SKILL.md`, `USE_INSTRUCTIONS.md`, and complete `metadata.json`.
3. Run all repository checks locally before opening a PR:

```bash
python scripts/validate-skills.py
python scripts/test_security_patterns.py
python scripts/security_scan.py skills
python scripts/build-index.py
```

## Licensing & Attribution

Repository-authored skills are MIT licensed unless noted otherwise inside their directory. Third-party skills preserve their original copyright notices, `LICENSE` files, and commit provenance in `metadata.json`. See [`docs/source-attribution.md`](docs/source-attribution.md) and [`SECURITY.md`](SECURITY.md).
