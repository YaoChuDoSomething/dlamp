# 專案 Context 分割與工作流模板

本模板將專案依據「功能邊界」進行分割，讓 AI 專注於特定領域，提升推理準確度並節省 Token。請根據您當前的開發任務，選擇對應的 **Gitingest 指令** 與 **Prompt**。

## 1. 核心概念：功能分層 (Functional Layering)

我們將 `dlamp-tw` 專案劃分為以下四個象限：

| 層級 | 功能區塊 | 包含路徑 (主要) | 典型任務 |
| :--- | :--- | :--- | :--- |
| **高階 (High-Level)** | **應用與流程 Orchestration** | `src/managers`, `train.py`, `predict.py` | 調整訓練流程、修改推論參數、整合測試 |
| **低階 (Low-Level)** | **核心邏輯與計算** | `src/models`, `src/utils` | 修改模型架構 (Layer/Block)、優化數學計算 |
| **資料 (Data)** | **資料 I/O 與前處理** | `src/datasets`, `src/standardization.py` | 修改資料讀取邏輯、新增資料增強、處理格式轉換 |
| **基礎 (Infrastructure)** | **配置與工具** | `config/`, `.vscode/`, `pyproject.toml` | 環境設定、參數管理、依賴更新 |

---

## 2. 工作流指令 (Context Workflows)

請依照您的任務選擇指令，將產出的 Context 貼入 AI。

### A. 任務：模型架構與演算法開發 (Focus: Modeling)
**情境**：修改神經網路結構、Loss Function 或核心數學邏輯。
```bash
# 生成核心模型與相關工具的 Context
uvx gitingest . \
  -i "src/models/**/*.py" \
  -i "src/utils/**/*.py" \
  -i "config/**/*.yaml" \
  -o context_modeling.txt
```
**Prompt Header:**
> "Focus on the Low-Level Logic & Calculation layer. I am modifying the neural network architecture in `src/models`."

### B. 任務：訓練流程與實驗管理 (Focus: Training Loop)
**情境**：調整 Epoch、Batch Size、Optimizer 調度、Checkpoint 存取。
```bash
# 生成訓練腳本、Manager 與 Dataset 的 Context
uvx gitingest . \
  -i "train.py" \
  -i "src/managers/**/*.py" \
  -i "src/models/lightning_modules/**/*.py" \
  -i "config/**/*.yaml" \
  -o context_training.txt
```
**Prompt Header:**
> "Focus on the High-Level Application layer. I am debugging the training loop and experiment orchestration."

### C. 任務：資料處理與管線 (Focus: Data IO & ETL)
**情境**：修改資料讀取器 (Dataset)、標準化邏輯、新增資料來源。
```bash
# 生成 Dataset、標準化與相關工具的 Context
uvx gitingest . \
  -i "src/datasets/**/*.py" \
  -i "src/standardization.py" \
  -i "src/managers/data_manager.py" \
  -i "src/utils/data_type.py" \
  -o context_data.txt
```
**Prompt Header:**
> "Focus on the Data IO & Collection layer. I am working on data loading, standardization, and preprocessing logic."

### D. 任務：推論與部署 (Focus: Inference)
**情境**：將模型導出為 ONNX、撰寫預測腳本、整合應用程式。
```bash
# 生成推論腳本、模型定義與匯出工具
uvx gitingest . \
  -i "predict.py" \
  -i "inference_onnx.py" \
  -i "export_onnx.py" \
  -i "src/managers/**/*.py" \
  -o context_inference.txt
```
**Prompt Header:**
> "Focus on the Inference & Application Functionality. I am working on model deployment and prediction pipelines."

---

## 3. 全局設定建議 (Global Best Practices)

1. **始終使用 `.gitingestignore`**: 確保 `logs/`, `.git/`, `assets/` 等雜訊已被全域排除 (參考 `context_strategy.md`)。
2. **動態調整**: 如果發現 AI 缺少某個檔案的資訊 (例如在寫 Data Loader 時突然需要看 `config` 裡的參數)，請手動將該檔案內容貼上，或重新執行指令加入該路徑。
3. **Token 預算**: 
   - **Gemini 1.5 Pro**: 可容納幾乎整個專案 (`gitingest .`)。
   - **GPT-4o / Claude 3.5 Sonnet**: 建議使用上述的切片模式，保持 Context 精簡以提升準確度。
