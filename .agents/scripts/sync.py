import argparse
import os
import shutil
import sys
from pathlib import Path

SYNC_CONFIG = {
    "source_dir": ".claude-skills",
    "exclusions": [
        ".git", ".github", ".claude", "docs", "scripts", "agents", 
        "commands", "documentation", "standards", "templates", 
        "eval-workspace", "orchestration", ".claude-plugin", ".codex", ".gemini"
    ],
    "required_groups": [
        "engineering", "engineering-team", "business-growth", 
        "c-level-advisor", "marketing-skill", "product-team", 
        "project-management", "ra-qm-team", "finance"
    ]
}

def clean_dir(path, dry_run=False):
    if os.path.exists(path):
        print(f"Cleaning {path}...")
        if not dry_run:
            shutil.rmtree(path)
    if not dry_run:
        os.makedirs(path, exist_ok=True)

def sync_agents(source, target, dry_run=False):
    src = os.path.join(source, "agents")
    if os.path.exists(src):
        print(f"Syncing agents to {target}...")
        if not dry_run:
            shutil.copytree(src, target, dirs_exist_ok=True)

def sync_skills(source, target_base, dry_run=False):
    for group in SYNC_CONFIG["required_groups"]:
        src = os.path.join(source, group)
        if os.path.exists(src):
            dest = os.path.join(target_base, group)
            print(f"Syncing skill group {group} to {dest}...")
            if not dry_run:
                shutil.copytree(src, dest, dirs_exist_ok=True)

def slugify(filename):
    name = os.path.splitext(filename)[0]
    return name.lower().replace(" ", "-").replace("_", "-")

def ensure_yaml_frontmatter(content, filename):
    if content.startswith("---"):
        return content
    
    slug = slugify(filename)
    header = f"---\nname: {slug}\ndescription: Automatically synced workflow from .claude-skills\nauthor: AI-Assistant\nversion: 1.0.0\ntype: workflow\n---\n\n"
    return header + content

def sync_workflows(source, target, dry_run=False):
    src = os.path.join(source, "commands")
    if not os.path.exists(src):
        return
    
    print(f"Syncing workflows to {target}...")
    for item in os.listdir(src):
        src_file = os.path.join(src, item)
        if os.path.isfile(src_file):
            target_filename = os.path.splitext(item)[0] + ".md"
            dest_file = os.path.join(target, target_filename)
            
            with open(src_file, "r", encoding="utf-8") as f:
                content = f.read()
            
            new_content = ensure_yaml_frontmatter(content, item)
            
            if not dry_run:
                with open(dest_file, "w", encoding="utf-8") as f:
                    f.write(new_content)

def check_structure():
    errors = []
    for d in ["agents", "workflows", "skills"]:
        if not os.path.exists(d):
            errors.append(f"Missing directory: {d}")
    
    # Check workflows for YAML
    if os.path.exists("workflows"):
        for f in os.listdir("workflows"):
            if f.endswith(".md"):
                path = os.path.join("workflows", f)
                with open(path, "r", encoding="utf-8") as wf:
                    if not wf.read(1024).startswith("---"):
                        errors.append(f"Missing YAML in {path}")
    
    if errors:
        for err in errors:
            print(f"ERROR: {err}")
        return False
    print("Verification PASSED")
    return True

def main():
    parser = argparse.ArgumentParser(description="Sync assets from .claude-skills to workspace")
    parser.add_argument("--run", action="store_true", help="Execute synchronization")
    parser.add_argument("--check", action="store_true", help="Verify structure and YAML")
    parser.add_argument("--dry-run", action="store_true", help="Simulate sync without changes")
    args = parser.parse_args()
    
    source = SYNC_CONFIG["source_dir"]
    if args.run or args.dry_run:
        clean_dir("agents", args.dry_run)
        clean_dir("skills", args.dry_run)
        clean_dir("workflows", args.dry_run)
        sync_agents(source, "agents", args.dry_run)
        sync_skills(source, "skills", args.dry_run)
        sync_workflows(source, "workflows", args.dry_run)
    elif args.check:
        if not check_structure():
            sys.exit(1)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
