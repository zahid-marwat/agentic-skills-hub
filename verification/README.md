# Trust & Verification

Every skill admitted to **Agentic Skills Hub** must pass provenance verification, quality/duplicate review, security inspection, and automated schema validation before entering `skills/`.

## Trust Tiers

```text
📋 listed             Passed provenance, license, quality, and schema checks
     ↓
🛡️ security_reviewed  Cleared by patterns.json scanner + manual script inspection
```

### 📋 Published (`listed`)

- Backed by a verified upstream repository, package, or first-party authorship.
- License and redistribution permissions confirmed in `metadata.json`.
- Valid `SKILL.md`, `metadata.json`, and `USE_INSTRUCTIONS.md`.
- Actionable instructions beyond generic prompting and non-duplicate vs. existing skills.

### 🛡️ Security Reviewed (`security_reviewed`)

All `listed` requirements, plus:
- Passed `python scripts/test_security_patterns.py` (79 pattern rules in [`patterns.json`](patterns.json)).
- Passed `python scripts/security_scan.py skills`.
- All bundled scripts (`scripts/`) manually inspected for zero untrusted remote downloads, credential harvesting, exfiltration, or destructive defaults.

## Automated Checks

```bash
python scripts/validate-skills.py
python scripts/test_security_patterns.py
python scripts/security_scan.py skills
```

## More Information

- [Verification Criteria](CRITERIA.md) — detailed admission and security checklist
- [Security Patterns](SECURITY_PATTERNS.md) — pattern categories checked during automated scanning
- [Intake Policy](../docs/skill-intake-policy.md) — mandatory external skill intake workflow
