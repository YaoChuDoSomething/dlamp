import argparse
import json
import os
import subprocess
import tempfile

from typing import List, Dict, Any

# --- Constants & Prompts ---

BASE_HEADER = """
# Project Context
This file was automatically generated to provide context for AI agents.
"""

SCOPE_PROMPT = """
# 🛡️ Scope Control
**Context Boundary Definition**:
- **INCLUDED Scope**: {included_scope}
- **EXCLUDED Scope**: {excluded_scope}

**Instruction**:
1. You are strictly bound to the **INCLUDED** scope for deep analysis and code modification.
2. Files in the **EXCLUDED** scope are provided only for interface reference. DO NOT attempt to modify them.
3. If a request requires modifying code outside the INCLUDED scope, **Action Denied** and ask for clarification.
"""

# Mermaid Templates
MERMAID_TEMPLATE = """
```mermaid
graph TD
    %% Style Definitions
    classDef target fill:#e1f5fe,stroke:#01579b,stroke-width:2px;
    classDef context fill:#f3e5f5,stroke:#4a148c,stroke-width:1px,stroke-dasharray: 5 5;

    %% Nodes
    Root[Project Root]:::context
    {nodes}

    %% Edges
    Root --> Target[{target_dir}]:::target
```
"""

DASHBOARD_TEMPLATE = """
# 📊 Context Dashboard
> **Status**: Generated | **Timestamp**: {timestamp}

| Metric | Value |
| :--- | :--- |
| **Intent** | `{intent}` |
| **Temperature** | `{temperature}` |
| **Target** | `{target}` |
| **Est. Tokens** | ~{est_tokens} |

## 👁️ Observability
**Current State Visualization**:
{visual}

---
"""


def get_mermaid_visual(target: str, included: List[str]) -> str:
    # Simple placeholder logic for now - can be expanded to scan directory structure
    nodes = f"Target[{target}]:::target"
    return MERMAID_TEMPLATE.format(nodes=nodes, target_dir=target)


def estimate_tokens(file_path: str) -> int:
    if not os.path.exists(file_path):
        return 0
    # Rough est: 4 chars / token
    size = os.path.getsize(file_path)
    return size // 4


def run_repomix(target: str, temp_config_path: str, output_file: str):
    cmd = [
        "uvx",
        "repomix",
        target,
        "--config",
        temp_config_path,
        "--output",
        output_file,
    ]
    print(f"🔄 Executing: {' '.join(cmd)}")
    subprocess.run(cmd, check=True)


