# AI Context Optimization Strategy (Gitingest)

This guide provides a setup to efficiently feed your `dlamp-tw` project context to AI, minimizing token usage while maximizing information density.

## 1. Context Optimization Configuration (`.gitingestignore`)

Create a `.gitingestignore` file in your project root (`/wk2/yaochu/dev2512/repo/dlamp-tw`) with the following content. This aggressively filters out non-essential assets to save tokens.

```text
# System & Environment
.git
.venv
__pycache__
*.pyc
.DS_Store
.env
.ipynb_checkpoints

# Large Info / Logs
logs/
outputs/
export/
gallery/
.gemini/

# Documentation (Optional: Keep if you want AI to read docs)
# doc/

# Assets
assets/
*.png
*.jpg
*.jpeg
*.svg
*.gif
*.mp4
*.weights
*.pt
*.pth
*.onnx

# Lock files (Usually too verbose for context, keep pyproject.toml instead)
uv.lock
package-lock.json
yarn.lock
```

## 2. Generation Command

Use the following command to generate your context data.

**If you have `uv` installed (recommended):**
```bash
uvx gitingest . -o codebase.txt
```

**If you have `pip` installed `gitingest`:**
```bash
gitingest . -o codebase.txt
```

**Custom Bash Alias (Add to `~/.bashrc` for reuse):**
```bash
# Rapidly copy project context to clipboard (requires xclip or pbcopy)
function ai_context() {
    echo "Generating context for $(basename "$PWD")..."
    uvx gitingest . --exclude-pattern "*.lock,assets/*" -o /tmp/context.txt
    
    # Linux (Wayland/X11)
    if command -v xclip &> /dev/null; then
        cat /tmp/context.txt | xclip -selection clipboard
        echo "Context copied to clipboard!"
    # Mac
    elif command -v pbcopy &> /dev/null; then
        cat /tmp/context.txt | pbcopy
        echo "Context copied to clipboard!"
    else
        echo "Context saved to /tmp/context.txt"
    fi
}
```

## 3. The "Master" Prompt Key

Paste this prompt **immediately before** the `gitingest` output when talking to the AI. This frames the AI's persona and objective.

```markdown
# Role
You are a Staff Software Engineer and Python Architect specializing in AI/ML pipelines.

# Objective
Analyze the attached codebase state (`gitingest` output) for the project `dlamp-tw`. 
Your goal is to provide a "State of the Union" report and answer specific queries with high technical accuracy.

# Guidelines
1. **Token Efficiency**: Do not repeat large blocks of code in your analysis unless necessary for a specific fix.
2. **Context Awareness**: Note that this is a snapshot. Assume standard Python 3.10+ and standard library availability.
3. **Focus**: Prioritize `src/` logic and `config/` structures over test data or legacy docs.

# Current Task
[Insert your specific question here, e.g., "Review the latest changes in sfno.py" or "Generate a verified implementation plan for X"]

---
[PASTE GITINGEST OUTPUT HERE]
```
