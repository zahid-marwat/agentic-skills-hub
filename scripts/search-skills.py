"""Search the generated skill index using only the Python standard library."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "skills-index.json"


def main() -> int:
    parser = argparse.ArgumentParser(description="Search agentic skills.")
    parser.add_argument("query", nargs="*", help="Text to find in name, display name, description, category, or tags.")
    parser.add_argument("--category", help="Only show skills in this category.")
    parser.add_argument("--tag", help="Only show skills with this tag.")
    parser.add_argument("--framework", help="Only show skills targeting this framework or agent.")
    args = parser.parse_args()

    records = json.loads(INDEX.read_text(encoding="utf-8"))
    terms = [term.lower() for term in args.query]
    matches = []
    for record in records:
        haystack = " ".join(
            [
                record["name"],
                record.get("display_name", ""),
                record["description"],
                record["category"],
                *record["tags"],
            ]
        ).lower()
        if terms and not all(term in haystack for term in terms):
            continue
        if args.category and args.category.lower() not in record["category"].lower():
            continue
        if args.tag and args.tag.lower() not in [tag.lower() for tag in record["tags"]]:
            continue
        if args.framework:
            fw = args.framework.lower()
            agents = [a.lower() for a in record.get("supported_agents", [])]
            if fw not in record.get("framework", "").lower() and not any(fw in a for a in agents):
                continue
        matches.append(record)

    if not matches:
        print("No matching skills found.")
        return 1
    for record in matches:
        title = record.get("display_name") or record["name"]
        print(f"{title} ({record['name']}) [{record['category']}]")
        print(f"  {record['description']}")
        print(f"  {record['path']}/SKILL.md  (Guide: {record['path']}/USE_INSTRUCTIONS.md)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
