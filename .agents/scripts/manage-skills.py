#!/usr/bin/env python3
import argparse
import json
import os
import sys
from pathlib import Path


class SkillMonitor:
    def __init__(self, target_dir):
        self.target_dir = Path(target_dir)

    def count_skills(self):
        if not self.target_dir.exists():
            return 0
        return len([d for d in self.target_dir.iterdir() if d.is_dir()])

    def check_and_warn(self):
        count = self.count_skills()
        if count >= 300:
            print("\n" + "!" * 40)
            print(f"WARNING: Current installed skills: {count}. This is a WASTE OF MONEY!")
            print("!" * 40 + "\n")


class SkillCatalog:
    def __init__(self, catalog_path):
        self.catalog_path = Path(catalog_path)
        self.entries = self.load_catalog()

    def load_catalog(self):
        if not self.catalog_path.exists():
            return []
        try:
            return json.loads(self.catalog_path.read_text())
        except:
            return []

    def search(self, query=None, fingerprint=None):
        results = list(self.entries)
        if query:
            q = query.lower()
            results = [
                e
                for e in results
                if q in str(e.get("name", "")).lower() or q in str(e.get("description", "")).lower()
            ]
        if fingerprint:
            results = [e for e in results if fingerprint in e.get("fingerprints", [])]
        return results


class SkillSync:
    def __init__(self, target_dir, catalog_path):
        self.target_dir = Path(target_dir)
        self.catalog = SkillCatalog(catalog_path)
        self.monitor = SkillMonitor(target_dir)

    def discover(self, query=None, tag=None):
        results = self.catalog.search(query, tag)
        if not results:
            print("No skills found matching your criteria.")
            return

        print(f"\n--- Discovered Skills ({len(results)}) ---")
        print(f"{'Repository':<20} | {'Name':<35} | {'Fingerprints'}")
        print("-" * 80)
        for r in results[:50]:  # Cap display for readability
            tags = ", ".join(r.get("fingerprints", []))
            print(f"{r['repo']:<20} | {r['name']:<35} | {tags}")

        if len(results) > 50:
            print(f"\n... and {len(results) - 50} more. Refine your search with --query or --tag.")

    def install(self, selected_names, reason):
        if not reason:
            print("Error: Installation reason is required. Aborting.")
            sys.exit(1)

        to_install = []
        catalog_map = {e["name"]: e for e in self.catalog.entries}

        for name in selected_names:
            if name in catalog_map:
                to_install.append(catalog_map[name])
            else:
                print(f"Warning: Skill '{name}' not found in catalog.")

        if not to_install:
            print("No valid skills selected for installation.")
            return

        # 4. Validate constraints
        count_to_install = len(to_install)
        current_count = self.monitor.count_skills()
        if (current_count + count_to_install) > 300:
            self.monitor.check_and_warn()

        if count_to_install > 20:
            print(
                f"Error: Attempting to install {count_to_install} skills, which exceeds the single-run limit (20)."
            )
            sys.exit(1)

        # 5. User confirmation
        print("\n--- Installation Plan ---")
        print(f"Reason: {reason}")
        print(f"Total: {count_to_install} skills")
        for s in to_install:
            print(f"  - {s['name']} (from {s['repo']})")

        confirm = input("\nProceed with installation? (y/N): ")
        if confirm.lower() != "y":
            print("Installation cancelled.")
            sys.exit(0)

        # 6. Execute sync (linking)
        if not self.target_dir.exists():
            self.target_dir.mkdir(parents=True, exist_ok=True)

        final_manifest_path = self.target_dir / "index.json"
        if final_manifest_path.exists():
            final_manifest = json.loads(final_manifest_path.read_text())
        else:
            final_manifest = {"total_skills": 0, "skills": []}

        for inst in to_install:
            dest_skill_dir = self.target_dir / inst["name"]
            dest_skill_dir.mkdir(exist_ok=True)
            symlink = dest_skill_dir / "SKILL.md"

            if symlink.exists() or symlink.is_symlink():
                symlink.unlink()

            # inst["abs_path"] is the original SKILL.md
            rel_source = os.path.relpath(inst["abs_path"], dest_skill_dir)
            os.symlink(rel_source, symlink)

            # Check if skill already in manifest
            if not any(s["name"] == inst["name"] for s in final_manifest["skills"]):
                final_manifest["skills"].append(
                    {
                        "name": inst["name"],
                        "repo": inst["repo"],
                        "description": inst.get("description", ""),
                        "category": inst.get("category", "general"),
                    }
                )

        final_manifest["total_skills"] = len(final_manifest["skills"])
        final_manifest_path.write_text(json.dumps(final_manifest, indent=2))
        self.write_index_md(final_manifest)
        print(f"\nSuccessfully installed {len(to_install)} skills.")

    def write_index_md(self, manifest):
        lines = [
            "# Installed Skill Index\n",
            "| Name | Repository | Category | Description |",
            "| --- | --- | --- | --- |",
        ]
        for s in sorted(manifest["skills"], key=lambda x: (x.get("category", ""), x["name"])):
            lines.append(
                f"| {s['name']} | {s['repo']} | {s.get('category', '')} | {s.get('description', '')} |"
            )
        (self.target_dir / "INDEX.md").write_text("\n".join(lines))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Skill Curation & Discovery System")
    parser.add_argument(
        "--catalog", default=".agents/skill_catalog.json", help="Path to the skill catalog"
    )
    parser.add_argument(
        "--target", default=".agents/skills", help="Target directory for installed skills"
    )
    parser.add_argument("--discover", action="store_true", help="Search the catalog for skills")
    parser.add_argument("--query", help="Text search for discovery")
    parser.add_argument("--tag", help="Filter by fingerprint tag (e.g., weather, torch)")
    parser.add_argument("--install", nargs="+", help="Names of skills to install from catalog")
    parser.add_argument("--reason", help="Reason for installation (Mandatory for install)")

    args = parser.parse_args()

    sync_sys = SkillSync(args.target, args.catalog)

    if args.discover:
        sync_sys.discover(args.query, args.tag)
    elif args.install:
        sync_sys.install(args.install, args.reason)
    else:
        parser.print_help()
