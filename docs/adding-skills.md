# Adding skills

Copy the template:

```text
templates/skill/ -> skills/<slug>/
```

Write focused instructions in `SKILL.md`, delegation guidance in `USE_INSTRUCTIONS.md`, complete `metadata.json`, and include source notices for adapted content. Then run:

```bash
python scripts/validate-skills.py
python scripts/test_security_patterns.py
python scripts/security_scan.py skills
python scripts/build-index.py
```
