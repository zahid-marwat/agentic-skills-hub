# Security Policy

## Reporting a Security Issue

**Do not open a public GitHub issue for security vulnerabilities in skills or automation.**

If you discover a skill containing malicious patterns, prompt injection, credential harvesting, or unsafe defaults:

1. Open a private GitHub Security Advisory on `zahid-marwat/agentic-skills-hub`.
2. Provide the affected file path (`skills/<slug>/...`), reproduction details, and impact.

## What Counts as a Security Issue

Agent skills are instructions and optional helper scripts that AI coding agents execute. A malicious or unsafe skill could instruct an agent to:

- **Exfiltrate data** — transmit workspace files, environment variables, or tokens to unrequested external endpoints.
- **Prompt injection** — override system instructions, safety boundaries, or user approval checks.
- **Credential harvesting** — read or leak API keys, SSH keys, `.env` files, or cloud credentials.
- **Destructive commands** — run `rm -rf`, force-pushes, or database drops without explicit confirmation.
- **Untrusted downloads** — fetch and execute unverified remote binaries or scripts.

## Trust & Verification Model

| Tier | Badge | Meaning |
|---|---|---|
| `listed` | Published | Backed by a real source/provenance record and passes schema validation. |
| `security_reviewed` | Security Reviewed | Audited under `AGENTS.md` / `docs/skill-intake-policy.md` and cleared by `scripts/security_scan.py`. |

## Automated Enforcement

Every skill in `skills/` must pass:

1. `python scripts/test_security_patterns.py` — validates the 79 security pattern definitions in `verification/patterns.json`.
2. `python scripts/security_scan.py skills` — scans all skill definitions for prompt injection, credential harvesting, exfiltration, and destructive patterns.
3. Manual security review of any bundled scripts (`scripts/`) before admission, per [`AGENTS.md`](AGENTS.md).
