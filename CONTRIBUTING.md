# Contributing

1. Read [AGENTS.md](AGENTS.md), [the intake policy](docs/skill-intake-policy.md), and [the skill specification](spec/SKILL_SPEC.md).
2. Keep one skill per directory under `skills/<slug>/` using clean, descriptive lowercase kebab-case (`<domain>-<capability>`, no numeric prefixes or tool-brand suffixes like `*-claude-skill`).
3. Include `SKILL.md`, complete `metadata.json`, `USE_INSTRUCTIONS.md`, attribution, and license evidence.
4. Do not copy third-party content until origin, quality, security, and redistribution rights are verified.
5. Run validation, security checks, and index generation before opening a pull request:

```bash
python scripts/validate-skills.py
python scripts/test_security_patterns.py
python scripts/security_scan.py skills
python scripts/build-index.py
```

Keep pull requests focused and explain whether content is original, adapted, or an external reference only. Include the required intake checklist results for every imported skill.
