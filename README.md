<div align="center">

# Agentic Skills Hub

### Curated, attribution-verified, and security-scanned skills for AI coding agents

[![Validation](https://github.com/zahid-marwat/agentic-skills-hub/actions/workflows/validate.yml/badge.svg)](https://github.com/zahid-marwat/agentic-skills-hub/actions/workflows/validate.yml)
[![Security Scan](https://github.com/zahid-marwat/agentic-skills-hub/actions/workflows/security-scan.yml/badge.svg)](https://github.com/zahid-marwat/agentic-skills-hub/actions/workflows/security-scan.yml)
![Skills](https://img.shields.io/badge/skills-58-6366f1?style=flat-square)
![Categories](https://img.shields.io/badge/categories-10-0ea5e9?style=flat-square)
![Collections](https://img.shields.io/badge/collections-7-14b8a6?style=flat-square)
![Security Reviewed](https://img.shields.io/badge/security--reviewed-58-10b981?style=flat-square)
[![License: MIT](https://img.shields.io/badge/license-MIT-f59e0b?style=flat-square)](LICENSE)

**[Catalog](CATALOG.md) · [Categories](categories/README.md) · [Workflow Collections](industries/README.md) · [Skill Spec](spec/SKILL_SPEC.md) · [Verification](verification/README.md) · [Contributing](CONTRIBUTING.md)**

*58 approved skills · 10 categories · 7 workflow collections · Every skill includes `SKILL.md`, `metadata.json`, and `USE_INSTRUCTIONS.md`*

</div>

---

## What is this?

**Agentic Skills Hub** is an open, curated library of reusable, production-ready skills for AI coding agents and orchestrators (Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot, and OpenClaw).

Unlike unverified prompt dumps, every skill in this hub:
- Lives in a clean, standardized `skills/<slug>/` directory using descriptive `<domain>-<capability>` naming (see [Skill Specification](spec/SKILL_SPEC.md)).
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
python scripts/search-skills.py --category "AI, Agents & Context Engineering"
python scripts/search-skills.py --tag security
python scripts/search-skills.py --framework Codex

# Install a skill into your agent's discovery path
cp -R skills/adversarial-code-audit ~/.agent-skills/adversarial-code-audit
```

For multi-agent delegation, pass the skill's `USE_INSTRUCTIONS.md` alongside `SKILL.md` to your orchestrator or subagent runner. See [Installing Skills](docs/installing-skills.md) for platform notes.

---

## Featured Skill

**[Adversarial Code Audit (Gauntlet)](skills/adversarial-code-audit/)** — Evidence-driven adversarial review and bounded root-cause repair of code, designs, APIs, infrastructure, and agent workflows, complete with 8 domain lenses, templates, and a standard-library Python SQLite ledger.

---

## Workflow & Industry Collections

Curated cross-cutting skill bundles built from [`scripts/industry-collections.json`](scripts/industry-collections.json):

| | Collection | Picks | Summary |
|---|---|:---:|---|
| 🧠 | [**AI Agents & Context Engineering**](industries/ai-agents-and-context-engineering.md) | 9 | Context budgets, degradation mitigation, multi-agent topologies, tool schemas, memory stores, RAG, and agent evaluation. |
| ✅ | [**Code Review, Adversarial Audit & Testing**](industries/code-review-and-qa.md) | 11 | Skeptical diff reviews, adversarial audits, multi-lens passes, simplification, bug hunting, and browser QA verification. |
| 🗄️ | [**Backend, APIs & Database Engineering**](industries/backend-and-data-engineering.md) | 8 | GraphQL API design, Postgres tuning, Neon serverless, Drizzle migration conflicts, Redis caching, rate limiting, and secure uploads. |
| ☁️ | [**DevOps, Cloud, SRE & Diagnostics**](industries/devops-cloud-and-sre.md) | 11 | DevContainers, GitHub Actions CI/CD, Docker Compose, Kubernetes, ArgoCD GitOps, Prometheus/Grafana, incidents, and runbooks. |
| 🎨 | [**Frontend Craft, Performance & Accessibility**](industries/frontend-design-systems.md) | 9 | Anti-AI-slop design floors, UI critiques, design systems, Core Web Vitals, motion performance, and WCAG accessibility. |
| 🛡️ | [**Security Engineering & Threat Modeling**](industries/security-and-compliance-ops.md) | 4 | Trust-boundary secure coding, SAST scanning, dependency CVE auditing, and STRIDE threat modeling. |
| 🤖 | [**Autonomous Workflows, Specs & Learning**](industries/autonomous-agent-workflows.md) | 6 | Autonomous session orchestration, ticket-queue loops, five-element specs, progressive docs disclosure, storytelling, and review triage. |

See [industries/README.md](industries/README.md) for the full collections index.

---

## Categories

| | Category | Skills | Description |
|---|---|:---:|---|
| 🧠 | [**AI, Agents & Context Engineering**](categories/ai-agents-context-engineering/) | **9** | Context window engineering, multi-agent orchestration, tool design, memory systems, and RAG. |
| 🎨 | [**Frontend & UI Design**](categories/frontend-ui-design/) | **9** | Anti-AI-slop design floors, design systems, UI critiques, motion performance, and accessibility. |
| ✅ | [**Code Quality & Review**](categories/code-quality-review/) | **7** | Skeptical diff reviews, adversarial audits, multi-lens checks, simplification, and pre-landing gates. |
| 🗄️ | [**Backend, APIs & Databases**](categories/backend-apis-databases/) | **7** | API design, rate limiting, PostgreSQL, Redis, Drizzle migrations, and secure object storage. |
| ☁️ | [**DevOps, Cloud & Infrastructure**](categories/devops-cloud-infrastructure/) | **6** | Docker Compose, Kubernetes, ArgoCD GitOps, GitHub Actions CI/CD, DevContainers, and monitoring. |
| 📄 | [**Templates & Workflows**](categories/templates-workflows/) | **6** | Autonomous session orchestration, scoping specs, progressive disclosure, and triage workflows. |
| 🧪 | [**Testing & Quality Assurance**](categories/testing-quality-assurance/) | **4** | DevTools browser verification, Playwright QA automation, bug hunting, and pre-release checks. |
| 🛡️ | [**Security & Verification**](categories/security-verification/) | **4** | Trust-boundary secure coding, SAST, dependency scanning, and STRIDE threat modeling. |
| 📋 | [**Runbooks & Diagnostics**](categories/runbooks-diagnostics/) | **3** | Deterministic debugging playbooks, incident response, and operational runbooks. |
| 🛠️ | [**Developer Tools**](categories/developer-tools/) | **3** | Git worktree hygiene, conventional commits, and framework architecture patterns. |

---

## Highlighted Skills

| Skill | Category | What it helps with | Guide |
|---|---|---|---|
| [Context Fundamentals](skills/context-fundamentals/) | AI, Agents & Context Engineering | Design and audit agent context architecture to prevent context bloat | [Use](skills/context-fundamentals/USE_INSTRUCTIONS.md) |
| [Multi-Agent Patterns](skills/multi-agent-patterns/) | AI, Agents & Context Engineering | Supervisor, swarm, and isolated-context subagent handoff patterns | [Use](skills/multi-agent-patterns/USE_INSTRUCTIONS.md) |
| [Adversarial Code Audit](skills/adversarial-code-audit/) | Code Quality & Review | Red-team adversarial review and bounded root-cause repair with SQLite ledger | [Use](skills/adversarial-code-audit/USE_INSTRUCTIONS.md) |
| [Drizzle Migration Conflicts](skills/drizzle-migration-conflicts/) | Backend, APIs & Databases | Read-only structural migration validation and journal conflict resolution | [Use](skills/drizzle-migration-conflicts/USE_INSTRUCTIONS.md) |
| [Kubernetes Operations](skills/kubernetes-operations/) | DevOps, Cloud & Infrastructure | Deployment health, probes, autoscaling, and safe rollout strategies | [Use](skills/kubernetes-operations/USE_INSTRUCTIONS.md) |
| [DevTools Browser Testing](skills/devtools-browser-testing/) | Testing & Quality Assurance | Live browser verification via Chrome DevTools checks and viewport audits | [Use](skills/devtools-browser-testing/USE_INSTRUCTIONS.md) |
| [STRIDE Threat Modeling](skills/stride-threat-modeling/) | Security & Verification | Structured STRIDE threat modeling across trust boundaries and data flows | [Use](skills/stride-threat-modeling/USE_INSTRUCTIONS.md) |
| [Anti-Slop Web Design](skills/anti-slop-web-design/) | Frontend & UI Design | Anti-AI-slop design system with 50 themes and mechanical `sloplint.mjs` linter | [Use](skills/anti-slop-web-design/USE_INSTRUCTIONS.md) |
| [Incident Response Management](skills/incident-response-management/) | Runbooks & Diagnostics | Severity triage, mitigation coordination, and blameless postmortems | [Use](skills/incident-response-management/USE_INSTRUCTIONS.md) |
| [Git Worktree Cleanup](skills/git-worktree-cleanup/) | Developer Tools | Safe scan-confirm-execute cleanup of Git worktrees tied to closed issues | [Use](skills/git-worktree-cleanup/USE_INSTRUCTIONS.md) |

Browse all **58 approved skills** in **[CATALOG.md](CATALOG.md)** or **[SKILLS_INDEX.md](SKILLS_INDEX.md)**.

---

## Skill Anatomy & Naming Conventions

Every skill lives in `skills/<slug>/` using clean, descriptive `<domain>-<capability>` lowercase kebab-case (no numeric prefixes, duplicated words, or tool-brand suffixes):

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
