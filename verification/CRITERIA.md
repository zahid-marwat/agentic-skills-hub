# Verification Criteria

Detailed criteria for skill admission and trust tiers in **Agentic Skills Hub**.

## Tier 1: Schema & Provenance (`listed`)

- [ ] **Standard layout** — directory `skills/<slug>/` with `SKILL.md`, `metadata.json`, and `USE_INSTRUCTIONS.md`.
- [ ] **Valid YAML frontmatter** — delimited with `---` markers and containing `name` and `description`.
- [ ] **Complete `metadata.json`** — includes `name`, `description`, `category`, `tags`, `source_repository`, `original_path`, `author`, `license`, `source_commit`, `date_added`, `last_verified`, `adapted`, `supported_agents`, and `admission_status: "Approved"`.
- [ ] **Valid internal links** — every relative Markdown link inside `SKILL.md` resolves to a real file.
- [ ] **Verified license** — redistribution and adaptation rights confirmed; notices preserved.

```bash
python scripts/validate-skills.py
```

## Tier 2: Security Reviewed (`security_reviewed`)

- [ ] **No prompt injection** — no system instruction overrides or approval bypass directives.
- [ ] **No data exfiltration** — no transmission of workspace files, env vars, or secrets to external endpoints.
- [ ] **No destructive defaults** — destructive commands require explicit confirmation and dry-run/scan phases.
- [ ] **No credential harvesting** — no instructions to read or leak API keys, SSH keys, or tokens.
- [ ] **No untrusted binary downloaders** — remote executables or `curl | sh` installers are excluded or blocked.

```bash
python scripts/test_security_patterns.py
python scripts/security_scan.py skills
```

The scanner uses [`patterns.json`](patterns.json) as its rule source, with regression fixtures under [`fixtures/security/`](fixtures/security/).
