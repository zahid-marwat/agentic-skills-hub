# Getting started

Clone the repository and inspect the generated catalog and indexes:

```bash
git clone https://github.com/zahid-marwat/agentic-skills-hub.git
cd agentic-skills-hub
python scripts/search-skills.py --category "Code Quality & Review"
```

Browse `CATALOG.md`, `categories/`, or `industries/` to find a skill. Open `skills/<slug>/SKILL.md` for direct usage, or `skills/<slug>/USE_INSTRUCTIONS.md` when delegating to the skill from another agent or conversation.

Regenerate all indexes after adding or changing metadata:

```bash
python scripts/build-index.py
```
