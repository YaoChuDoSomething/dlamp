# 專案架構文件 (Project Architecture)

本文件概述 **Python 氣象 AI/ML 專案** 的整體架構設計。專案採用分層架構 (Layered Architecture)，並結合現代化的開發工具 (Hydra, PyTorch Lightning) 以確保程式碼的可維護性與擴充性。

## 1. 架構總覽 (Architecture Overview)

專案主要分為四大核心層級，各層級職責分明，透過清晰的介面進行互動：

| 層級 (Layer) | 主要職責 (Responsibilities) | 關鍵組件 (Key Components) |
| :--- | :--- | :--- |
| **資料層 (Data Layer)** | 資料獲取、前處理、標準化、DataLoader 封裝 | `src/managers`, `src/datasets`, `src/standardization.py` |
| **模型層 (Model Layer)** | 神經網路架構定義、物理約束實作 | `src/models/architectures`, `src/models/builders` |
| **訓練層 (Training Layer)** | 訓練迴圈、優化器設定、Callbacks (Checkpoint, EarlyStop) | `src/models/lightning_modules`, `train.py` |
| **推論層 (Inference Layer)** | 滾動式預測、集成預報、後處理 | `inference/`, `predict.py` |
| **基礎設施 (Infrastructure)** | 設定檔管理、日誌記錄、輔助工具 | `config/`, `src/utils`, `src/const.py` |

---

## 2. 目錄結構 (Directory Structure)

```plaintext
.
├── config/                 # Hydra 設定檔中心
│   ├── data/               # 資料來源與參數設定
│   ├── model/              # 模型架構超參數
│   ├── lightning/          # Trainer, Callbacks 設定
│   └── predict.yaml        # 推論專用設定
├── src/                    # 原始碼核心
│   ├── managers/           # 高階管理器 (DataManager, DatetimeManager)
│   ├── models/             # 模型相關實作
│   │   ├── architectures/  # 具體網路架構 (SFNO, GraphCast)
│   │   ├── builders/       # 模型建構工廠
│   │   └── lightning_modules/ # LightningModule 封裝
│   ├── datasets/           # PyTorch Dataset 實作
│   ├── standardization.py  # 資料標準化/還原邏輯
│   └── utils/              # 通用工具函式
├── inference/              # 推論引擎與相關邏輯
├── doc/                    # 專案文件
├── train.py                # 訓練入口點 (Entry Point)
└── predict.py              # 推論入口點 (Entry Point)
```

---

## 3. 核心組件詳解 (Core Components)

### 3.1 資料層 (Data Layer)
負責將原始氣象資料 (NetCDF, GRIB) 轉換為模型可讀取的 Tensor 格式。
*   **DataManager** (`src/managers/data_manager.py`): 作為資料層的 Facade，統籌資料的分割 (Train/Val/Test) 與 DataLoader 的建立。
*   **Standardization**: 處理變數的 Z-score 標準化與反標準化，確保模型輸入數值穩定。
*   **DatetimeManager** (`src/managers/datetime_manager.py`): 處理氣象資料複雜的時間序列邏輯（如初始化時間、預報時效）。

### 3.2 模型層 (Model Layer)
專注於神經網路的數學結構與計算圖。
*   **Architectures** (`src/models/architectures`): 實作具體的模型結構，例如 Fourier Neural Operator (SFNO) 或 Graph Neural Networks。
*   **Builders**: 使用工廠模式 (Factory Pattern) 根據設定檔動態建立模型實例。

### 3.3 訓練層 (Training Layer)
利用 **PyTorch Lightning** 封裝訓練邏輯，解耦「模型定義」與「訓練工程」。
*   **LightningModule** (`src/models/lightning_modules`): 定義 `training_step`, `validation_step`, 以及優化器 (Optimizer) 的配置。
*   **Configuration**: 透過 `config/train_*.yaml` 彈性調整 Batch Size, Learning Rate, Epochs 等參數。

### 3.4 推論層 (Inference Layer)
*   **Inference Engine** (`inference/`): 支援單步預測與自回歸 (Auto-regressive) 滾動預測。
*   **Predict Pipeline**: `predict.py` 負責載入 Checkpoint，執行推論，並將輸出轉存為 NetCDF 或繪製成圖。

---

## 4. 設計原則 (Design Principles)

1.  **依賴注入 (Dependency Injection)**: 透過 Hydra 設定檔注入參數，減少 Hardcode，提高測試便利性。
2.  **關注點分離 (Separation of Concerns)**: 資料處理、模型架構、訓練流程彼此獨立，修改一方不影響他方。
3.  **可重現性 (Reproducibility)**: 所有實驗參數皆由 Config 檔案控制，確保實驗結果可被重現。

## 5. 開發流程 (Workflows)

### 新增模型架構
1.  在 `src/models/architectures/` 新增模型類別。
2.  在 `src/models/builders/` 註冊新的 Builder。
3.  在 `config/model/` 新增對應的 YAML 設定。

### 調整訓練參數
1.  修改 `config/train_*.yaml` 或透過 CLI 覆寫參數：
    `python train.py model.lr=0.001 trainer.max_epochs=50`
