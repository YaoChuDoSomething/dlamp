# Agent System Rules & Conventions

## 目錄對應 (Directory Mapping)

- `./.agents/agents/`: persona (代理人性格與角色定義)
- `./.agents/commands/`: slash-commands (斜線指令與複合工作流)
- `./.agents/docs/`: documents & examples (相關文檔與範例)
- `./.agents/hooks/`: dependency injection / event hooks (依賴注入或事件掛鉤)
- `./.agents/lessons/`: self-improving notes (自我進化之學習筆記與教訓)
- `./.agents/lib/`: shared libraries (共享函數與模組)
- `./.agents/local/`: external skill repositories (外部技能庫及工具參考，by git-clone)
- `./.agents/scripts/`: automation scripts (管理 .agents 目錄或日常自動化腳本)
- `./.agents/skills/`: loaded skills (日常通用技能以及針對專案加載的技能，上限 300+，需處理碰撞與更新)
- `./.agents/tasks/`: todo lists (任務清單)
- `./.agents/tools/`: tools, utils, MCPs (自製的底層工具與 MCP 伺服器)

## 技能管理規則 (Skill Management)

- 人力判斷
  - `/alirezarezvani/claude-skills`
    - `agents/[all-resources]/` => `.agents/agents/.`
    - ``
  - `/sickn33/antigravity-awesome-skills`
    - ``

- **導入與更新**: 支援多來源技能匯入，記錄使用者偏好。
- **查找機制**:
  - 支援關鍵字比對、模糊比對。
  - 優先讀取技能 metadata (SKILL.md frontmatter) 以節約 Token。
- **碰撞處理**: 小心處理並記錄同名技能覆蓋問題。
- **同步**: 確保與外部來源 (local/) 的技能同步更新。

## 操作慣例

- 主專案規則遵循根目錄 [GEMINI.md](file:///wk2/yaochu/worktree/dlamp/GEMINI.md)。
- 代理系統操作遵循本檔案規範。

## 探索協議 (Discovery Protocols)

- **防爆機制**: 嚴禁對 `local/` 及其子目錄進行遞迴式 `list_directory` 或全域搜尋 `ls -R`。
- **偵查優先**: 進入任何 Repo 前，優先讀取其根目錄的 `README.md`、`GEMINI.md` 或 `CLAUDE.md`。
- **技能檢索**: 優先查詢 `skills/index.json` 或 `skills/INDEX.md` 而非掃描文件夾。
- **腳本特權**: 需要對大型目錄進行批量分析或操作時，應撰寫專用 Python 腳本並以 `run_shell_command` 執行，以避開探索型工具的 Token 限制。
