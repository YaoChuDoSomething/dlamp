import argparse
import os
import shutil
import json
import sys
from pathlib import Path

DEPLOY_CONFIG = {
    "antigravity": {
        "skills": "~/.gemini/antigravity/skills/",
        "workflows": "~/.gemini/antigravity/global_workflows/",
        "agents": None,
        "index": None
    },
    "local": {
        "skills": "./.agents/skills/",
        "workflows": "./.agents/commands/",
        "agents": "./.agents/agents/",
        "index": "./.agents/skills-index.json"
    },
    "gemini": {
        "skills": "~/.gemini/skills/",
        "workflows": "~/.gemini/commands/",
        "agents": "~/.gemini/agents/",
        "index": "~/.gemini/data/skills-index.json"
    },
    "opencode": {
        "skills": "~/.config/opencode/skills/",
        "workflows": None,
        "agents": None,
        "index": None
    },
    "codex": {
        "skills": "~/.agents/skills/",
        "workflows": None,
        "agents": None,
        "index": None
    }
}

def resolve_path(path):
    return os.path.expanduser(path) if path else None

def ensure_dir(path, clean=False, dry_run=False):
    path = resolve_path(path)
    if not path: return
    
    if clean and os.path.exists(path):
        print(f"Cleaning {path}...")
        if not dry_run:
            shutil.rmtree(path)
            
    if not os.path.exists(path) and not dry_run:
        os.makedirs(path, exist_ok=True)

def sync_dir(src, dest, dry_run=False):
    if not os.path.exists(src): return
    print(f"Syncing {src} to {dest}...")
    if not dry_run:
        shutil.copytree(src, dest, dirs_exist_ok=True)

def get_skill_metadata(skill_path):
    skill_file = os.path.join(skill_path, "SKILL.md")
    if not os.path.exists(skill_file): return None
    
    name, desc = None, None
    with open(skill_file, "r", encoding="utf-8") as f:
        content = f.read(2048) # Read head
        if content.startswith("---"):
            try:
                header = content.split("---")[1]
                lines = header.splitlines()
                for line in lines:
                    if line.startswith("name:"): name = line.split(":", 1)[1].strip()
                    if line.startswith("description:"): desc = line.split(":", 1)[1].strip()
            except Exception:
                pass
    return {"name": name, "description": desc} if name and desc else None

def generate_index(skills_root, index_path, dry_run=False):
    skills_root = resolve_path(skills_root)
    index_path = resolve_path(index_path)
    if not skills_root or not index_path: return
    
    print(f"Generating index at {index_path}...")
    index = []
    for root, dirs, files in os.walk(skills_root):
        if "SKILL.md" in files:
            meta = get_skill_metadata(root)
            if meta:
                index.append(meta)
            else:
                print(f"WARNING: Missing metadata in {root}/SKILL.md")
    
    if not dry_run:
        os.makedirs(os.path.dirname(index_path), exist_ok=True)
        with open(index_path, "w", encoding="utf-8") as f:
            json.dump(index, f, indent=2)

def main():
    parser = argparse.ArgumentParser(description="Deploy assets to ecosystem targets")
    parser.add_argument("--target", required=True, choices=DEPLOY_CONFIG.keys(), help="Deployment target")
    parser.add_argument("--clean", action="store_true", help="Purge target directories before deployment")
    parser.add_argument("--dry-run", action="store_true", help="Simulate deployment")
    args = parser.parse_args()
    
    print(f"Deploying to {args.target}...")
    conf = DEPLOY_CONFIG[args.target]
    
    # Setup directories
    for key in ["skills", "workflows", "agents"]:
        if conf[key]:
            ensure_dir(conf[key], clean=args.clean, dry_run=args.dry_run)
            
    # Deploy skills (preserve group hierarchy)
    if os.path.exists("skills") and conf["skills"]:
        sync_dir("skills", resolve_path(conf["skills"]), dry_run=args.dry_run)
        
    # Deploy agents (if target has separate agents root)
    if os.path.exists("agents") and conf["agents"]:
        sync_dir("agents", resolve_path(conf["agents"]), dry_run=args.dry_run)

    # Deploy workflows
    if os.path.exists("workflows") and conf["workflows"]:
        sync_dir("workflows", resolve_path(conf["workflows"]), dry_run=args.dry_run)

    # Generate index for Gemini
    if conf["index"]:
        generate_index(conf["skills"], conf["index"], dry_run=args.dry_run)

if __name__ == "__main__":
    main()

