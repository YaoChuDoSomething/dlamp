# AI Context Generation Workflow Documentation

## 摘要 (Summary)

本專案建立了一套基於 `repomix` 的智慧化上下文生成工作流，旨在解決傳統程式碼上下文過於冗長或缺乏針對性的問題。透過 Python 邏輯引擎 (`gen_context.py`)，該工具能根據使用者的「意圖 (Intent)」—如除錯、架構規劃或模型訓練—動態調整輸出策略。系統會自動配置壓縮率、過濾規則與系統提示詞 (System Prompts)，並在輸出的 Markdown 檔案頭部注入「情境儀表板 (Context Dashboard)」，以 Mermaid 圖表視覺化當前的工作範圍。此流程大幅提升了 AI Agent 在特定任務中的理解精確度與 Token 使用效率，確保開發者能以最小的上下文成本獲得最高品質的 AI 協助。

## 撰寫流程與運作機制 (Workflow Process)

本工作流的核心設計理念為「意圖導向 (Intent-Driven)」，透過標準化的流程將程式碼庫轉換為 AI 易於理解的格式。

### 1. 意圖解析 (Intent Resolution)

使用者透過 `scripts/gen_context.sh` 傳入目標路徑與意圖參數 (`--intent`)。腳本首先解析該意圖，並將其映射至特定的配置策略：

*   **Default (通用模式)**:
    *   **場景**: 一般問答或概覽。
    *   **策略**: 極致壓縮。移除所有註解與空行，保留 Docstrings，設定 Temperature 建議值為 `0.5`。
*   **Robust (除錯模式)**:
    *   **場景**: Bug 修復或邏輯全檢。
    *   **策略**: 高保真度 (High Fidelity)。強制保留註解、空行與原始格式，禁用壓縮，確保 AI 能精確定位行號。Temperature 建議值 `0.1`。
*   **Flowchart (架構模式)**:
    *   **場景**: 系統設計與資料流分析。
    *   **策略**: 高度抽象。忽略具體實作細節，排除 `/tests` 與 `/docs`，專注於類別與函數簽名。Temperature 建議值 `0.3`。
*   **ML Training (模型訓練模式)**:
    *   **場景**: 機器學習訓練迴圈與超參數分析 (基於 Google ADK 研究)。
    *   **策略**: 聚焦配置檔 (`config/`) 與訓練邏輯，保留關鍵參數註解。Temperature 建議值 `0.1`。

### 2. 動態配置生成 (Dynamic Configuration)

解析意圖後，系統會讀取基礎設定檔 `repomix.config.json`，並在記憶體中進行「深層合併 (Deep Merge)」以覆蓋特定設定。
*   **Token 優化**: 基礎設定預設啟用壓縮以節省 Token。
*   **即時覆蓋**: 若為 `robust` 模式，系統會強制將 `remove_comments` 設為 `False` 並關閉壓縮功能。

### 3. 情境儀表板注入 (Dashboard Injection)

為了讓 AI Agent 第一時間掌握任務狀態，腳本會在生成的 Markdown 檔頭動態插入一個儀表板：

*   **Metadata**: 顯示當前意圖、建議的 Temperature、目標路徑與生成時間。
*   **Observability (可觀測性)**: 利用 Mermaid 語法繪製「範圍視覺化圖 (Scope Visualization)」，清楚標示哪些目錄是本次分析的焦點 (`Target`)，哪些僅為背景上下文 (`Context`)。
*   **Scope Control (範圍控制)**: 注入嚴格的 System Prompt，明確定義 `INCLUDED` (可修改) 與 `EXCLUDED` (唯讀) 的邊界，防止 AI 越界修改或產生幻覺。

### 4. 執行與封裝 (Execution & Packaging)

最終，Python 引擎會生成一份暫存的 JSON 設定檔，並呼叫 `uvx repomix` 執行實際的打包作業。
*   **工具**: 使用 `repomix` 進行檔案遍歷與 Markdown 轉換。
*   **環境**: 透過 `uv run` 確保執行環境的一致性與依賴隔離。
*   **產出**: 生成單一的 `.md` 檔案 (如 `project-context.md`)，可直接作為 Prompt 輸入給 Gemini 等大型語言模型。

### 5. Google ADK 研究整合 (Research Integration)

本流程整合了對 `google/adk-samples` 的研究成果，特別是參考了以下 Agent 架構：
*   **machine-learning-engineering**: 啟發了 `ml_training` 意圖的設計，強調在訓練任務中對配置與迴圈邏輯的關注。
*   **Hierarchical Agents**: 儀表板中的「狀態視覺化」概念，源自於多 Agent 系統中對共享狀態 (Shared State) 的管理需求。

透過此標準化流程，我們確保了 AI 在處理天氣預報專案的複雜代碼時，能夠獲得「最相關」且「雜訊最低」的上下文資訊。
