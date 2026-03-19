# solution-01.md

針對 Antigravity IDE Agent 的特性（具備執行終端機指令、建立 Subagents、讀寫本地檔案的能力），要將您提供的「核心工作流程」與「高效的技能/目錄管理」完美結合，我們需要建立一套**「索引化讀取」**與**「自動化/委派維護」**的機制。

以下是針對 Antigravity IDE Agent 的建議作法與具體實作指南：

---

## 一、 `.agents/` 目錄慣例與架構設計

為了符合您的核心工作流程，建議將 `.agents/` 視為 Agent 的「大腦與記憶區」，標準目錄結構如下：

```text
[Workspace]/
└── .agents/
    ├── GEMINI.md              # 主 Agent 的系統提示詞與行為準則 (System Prompt)
    ├── tasks/                 # Task Management (任務管理)
    │   ├── todo.md            # 當前計畫與任務清單 (Plan Node Default)
    │   └── archive/           # 每日維護時移入的已完成任務
    ├── lessons/               # Self-Improvement Loop (自我學習)
    │   ├── index.md           # 學習重點索引 (每日維護時更新)
    │   └──[topic].md         # 具體學到的教訓與防呆規則
    └── skills/                # 技能庫 (從 GitHub 同步)
        ├── INDEX.md           # 🌟 核心：技能總表 (快速尋找技能的關鍵)
        ├── skill-a/SKILL.md
        └── skill-b/SKILL.md
```

---

## 二、 解決痛點 1：如何快速尋找正確技能（避免讀取整個 SKILL.md）

要讓 Agent 不必讀取完整的 `SKILL.md`，我們必須利用 **「Frontmatter (元資料) + 集中式索引」** 的策略。

1. **技能文本 (SKILL.md) 的標準格式**：
    要求 GitHub 線上專案的 `SKILL.md` 頂部必須加上 YAML 格式的宣告：

    ```markdown
    ---
    name: "React-Performance-Tuning"
    description: "處理 React 渲染效能、useMemo/useCallback 使用時機"
    tags: ["react", "performance", "frontend"]
    use_when: "當遇到畫面卡頓、過度渲染(over-rendering)時使用"
    ---
    # 接下來才是長篇大論的技能說明...
    ```

2. **快速查找策略 (Agent 如何操作)**：
    在 `.agents/GEMINI.md` 中教導 Agent 兩種快速查找方式：
    * **方法 A (依賴索引)**：先讀取 `.agents/skills/INDEX.md` (這個檔案只包含技能名稱與簡短描述)。
    * **方法 B (終端機快速掃描)**：如果沒有索引，讓 Agent 使用指令提取前 10 行：
        `head -n 10 .agents/skills/*/SKILL.md`
        或使用 grep 找描述：
        `grep -A 2 "description:" .agents/skills/*/SKILL.md`
    * **精準讀取**：確認需要哪個技能後，才去讀取完整的 `.agents/skills/[skill-name]/SKILL.md`。

---

## 三、 解決痛點 2：Git 線上技能目錄同步與連結

您提到技能目錄使用 GitHub 線上專案並透過「連結的方式直接更新」。建議的實作方式是使用 **Git Submodule** 或 **Symlink (符號連結)**。

**作法：全域共用 + 符號連結 (最節省空間與同步時間)**
讓 Agent 知道技能庫是在外部管理的，只需拉取更新：

1. 在開發者的電腦上，將技能專案 Clone 到一個全域目錄，例如 `~/.global-agent-skills`。
2. 在每個專案中建立軟連結：
   `ln -s ~/.global-agent-skills[Workspace]/.agents/skills`
3. **Agent 的同步動作**：當需要更新技能時，Agent 只需要執行：
   `cd .agents/skills && git pull origin main`

---

## 四、 解決痛點 3：每日花極少時間整理 `.agents/` 目錄

不要讓主 Agent 親自做苦工，利用您核心工作流程中的 **「2. Subagent Strategy」**，將整理工作委派出去。

**每日維護策略 (Daily Maintenance)**：
規定每天（或每個開發 Session 結束/開始時），主 Agent 只需呼叫一個名為 `Maintenance Subagent` 的子代理人，並給予 3 分鐘的時間限制。該子代理人只做三件事：

1. **整理 Tasks**：將 `tasks/todo.md` 中已打勾的項目清空，移至 `tasks/archive/YYYY-MM-DD.md`。
2. **整理 Lessons**：掃描 `lessons/` 下的新檔案，用一句話總結並更新到 `lessons/index.md`。
3. **更新 Skills**：執行 `cd .agents/skills && git pull`，並用腳本重新生成 `INDEX.md`。

---

## 五、 `.agents/GEMINI.md` 應增加的內容範本

為了讓 Antigravity IDE Agent 徹底理解您的核心工作流程並採用上述策略，請將以下內容加入（或作為）您的 `.agents/GEMINI.md`：

```markdown
# Antigravity IDE Agent Core Instructions

You are an elite Staff Engineer operating under the following Core Workflow. You have access to local files, the terminal, and the ability to spawn Subagents.

## 📂 Directory Conventions & Usage

Your brain is located in the `.agents/` directory. Strict adherence to its structure is required:
- `.agents/tasks/todo.md`: Your current plan. **Always read this first. Always update it.**
- `.agents/lessons/`: Your self-improvement memory.
- `.agents/skills/`: External shared skill repository (Symlinked Git Repo).

## 🧠 Core Workflow Orchestration[此處貼上您原本提供的 1~6 點 Workflow Orchestration 以及 Task Management, Core Principles]

---

## 🛠️ Specialized Operational Rules

### 1. Fast Skill Discovery (Do NOT read full SKILL.md initially)

To find out how to do something, do NOT read entire skill files as it wastes context.
- **Step 1:** Read `.agents/skills/INDEX.md` OR run `grep -A 2 "description:" .agents/skills/\*/SKILL.md` in terminal.
- **Step 2:** Identify the EXACT skill folder you need.
- **Step 3:** ONLY read `.agents/skills/[target-skill]/SKILL.md` when you have confirmed it is the correct context for the current task.

### 2. Daily/Session Maintenance (Subagent Offloading)

When the user asks for "Daily Maintenance", "Cleanup", or at the start of a new working day, do NOT do it yourself. Spawn a Subagent with the following specific prompt:
> "You are the Maintenance Subagent.
> 1. Run `cd .agents/skills && git pull` to update skills.
> 2. Move completed tasks from `.agents/tasks/todo.md` to `.agents/tasks/archive/$(date +%F).md`.
> 3. Read any new markdown files in `.agents/lessons/`, and append a 1-line summary to `.agents/lessons/index.md`.
> Finish within 2 minutes."

### 3. Verification & Elegance via Terminal

- Before asking for user approval, run the test commands.
- If fixing a bug autonomously, use `grep`, `cat`, or run the build command to find logs. Do not ask the user for logs if you can fetch them yourself.
```

## 總結您的工作流程優勢

透過將您的「核心原則」與上述的「系統化目錄操作」結合：

1. **Plan & Task Management** 得到了 `todo.md` 的實體支撐。
2. **Subagent Strategy** 被完美應用於「每日目錄維護」以及「複雜任務」上，保持主 Agent context 乾淨。
3. **Self-Improvement** 透過 `lessons/` 目錄與每日總結索引 (`index.md`)，讓 Agent 能在每次 Session 開始前快速複習曾犯過的錯。
4. **技能查找** 透過 Frontmatter / `INDEX.md` 搭配終端機指令（`head` 或 `grep`），徹底解決了 Context Window 被無用技能塞滿的致命傷。
