"""Validate skill layout, frontmatter, metadata, delegation guide, and internal links."""

from __future__ import annotations

import json
import re
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
SKILLS_DIR = ROOT / "skills"
NAME_PATTERN = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REQUIRED_FIELDS = {
    "name",
    "description",
    "category",
    "tags",
    "source_repository",
    "original_path",
    "author",
    "license",
    "source_commit",
    "date_added",
    "last_verified",
    "adapted",
    "supported_agents",
    "admission_status",
}


def validate_frontmatter_and_heading(skill_file: Path) -> list[str]:
    """Verify SKILL.md starts with YAML frontmatter and contains an H1 heading."""
    errors: list[str] = []
    lines = skill_file.read_text(encoding="utf-8").splitlines()
    rel = skill_file.relative_to(ROOT)
    if not lines or lines[0].strip() != "---":
        return [f"{rel}: SKILL.md must start with '---' frontmatter delimiter"]
    end_idx = None
    for idx, line in enumerate(lines[1:], 1):
        if line.strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return [f"{rel}: SKILL.md missing closing '---' frontmatter delimiter"]
    frontmatter = "\n".join(lines[1:end_idx])
    for key in ("name", "description"):
        if not re.search(rf"^{key}\s*:", frontmatter, re.MULTILINE):
            errors.append(f"{rel}: frontmatter missing required '{key}' field")
    body = "\n".join(lines[end_idx + 1 :])
    if not re.search(r"^#\s+\S+", body, re.MULTILINE):
        errors.append(f"{rel}: body missing H1 heading")
    return errors


def validate_links(markdown_path: Path) -> list[str]:
    """Check relative markdown links while skipping fenced code blocks."""
    errors = []
    in_fence = False
    fence_marker = ""
    for line_number, line in enumerate(markdown_path.read_text(encoding="utf-8").splitlines(), 1):
        stripped = line.lstrip()
        if stripped.startswith(("```", "~~~")):
            marker = stripped[:3]
            if not in_fence:
                in_fence = True
                fence_marker = marker
            elif marker == fence_marker:
                in_fence = False
                fence_marker = ""
            continue
        if in_fence:
            continue
        for target in re.findall(r"\]\(([^)#]+)(?:#[^)]+)?\)", line):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (markdown_path.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"{markdown_path.relative_to(ROOT)}:{line_number}: broken link {target}")
    return errors


def main() -> int:
    errors: list[str] = []
    identifiers: set[str] = set()
    for skill_dir in sorted(path for path in SKILLS_DIR.iterdir() if path.is_dir()):
        skill_file = skill_dir / "SKILL.md"
        metadata_file = skill_dir / "metadata.json"
        use_file = skill_dir / "USE_INSTRUCTIONS.md"
        if not skill_file.exists() or not metadata_file.exists():
            errors.append(f"{skill_dir.relative_to(ROOT)}: requires SKILL.md and metadata.json")
            continue
        if not use_file.exists():
            errors.append(f"{skill_dir.relative_to(ROOT)}: requires USE_INSTRUCTIONS.md")
        try:
            metadata = json.loads(metadata_file.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{metadata_file.relative_to(ROOT)}: invalid JSON: {exc}")
            continue
        missing = REQUIRED_FIELDS - metadata.keys()
        if missing:
            errors.append(f"{metadata_file.relative_to(ROOT)}: missing fields {sorted(missing)}")
        name = metadata.get("name", "")
        if not isinstance(name, str) or not NAME_PATTERN.fullmatch(name):
            errors.append(f"{metadata_file.relative_to(ROOT)}: name must be lowercase kebab-case")
        if name in identifiers:
            errors.append(f"{metadata_file.relative_to(ROOT)}: duplicate skill identifier {name}")
        identifiers.add(name)
        if name != skill_dir.name:
            errors.append(f"{metadata_file.relative_to(ROOT)}: name does not match directory")
        if not isinstance(metadata.get("tags"), list) or not all(isinstance(tag, str) for tag in metadata.get("tags", [])):
            errors.append(f"{metadata_file.relative_to(ROOT)}: tags must be a list of strings")
        repository = metadata.get("source_repository", "")
        if not isinstance(repository, str) or urlparse(repository).scheme not in {"http", "https"}:
            errors.append(f"{metadata_file.relative_to(ROOT)}: source_repository must be an HTTP(S) URL")
        if not metadata.get("license"):
            errors.append(f"{metadata_file.relative_to(ROOT)}: license is required")
        if metadata.get("admission_status") not in {"Approved", "Under Review", "Rejected"}:
            errors.append(
                f"{metadata_file.relative_to(ROOT)}: admission_status must be "
                "Approved, Under Review, or Rejected"
            )
        if metadata.get("admission_status") != "Approved":
            errors.append(
                f"{metadata_file.relative_to(ROOT)}: only Approved skills may be included"
            )
        errors.extend(validate_frontmatter_and_heading(skill_file))
        errors.extend(validate_links(skill_file))
        if use_file.exists():
            errors.extend(validate_links(use_file))

    if errors:
        print("\n".join(f"ERROR: {error}" for error in errors))
        return 1
    print(f"Validated {len(identifiers)} skills successfully.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