def main():
    parser = argparse.ArgumentParser(description="Generate AI Context with Intent")
    parser.add_argument(
        "target", nargs="?", default=".", help="Target directory or file"
    )
    parser.add_argument(
        "--intent",
        "-i",
        default="default",
        choices=[
            "robust",
            "flowchart",
            "refactor",
            "creative",
            "simplify",
            "ml_training",
            "default",
        ],
        help="Intent to shape the context (robust=bugs, creative=design, ml_training=training, etc.)",
    )
    parser.add_argument(
        "--output", "-o", default="project-context.md", help="Output filename"
    )

    args = parser.parse_args()

    # --- Intent Logic ---
    # Default Config Overrides
    config_overrides: Dict[str, Any] = {}
    temperature = 0.5
    sys_prompt_goal = "Analyze the provided context."

    # Filter Logic (Simple implementation)
    # in a real scenario, this would dynamically generate 'ignore' patterns
    extra_ignore = []

    if args.intent == "robust":
        # Bug Fix Mode: High Fidelity
        print("🔧 Mode: ROBUST (Bug Fixing)")
        temperature = 0.1
        sys_prompt_goal = "Goal: Fix bugs/Reproduce issue. Accuracy is paramount. Maintain 100% fidelity."
        config_overrides = {
            "output": {
                "remove_comments": False,
                "remove_empty_lines": False,
            },
            "compression": {"enabled": False},
        }
        # Implicitly include tests if target is root, or ensure tests are visible

    elif args.intent == "flowchart":
        # Architecture Mode: High Abstraction
        print("🗺️ Mode: FLOWCHART (Architecture)")
        temperature = 0.3
        sys_prompt_goal = (
            "Goal: Visualize system architecture and data flow. Ignore minor details."
        )
        config_overrides = {
            "output": {
                "remove_comments": True,
                "remove_empty_lines": True,
            },
            "compression": {"enabled": True},
        }
        extra_ignore.extend(["**/tests/**", "**/*test*", "**/docs/**"])

    elif args.intent == "refactor":
        print("🔨 Mode: REFACTOR")
        temperature = 0.2
        sys_prompt_goal = "Goal: Refactor for readability and performance."
        config_overrides = {
            "output": {"remove_comments": True},  # Keep structure clean
            "compression": {"enabled": False},  # Need exact code for refactoring
        }

    elif args.intent == "creative":
        print("🎨 Mode: CREATIVE")
        temperature = 0.8
        sys_prompt_goal = "Goal: Explore possibilities and design new features."
        # Use defaults (optimized)

    elif args.intent == "ml_training":
        # ML Training Mode: Focus on configs and training loops
        print("🧠 Mode: ML TRAINING")
        temperature = 0.1
        sys_prompt_goal = (
            "Goal: Analyze Training Loop, Hyperparameters, and Model Architecture."
        )
        config_overrides = {
            "output": {
                "remove_comments": False,  # Comments often explain hyperparams
                "remove_empty_lines": True,
            },
            "compression": {"enabled": False},
        }
        # In a real scenario, we might want to forcefully include config/ and src/models/
        # extra_ignore.append("!config/**") # conceptual

    # --- Load Default Config ---
    base_config = {}
    if os.path.exists("repomix.config.json"):
        with open("repomix.config.json", "r") as f:
            base_config = json.load(f)

    # --- Apply Overrides ---
    # Deep merge simplified for this script
    final_config = base_config.copy()

    # Handle output overrides
    if "output" in config_overrides:
        if "output" not in final_config:
            final_config["output"] = {}
        final_config["output"].update(config_overrides["output"])

    # Handle compression overrides
    if "compression" in config_overrides:
        if "compression" not in final_config:
            final_config["compression"] = {}
        final_config["compression"].update(config_overrides["compression"])

    # Handle Ignore
    if extra_ignore:
        # Correct schema: ignore.custom_patterns
        if "ignore" not in final_config:
            final_config["ignore"] = {}
        current_ignore = final_config["ignore"].get("custom_patterns", [])
        final_config["ignore"]["custom_patterns"] = current_ignore + extra_ignore

    # --- Generate Header ---
    from datetime import datetime

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Visuals
    mermaid_visual = get_mermaid_visual(args.target, [])

    dashboard = DASHBOARD_TEMPLATE.format(
        timestamp=timestamp,
        intent=args.intent,
        temperature=temperature,
        target=args.target,
        est_tokens="Calculating...",  # Placeholder, updated after gen
        visual=mermaid_visual,
    )

    scope_section = SCOPE_PROMPT.format(
        included_scope=args.target,
        excluded_scope=f"Anything matched by: {final_config.get('ignore', {}).get('custom_patterns', [])}",
    )

    final_header = f"{dashboard}\n{scope_section}\n# System Instructions\n{sys_prompt_goal}\n\n{BASE_HEADER}"

    # Inject header into config
    if "output" not in final_config:
        final_config["output"] = {}
    final_config["output"]["header_text"] = final_header

    # --- Write Temp Config & Run ---
    with tempfile.NamedTemporaryFile(mode="w", suffix=".json", delete=False) as tmp:
        json.dump(final_config, tmp, indent=2)
        tmp_path = tmp.name

    try:
        run_repomix(args.target, tmp_path, args.output)

        # Post-process for token count (simple update)
        tokens = estimate_tokens(args.output)
        print(f"✅ Generated: {args.output} (~{tokens} tokens)")

        # Ideally we would update the dashboard in the file with real token count here
        # But for now, the placeholder is acceptable or we can sed/replace.

    finally:
        os.remove(tmp_path)


if __name__ == "__main__":
    main()
