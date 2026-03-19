# Lesson: Agent Workflow Coaching & Internalization

## Context

我們實施了一套新的 `GEMINI.md` 指令系統，旨在整合 `SOLUTION-01.md` 的技能管理與 `phase-01.md` 的專案規範。

## Key Learnings

1. **結構化證明 (Structured Proof)**: 單純的文字承諾 (Textual commitment) 容易漂移，必須透過實體檔案（如 `tasks/todo.md` 中的 `id` 標註）將流程轉化為硬性約束 (Hard constraint)。
2. **元認知介入 (Metacognitive Intervention)**: 要求 Agent 在任務結束後進行自我查驗，能有效提高在長對話中的行為一致性。
3. **工具優先級 (Tool Precedence)**: 在 `GEMINI.md` 中明確標註 `gemini-cli` 內建工具與 `claude-skills` 腳本的順序，可大幅減少決策混亂。

## Anti-Patterns Avoided

- 避免了文件提到的 `cs-` 前綴誤區（僅限遠端 registry 使用）。
- 避免了手動 `grep` 技能，轉而內化使用 `activate_skill`。
