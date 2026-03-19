#!/usr/bin/env python3
"""
Sync Gemini Skills - Generate symlinks and index for Gemini CLI compatibility.

This script scans the entire repository for SKILL.md files and creates:
1. Symlinks in .gemini/skills/ directory
2. skills-index.json manifest for tooling

Usage:
    python scripts/sync-gemini-skills.py [--dry-run] [--verbose]
"""

import argparse
import json
import os
import sys
from pathlib import Path

# Domain mapping for categories based on top-level folder
DOMAIN_MAP = {
    "marketing-skill": "marketing",
    "engineering-team": "engineering",
    "engineering": "engineering-advanced",
    "product-team": "product",
    "c-level-advisor": "c-level",
    "project-management": "project-management",
    "ra-qm-team": "ra-qm",
    "business-growth": "business-growth",
    "finance": "finance",
}

# Explicit mappings for agents and commands from external local sources
# Format: {target_name: "relative/path/from/source_root"}
AGENT_MAP = {
    "pm.md": "agents/project-management/cs-project-manager.md",
    "engineer.md": "agents/engineering-team/cs-engineering-lead.md",
}

COMMAND_MAP = {"pm.md": "commands/prd.md", "engineer.md": "commands/tdd.md"}


def find_skills(source_root: Path, repo_root: Path) -> list[dict]:
    """
    Recursively find individual skills (folders with SKILL.md), agents, and commands.
    """
    items = []
    seen_names = set()

    # 1. Discover Individual Skills (any folder with SKILL.md)
    # Recursively scan source_root for directories containing SKILL.md
    for skill_md in source_root.rglob("SKILL.md"):
        # Avoid linking things inside .git, .gemini, etc.
        if "/." in str(skill_md):
            continue

        skill_dir = skill_md.parent
        skill_name = skill_dir.name

        # Category discovery based on the immediate parent folder name
        parent_folder = skill_dir.parent.name
        category = DOMAIN_MAP.get(parent_folder, "general")

        # Handle collisions
        if skill_name in seen_names:
            skill_name = f"{parent_folder}-{skill_name}"
        seen_names.add(skill_name)

        # Source relation: We are at .agents/skills/{skill_name}
        # Absolute source: skill_dir
        # Relative path from .agents/skills/ to skill_dir
        # Local base: {REPO_ROOT}/.agents/skills
        local_base = repo_root / ".agents" / "skills"
        try:
            # os.path.relpath is safer for cross-directory relatives
            source_rel = os.path.relpath(skill_dir, local_base)
        except ValueError:
            source_rel = str(skill_dir)

        items.append(
            {
                "name": skill_name,
                "source": source_rel,
                "category": category,
                "dest_path": f".agents/skills/{skill_name}",
                "description": f"Skill bundle: {skill_name}",
            }
        )

    # 2. Discover Individual Agents
    # If AGENT_MAP is defined, follow it; otherwise scan source/agents directory
    local_base = repo_root / ".agents" / "agents"
    if AGENT_MAP:
        for dest, src_rel in AGENT_MAP.items():
            agent_item = source_root / src_rel
            if not agent_item.exists():
                print(f"Warning: Agent source {agent_item} not found.")
                continue

            name = Path(dest).stem
            try:
                source_rel = os.path.relpath(agent_item, local_base)
            except ValueError:
                source_rel = str(agent_item)

            items.append(
                {
                    "name": name,
                    "source": source_rel,
                    "category": "agent",
                    "dest_path": f".agents/agents/{dest}",
                    "description": f"Agent persona: {name} (Mapped from {src_rel})",
                }
            )
    else:
        agents_src = source_root / "agents"
        if agents_src.is_dir():
            for agent_item in agents_src.iterdir():
                if agent_item.name == "CLAUDE.md" or agent_item.name.startswith("."):
                    continue

                name = agent_item.stem if agent_item.is_file() else agent_item.name
                if name in seen_names:
                    name = f"agent-{name}"
                seen_names.add(name)

                try:
                    source_rel = os.path.relpath(agent_item, local_base)
                except ValueError:
                    source_rel = str(agent_item)

                items.append(
                    {
                        "name": name,
                        "source": source_rel,
                        "category": "agent",
                        "dest_path": f".agents/agents/{agent_item.name}",
                        "description": f"Agent persona: {name}",
                    }
                )

    # 3. Discover Individual Commands
    # If COMMAND_MAP is defined, follow it; otherwise scan source/commands directory
    local_base = repo_root / ".agents" / "commands"
    if COMMAND_MAP:
        for dest, src_rel in COMMAND_MAP.items():
            cmd_item = source_root / src_rel
            if not cmd_item.exists():
                print(f"Warning: Command source {cmd_item} not found.")
                continue

            name = Path(dest).stem
            try:
                source_rel = os.path.relpath(cmd_item, local_base)
            except ValueError:
                source_rel = str(cmd_item)

            items.append(
                {
                    "name": name,
                    "source": source_rel,
                    "category": "command",
                    "dest_path": f".agents/commands/{dest}",
                    "description": f"Custom command: {name} (Mapped from {src_rel})",
                }
            )
    else:
        cmds_src = source_root / "commands"
        if cmds_src.is_dir():
            for cmd_item in cmds_src.glob("*.md"):
                if cmd_item.name == ".gitkeep" or cmd_item.name.startswith("."):
                    continue

                name = cmd_item.stem
                if name in seen_names:
                    name = f"cmd-{name}"
                seen_names.add(name)

                try:
                    source_rel = os.path.relpath(cmd_item, local_base)
                except ValueError:
                    source_rel = str(cmd_item)

                items.append(
                    {
                        "name": name,
                        "source": source_rel,
                        "category": "command",
                        "dest_path": f".agents/commands/{cmd_item.name}",
                        "description": f"Custom command: {name}",
                    }
                )

    items.sort(key=lambda s: (s["category"], s["name"]))
    return items


