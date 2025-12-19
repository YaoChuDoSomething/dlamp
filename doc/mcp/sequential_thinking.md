# Sequential Thinking MCP Server (循序思考 MCP 伺服器)

這是一個 MCP 伺服器實作，提供了一種透過結構化思考流程來進行動態且具反思性問題解決的工具。

## 功能特色 (Features)

*   **分解複雜問題**：將龐大的問題拆解為可管理的步驟。
*   **反思與修正**：隨著理解加深，能夠回頭修正與優化先前的想法。
*   **分支推理**：探索不同的解決路徑與可能性。
*   **動態調整**：根據進度隨時調整所需的思考步驟總數。
*   **假設與驗證**：生成解決方案的假設並進行驗證。

## 工具介紹 (Tool)

### `sequential_thinking`

此工具協助使用者進行詳細的、按部就班的思考過程，適用於問題解決與分析。

#### 輸入參數 (Inputs)

*   `thought` (字串, 必填): 當前的思考步驟內容。
*   `nextThoughtNeeded` (布林值, 必填): 是否需要進行下一步思考。
*   `thoughtNumber` (整數, 必填): 目前的思考步驟編號。
*   `totalThoughts` (整數, 必填): 預估所需的總思考步驟數（可隨時調整）。
*   `isRevision` (布林值, 選填): 此步驟是否為對先前想法的修正。
*   `revisesThought` (整數, 選填): 如果是修正，則指出正在重新考慮哪一個步驟編號。
*   `branchFromThought` (整數, 選填): 如果是分支思考，則指出從哪一個步驟開始分岔。
*   `branchId` (字串, 選填): 分支的識別代號。
*   `needsMoreThoughts` (布林值, 選填): 若已達原定步驟但發現需要更多思考時使用。

## 適用場景 (Usage Scenarios)

此工具專為以下情境設計：

*   **複雜問題拆解**：當問題過於龐大，無法一步到位時。
*   **規劃與設計**：需要保留修正空間的架構設計或計畫擬定。
*   **需要修正的分析**：初步分析可能不夠準確，需要隨著資訊增加而調整方向。
*   **範圍不明確的問題**：初始階段無法完全掌握問題全貌時。
*   **多步驟解決方案**：必須按順序執行多個步驟的任務。
*   **需過濾雜訊的情境**：需要從大量資訊中過濾掉無關內容以保持專注。

## 設定方式 (Configuration)

### Claude Desktop 使用設定

請將以下內容新增至您的 `claude_desktop_config.json`：

**使用 npx:**
```json
{
  "mcpServers": {
    "sequential-thinking": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-sequential-thinking"
      ]
    }
  }
}
```

**使用 Docker:**
```json
{
  "mcpServers": {
    "sequentialthinking": {
      "command": "docker",
      "args": [
        "run",
        "--rm",
        "-i",
        "mcp/sequentialthinking"
      ]
    }
  }
}
```

### 停用日誌 (Disable Logging)
若要停用思考過程的日誌記錄，請設定環境變數 `DISABLE_THOUGHT_LOGGING` 為 `true`。

## 建置 (Building)

**Docker:**
```bash
docker build -t mcp/sequentialthinking -f src/sequentialthinking/Dockerfile .
```

## 授權 (License)
本 MCP 伺服器採用 MIT 授權條款。詳情請參閱專案儲存庫中的 LICENSE 檔案。
