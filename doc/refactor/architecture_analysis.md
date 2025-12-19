# 軟體架構分析與重構建議

本文件依照 `doc/refactor/oop.md` 的物件導向設計原則，分析 `dlamp-tw` 專案目前的架構優缺點，並提出三項重構方案。

## 1. 目前專案架構分析

經過對 `train.py`, `predict.py`, `src/managers/data_manager.py` 以及 `inference/inference_base.py` 等核心檔案的分析，總結目前的架構狀況如下：

### 優點 (Pros)

1.  **配置管理完善**：使用 `Hydra` 和 `OmegaConf` 進行組態管理 (`config/`)，將超參數與程式邏輯分離，符合關注點分離 (Separation of Concerns) 的部分精神。
2.  **模組化結構**：專案結構清晰 (`src/models`, `src/managers`, `src/datasets`)，高層次的模組劃分明確。
3.  **使用抽象基類**：`InferenceBase` 繼承自 `abc.ABC`，定義了推論流程的介面 (`infer`, `_setup`)，符合抽象 (Abstraction) 原則，為多型提供了基礎。

### 缺點 (Cons)

1.  **違反依賴反轉原則 (DIP Violation)**：
    *   **高層依賴低層**：`InferenceBase` 在 `__init__` 中直接實例化 `DataManager` (`self.data_manager = DataManager(...)`)。這意味著抽象的推論層直接依賴於具體的資料管理實作。
    *   **難以測試**：由於直接在內部 `new` 物件，無法輕易替換成 Mock 物件進行單元測試。

2.  **高耦合與 God Class 傾向**：
    *   `DataManager` 職責過重：它同時負責了各種階段 (fit, validate, test, predict) 的設定、資料生成 (`DataGenerator`)、時間管理 (`DatetimeManager`) 以及具體 Dataset (`CustomDataset`) 的創建。
    *   **硬編碼依賴**：`DataManager` 的 `_setup` 方法中硬編碼了回傳 `CustomDataset`。若未來需要加入不同類型的 Dataset（例如針對不同模型的資料格式），將必須修改 `DataManager` 的原始碼，違反了開放封閉原則 (OCP)。

3.  **缺乏依賴注入 (Lack of Dependency Injection)**：
    *   類別內部的依賴物件（如 `DatetimeManager`, `DataGenerator`）多在 `__init__` 中自行創建，導致類別之間的耦合度極高，降低了系統的靈活性與可重用性。

---

## 2. 重構解決方案

針對上述缺點，提出以下三項重構方案，旨在降低耦合度、提高可測試性與擴充性。

### 方案一：引入依賴注入 (Dependency Injection)

**目標**：解決 DIP 違反問題，解耦 `InferenceBase` 與 `DataManager`。

**實作建議**：
*   修改 `InferenceBase` 的建構子，不再自行創建 `DataManager`，而是透過參數傳入（注入）。
*   在 `predict.py` (Composition Root) 中負責組裝這些物件。

**重構前 (`inference/inference_base.py`)**:
```python
class InferenceBase(metaclass=abc.ABCMeta):
    def __init__(self, cfg: DictConfig, ...):
        # ...
        self.data_manager = DataManager(...) # 直接依賴
```

**重構後**:
```python
class InferenceBase(metaclass=abc.ABCMeta):
    def __init__(self, data_manager: IDataManager, cfg: DictConfig, ...):
        self.data_manager = data_manager # 依賴注入
```

**優點**：大幅降低耦合，易於測試（可注入假資料管理器）。

### 方案二：抽象工廠模式 (Abstract Factory Pattern)

**目標**：解決 `DataManager` 違反 OCP 的問題，使其能彈性創建不同類型的 Dataset。

**實作建議**：
*   定義一個 `DatasetFactory` 介面。
*   `DataManager` 依賴於 `DatasetFactory` 而非具體的 `CustomDataset`。
*   根據不同的模型需求，實作具體的工廠（例如 `PanguDatasetFactory`, `GraphCastDatasetFactory`）。

**程式碼示意**:
```python
class DatasetFactory(ABC):
    @abstractmethod
    def create_dataset(self, stage: str, **kwargs) -> Dataset:
        pass

class DataManager(L.LightningDataModule):
    def __init__(self, dataset_factory: DatasetFactory, ...):
        self.dataset_factory = dataset_factory

    def _setup(self, stage: str):
        # 委託工廠創建，不再 hardcode
        return self.dataset_factory.create_dataset(stage, ...)
```

**優點**：新增資料集類型時不需修改 `DataManager`，符合 OCP。

### 方案三：策略模式 (Strategy Pattern) 應用於資料生成

**目標**：將 `DataGenerator` 與 `DatetimeManager` 的邏輯抽象化，使 `DataManager` 更專注於 Lightning 的生命週期管理。

**實作建議**：
*   將資料生成的邏輯（如 `yield_data`）封裝為 `DataStrategy`。
*   將時間管理的邏輯封裝為 `TimeStrategy`。
*   `DataManager` 透過組合 (Composition) 使用這些策略，而非在內部實作細節。

**效益**：如果未來需要改變資料讀取來源（例如從不同格式的檔案、或即時 API），只需抽換策略物件，而不影響主要的訓練/推論流程。

---

## 總結

目前的架構雖然功能完整且模組化，但在物件之間的**依賴關係**上處理得不夠靈活。透過引入**依賴注入**作為第一步，可以立即獲得測試與維護上的效益。進一步引入**工廠模式**與**策略模式**，則能確保系統在未來面對新模型或新資料格式時，仍能保持架構的穩固與彈性。
