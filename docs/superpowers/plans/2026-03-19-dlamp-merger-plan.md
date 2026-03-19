# dlamp and dlamp-data Merger Implementation Plan

> **For agentic workers:** REQUIRED: Use superpowers:subagent-driven-development (if subagents available) or superpowers:executing-plans to implement this plan. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Combine `dlamp` core and `dlamp-data` assets into a unified `src` layout project.

**Architecture:** Move `dlamp` core modules to `src/dlamp/` and `dlamp-data` modules to `src/dlamp/data/`. Consolidate root assets and configs.

**Tech Stack:** Python 3.12, `uv`, `torch`, `xarray`, `netCDF4`.

---

## Task 1: Initialize Unified Project Structure

**Files:**

- Create: `src/dlamp/__init__.py`, `src/dlamp/data/__init__.py`
- Modify: `pyproject.toml`
- Create: `tests/`

- [ ] **Step 1: Ensure directory structure exists**
  Run: `mkdir -p src/dlamp/data tests/ config/ assets/`
  
- [ ] **Step 2: Initialize `__init__.py` files**
  Create `src/dlamp/__init__.py` and `src/dlamp/data/__init__.py`.

- [ ] **Step 3: Update `pyproject.toml` dependencies**
  Merge dependencies from `dlamp.xml` and `dlamp-data.xml`.

- [ ] **Step 4: Commit initial structure**
  `git add src/dlamp/ pyproject.toml`

## Task 2: Extract and Move `dlamp` Core

**Files:**

- Create: `src/dlamp/models/`, `src/dlamp/datasets/`, etc. (unpacked from `dlamp.xml`)

- [ ] **Step 1: Unpack core modules from `dlamp.xml`**
  Move `src/datasets`, `src/models`, `src/managers`, `src/utils`, `visual`, `inference` to `src/dlamp/`.
  
- [ ] **Step 2: Verify core imports**
  Check that `import dlamp.models` works after moving.
  
- [ ] **Step 3: Commit core move**
  `git add src/dlamp/`

## Task 3: Extract and Move `dlamp-data` Sub-package

**Files:**

- Create: `src/dlamp/data/loader/`, `src/dlamp/data/preproc/`, etc. (unpacked from `dlamp-data.xml`)

- [ ] **Step 1: Unpack data modules from `dlamp-data.xml`**
  Move `src/loader`, `src/preproc`, `src/registry` to `src/dlamp/data/`.
  
- [ ] **Step 2: Verify data imports**
  Check that `import dlamp.data.loader` works.
  
- [ ] **Step 3: Commit data move**
  `git add src/dlamp/data/`

## Task 4: Consolidate Root Assets and Configs

**Files:**

- Modify: `config/`, `assets/`, `tests/`

- [ ] **Step 1: Merge `config/` content**
- [ ] **Step 2: Merge `assets/` content**
- [ ] **Step 3: Unpack `tests/` if present in XMLs**
- [ ] **Step 4: Update top-level scripts**
  Move `train.py`, `predict.py` to root or `src/dlamp/cli/`. (不會有 dlamp-cli，cli選項一律使用YAML設定檔做設定，直接執行腳本，讓執行的動作簡潔)

## Task 5: Final Verification

- [ ] **Step 1: Run basic import checks**
  `python -c "import dlamp; import dlamp.data; print('Merge OK')"`
  
- [ ] **Step 2: Unified dependency sync**
  `uv sync`

---

## Verification Plan

### Automated Tests

- **Unit Test Execution**:
  `pytest tests/` (once tests are migrated).
- **Import Smoke Test**:
  `export PYTHONPATH=$PYTHONPATH:$(pwd)/src && python -c "from dlamp.models import PanguModel; from dlamp.data.loader import CDSDataDownloader; print('Verify Success')"` (不要用這種方法)
- 建立開發工作流，並用Makefile包裝，包含 `uv run pytest`、`uv run ruff check`、`uv run ty check`、`uv run radon cc`、`uv run pyreverse` (class diagram)。

### Manual Verification

- Check directory tree matches the design spec.
- Verify `pyproject.toml` contains all merged dependencies.

## Toolchains

- uv (uv venv)
- uvx
- ruff
- ty
- mermaid (搭配 /mermaid-expert 技能，計畫時期使用)
- pyreverse (驗證時使用，檢視為何與mermaid設計時不同)
- markdownlint (automatic markdownlint)
- pytest
- pytest-cov
- radon
- mkdoc-material