def extract_skill_description(skill_md_path: Path) -> str | None:
    """
    Extract description from YAML frontmatter.
    """
    try:
        content = skill_md_path.read_text(encoding="utf-8")
        if not content.startswith("---"):
            return None
        end_idx = content.find("---", 3)
        if end_idx == -1:
            return None
        frontmatter = content[3:end_idx]
        for line in frontmatter.split("\n"):
            line = line.strip()
            if line.startswith("description:"):
                desc = line[len("description:") :].strip()
                if (desc.startswith('"') and desc.endswith('"')) or (
                    desc.startswith("'") and desc.endswith("'")
                ):
                    desc = desc[1:-1]
                return desc
        return None
    except Exception:
        return None


def create_symlinks(
    repo_root: Path, skills: list[dict], dry_run: bool = False, verbose: bool = False
) -> dict:
    """
    Create symlinks in local .agents/ territory.
    """
    created, updated, unchanged, errors = [], [], [], []

    for skill in skills:
        skill_name = skill["name"]
        symlink_path = repo_root / skill["dest_path"]
        target = skill["source"]

        try:
            # Ensure parent directory exists
            if not dry_run:
                symlink_path.parent.mkdir(parents=True, exist_ok=True)

            # Removal of existing item if it's not the correct symlink
            if symlink_path.exists() and not symlink_path.is_symlink():
                if verbose:
                    print(f"Removing existing non-symlink item at: {symlink_path}")
                if not dry_run:
                    if symlink_path.is_dir():
                        import shutil

                        shutil.rmtree(symlink_path)
                    else:
                        symlink_path.unlink()

            if symlink_path.is_symlink():
                current_target = os.readlink(symlink_path)
                if current_target == target:
                    unchanged.append(skill_name)
                else:
                    if verbose:
                        print(f"Updating symlink: {symlink_path} -> {target}")
                    if not dry_run:
                        symlink_path.unlink()
                        symlink_path.symlink_to(target)
                    updated.append(skill_name)
            elif symlink_path.exists():
                errors.append(
                    f"{skill_name}: path exists but is not a symlink and couldn't be removed"
                )
            else:
                if verbose:
                    print(f"Creating symlink: {symlink_path} -> {target}")
                if not dry_run:
                    symlink_path.symlink_to(target)
                created.append(skill_name)
        except Exception as e:
            errors.append(f"{skill_name}: {str(e)}")

    return {"created": created, "updated": updated, "unchanged": unchanged, "errors": errors}


def generate_skills_index(repo_root: Path, skills: list[dict], dry_run: bool = False) -> dict:
    """
    Generate .agents/skills-index.json manifest.
    """
    categories = {}
    for skill in skills:
        cat = skill["category"]
        if cat not in categories:
            categories[cat] = {"count": 0, "description": f"{cat.capitalize()} resources"}
        categories[cat]["count"] += 1

    index = {
        "version": "1.1.0",
        "name": "external-proxied-skills",
        "total_items": len(skills),
        "items": [
            {"name": s["name"], "category": s["category"], "description": s["description"]}
            for s in skills
        ],
        "categories": categories,
    }

    if not dry_run:
        index_path = repo_root / ".agents" / "skills-index.json"
        index_path.parent.mkdir(parents=True, exist_ok=True)
        index_path.write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")

    return index


def main():
    parser = argparse.ArgumentParser(description="Sync External AI Skills")
    parser.add_argument(
        "--source-root", help="Path to the external skills repository", required=True
    )
    parser.add_argument("--dry-run", "-n", action="store_true")
    parser.add_argument("--verbose", "-v", action="store_true")
    args = parser.parse_args()

    # repo_root is the local project root (where the script is running)
    repo_root = Path(__file__).resolve().parent.parent.parent
    source_root = Path(args.source_root).resolve()

    if args.verbose:
        print(f"Source Root: {source_root}")
        print(f"Local Repo Root: {repo_root}")

    skills = find_skills(source_root, repo_root)

    if not skills:
        print("No resources found in source root.")
        sys.exit(1)

    symlink_results = create_symlinks(repo_root, skills, args.dry_run, args.verbose)
    generate_skills_index(repo_root, skills, args.dry_run)

    print(f"Total items synced from {source_root.name}: {len(skills)}")
    print(f"Created: {len(symlink_results['created'])}")
    print(f"Updated: {len(symlink_results['updated'])}")
    print(f"Unchanged: {len(symlink_results['unchanged'])}")

    if symlink_results["errors"]:
        print(f"Errors: {len(symlink_results['errors'])}")


if __name__ == "__main__":
    main()
