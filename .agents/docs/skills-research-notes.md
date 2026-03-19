# 技能管理機制研究報告 (Skill Management Research)

研究了 `.agents/local/` 下的 `gemini-cli` 與 `claude-skills` 專案後，總結出以下適合 `dlamp` 專案採用的「最佳實踐」與實作機制：

## 1. 技能發現與索引機制 (Discovery & Indexing)

### 實作方式：Recursive Scan + Metadata extraction

- **機制**: 透過 Python 腳本 (`sync-gemini-skills.py`) 遞迴掃描目錄下的 `SKILL.md`。
- **元數據 (Metadata)**: 規定 `SKILL.md` 頂部必須包含 YAML Frontmatter (name, description, tags)。
- **輕量化讀取**: 腳本會提取這些描述並生成一個統一的 `skills-index.json` 與 `INDEX.md`。
- **效能優勢**: Agent 只需要讀取一個幾 KB 的索引檔，而不是掃描數百個 Markdown 檔案。

## 2. 多來源與層次化管理 (Layered Precedence)

### 實作方式：Priority-based Overriding

在 `SkillManager.ts` 中，技能加載遵循以下優先權（由低到高）：

1. **Built-in**: 內建基礎技能。
2. **Extensions**: 外部擴充元件提供的技能。
3. **User-level**: 全域使用者技能 (`~/.gemini/skills`)。
4. **Agent-level**: 通用代理技能 (`.agents/skills`)。
5. **Project-level**: 針對當前專案特化的技能 (`.gemini/skills`)。

**建議**: `dlamp` 可以採用此結構，確保「氣象專門技能」在專案目錄下有最高優先權。

## 3. 同名碰撞處理 (Collision Handling)

### 實作方式：Namespacing & Prepending

- **自動重新命名**: 若發現名稱衝突，`sync-gemini-skills.py` 會自動在名稱前加上父目錄名（例如 `engineering-architect`）。
- **覆蓋機制**: 執行期加載時，若名稱完全一致，後加載的（高優先權）會覆蓋先加載的，並拋出 `warning`。

## 4. 檢索與模糊比對 (Search & Fuzzy Matching)

- **現有機制**: `gemini-cli` 主要使用精確匹配。
- **改進建議**: 可以在 `.agents/scripts/` 中實作一個簡單的搜尋腳本：

  ```bash
  # 範例：使用 grep 配合 index 進行搜尋
  grep -i "$1" .agents/skills/INDEX.md
  ```

---

## 5. 針對 `dlamp` 的實作建議 (.agents/scripts/manage-skills.py)

建議實作一個自有的同步腳本，功能如下：

1. **多來源彙整**: 遍歷 `.agents/local/*`，尋找所有 `SKILL.md`。
2. **符號連結 (Symlink)**: 將所有發現的技能內容連結至 `.agents/skills/`，避免重複檔案佔空間且能同步更新。
3. **優先權注入**: 允許在腳本中定義優先權清單，處理碰撞。
4. **自動生成 INDEX**: 每次同步後自動更新 `INDEX.md`，供 Agent 快速查閱。

---

### 參考來源

- [sync-gemini-skills.py](file:///wk2/yaochu/worktree/dlamp/.agents/local/claude-skills/scripts/sync-gemini-skills.py)
- [skillManager.ts](file:///wk2/yaochu/worktree/dlamp/.agents/local/gemini-cli/packages/core/src/skills/skillManager.ts)
- [SKILL_PIPELINE.md](file:///wk2/yaochu/worktree/dlamp/.agents/local/claude-skills/SKILL_PIPELINE.md)
