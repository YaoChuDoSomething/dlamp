# DLAMP Engineering Workflows

## 團隊協作協議 (Orchestration Protocol)

### 流程 A：從需求到開發 (PM -> Engineer)

1. **PM 啟動**：分析需求，更新 `.agents/tasks/todo.md`。
2. **任務委派**：PM 建立詳細的任務說明，並提示啟動 `Engineer` 角色。
3. **工程實現**：Engineer 角色載入，根據 TDD 流程開發。

### 流程 B：Code Review 與品質門檻

1. **提交前自檢**：Engineer 執行 `verification-before-completion` 技能。
2. **Review 流程**：使用 `skills/engineering/core` 指引進行邏輯審核。

### 流程 C：環境同步

1. **依賴更新**：任何由 Subagent 引入的套件必須透過 `uv add` 並更新 `pyproject.toml`。

## 角色切換機制

- 使用 `/pm` 切換至專案管理模式。
- 使用 `/engineer` 切換至技術開發模式。
