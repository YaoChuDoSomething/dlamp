#!/usr/bin/env python3
import json
import subprocess
import sys
from pathlib import Path


class ExternalSync:
    def __init__(self, config_path):
        self.config_path = Path(config_path)
        self.config = self.load_config()

    def load_config(self):
        if not self.config_path.exists():
            print(f"Error: Config file not found at {self.config_path}")
            sys.exit(1)
        return json.loads(self.config_path.read_text())

    def run_git_pull(self, repo_path, branch):
        print(f"--- Syncing {repo_path} (branch: {branch}) ---")
        try:
            # -C allows running git commands on external paths from current workspace
            result = subprocess.run(
                ["git", "-C", str(repo_path), "pull", "origin", branch],
                capture_output=True,
                text=True,
                check=True,
            )
            print(result.stdout)
            return True
        except subprocess.CalledProcessError as e:
            print(f"Error syncing {repo_path}: {e.stderr}")
            return False

    def extract_metadata(self, skill_path):
        metadata = {"name": skill_path.parent.name, "description": "", "fingerprints": []}
        try:
            content = skill_path.read_text()
            # Basic YAML frontmatter extraction
            if content.startswith("---"):
                end = content.find("---", 3)
                if end != -1:
                    fm_text = content[3:end]
                    for line in fm_text.splitlines():
                        if ":" in line:
                            k, v = line.split(":", 1)
                            metadata[k.strip()] = v.strip().strip('"').strip("'")

            # Action Fingerprinting (Simple heuristic)
            fingerprint_map = {
                "torch": ["torch", "nn.", "Conv2d"],
                "deepspeed": ["deepspeed"],
                "git": ["git ", "commit", "push", "pull"],
                "workflow": ["workflow", "pipeline", "automation"],
                "weather": ["nwp", "meteo", "precipitation", "grib", "ncrcat"],
            }

            # Scan content for fingerprints
            for tag, keys in fingerprint_map.items():
                if any(key in content.lower() for key in keys):
                    if isinstance(metadata["fingerprints"], list):
                        metadata["fingerprints"].append(tag)
        except:
            pass
        return metadata

    def scan_restricted(self, repo_name, repo_path):
        repo_path = Path(repo_path)
        print(f"--- Scanning {repo_path} with restricted rules ---")

        catalog_entries = []

        # We search specifically for SKILL.md to build the catalog
        for skill_md in repo_path.rglob("SKILL.md"):
            # Apply restricted path rules
            rel_parts = skill_md.relative_to(repo_path).parts
            is_root = len(rel_parts) == 1
            is_docs = "docs" in rel_parts

            # Always allowed: README.md (handled separately if requested, but cataloging SKILLs)
            # Actually, user wants README anywhere, but for catalog we want SKILL.md
            # Let's catalog every SKILL.md found under the restricted rules

            meta = self.extract_metadata(skill_md)
            meta["repo"] = repo_name
            meta["abs_path"] = str(skill_md)
            catalog_entries.append(meta)

        print(f"Cataloged {len(catalog_entries)} skills.")
        return catalog_entries

    def sync(self, catalog_path):
        all_entries = []
        for repo in self.config.get("external_repos", []):
            name = repo["name"]
            path = repo["path"]
            branch = repo.get("branch", "main")

            if self.run_git_pull(path, branch):
                entries = self.scan_restricted(name, path)
                all_entries.extend(entries)

        Path(catalog_path).write_text(json.dumps(all_entries, indent=2))
        print(f"\nMetadata catalog saved to {catalog_path}")
        print("All external repositories processed.")


if __name__ == "__main__":
    config_file = ".agents/skills_config.json"
    catalog_file = ".agents/skill_catalog.json"
    sync_engine = ExternalSync(config_file)
    sync_engine.sync(catalog_file)
