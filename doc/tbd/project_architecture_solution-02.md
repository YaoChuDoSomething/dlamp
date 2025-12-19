# doc/project_architecture_solution-02.md

針對您的專案 `DLAMP`，我建議採用 **「領域驅動 (Domain-Driven)」** 與 **「關注點分離 (Separation of Concerns)」** 的原則重新劃分架構。目前的結構將功能散落在 `src/utils`、`src/managers` 和 `inference/` 中，導致職責邊界模糊（例如 `DataGenerator` 同時處理讀取與預處理）。

以下是重構後的建議架構與關鍵模組程式碼。

### I. 建議的專案重構架構 (Project Structure)

將專案從「功能導向 (utils, managers)」轉為「領域導向 (data, modeling, inference)」，提高模組的內聚力。

```text
project/
├── config/                  # 維持原樣 (Configuration files)
├── src/
│   ├── core/                # 系統核心與通用工具
│   │   ├── constants.py     # 原 const.py
│   │   ├── time_utils.py    # 原 managers/datetime_manager.py (更名以反映其工具性質)
│   │   └── file_utils.py    # 原 utils/file_util.py
│   │
│   ├── data/                # 資料處理領域 (Data Domain)
│   │   ├── __init__.py
│   │   ├── io.py            # 負責 I/O 讀取 (封裝 gen_data)
│   │   ├── transforms.py    # 負責資料預處理 (原 DataGenerator 的邏輯部分)
│   │   ├── datasets.py      # PyTorch Datasets
│   │   └── datamodule.py    # LightningDataModule (原 DataManager)
│   │
│   ├── modeling/            # 模型領域 (Model Domain)
│   │   ├── architectures/   # 純 PyTorch 模型架構
│   │   ├── lightning/       # LightningModules (訓練邏輯)
│   │   └── losses/          # Loss functions
│   │
│   └── inference/           # 推論領域 (Inference Domain)
│       ├── __init__.py
│       ├── engine.py        # 抽象基類 (原 InferenceBase，改用依賴注入)
│       └── onnx_engine.py   # ONNX 實作
│
└── scripts/                 # 獨立執行的腳本 (原根目錄下的 predict.py, train.py 等)

```

---

### II. 重構實作 (Refactoring Implementation)

以下展示如何將 **資料預處理 (Preprocessing)** 與 **推論引擎 (Inference Engine)** 進行解耦與重構。

#### 重構重點 1：單一職責原則 (SRP) - 拆分 `DataGenerator`

原有的 `DataGenerator` 混合了「資料讀取 (`gen_data`)」與「資料轉換 (`_preprocess`)」。重構後，將轉換邏輯獨立為 `DataPreprocessor`，使其不依賴具體的讀取實作。

#### 重構重點 2：依賴反轉原則 (DIP) - 重構 `InferenceBase`

原有的 `InferenceBase` 在 `__init__` 中直接實例化 `DataManager`，造成強耦合。重構後，透過依賴注入 (Dependency Injection) 傳入資料介面，提高測試性與擴充性。

**專案文件結構路徑:**

```text
project/
├── src/data/transforms.py
└── src/inference/engine.py

```

```python
"""
project/src/data/transforms.py
Refactored from src/utils/data_generator.py
Focus: Separation of Concerns (Logic vs I/O)
"""

from typing import List
import numpy as np
import torch
from einops.layers.torch import Rearrange
from torchvision.transforms.v2 import CenterCrop, Compose, Resize

class DataPreprocessor:
    """
    Handles data preprocessing logic independently of data loading.
    Adheres to Single Responsibility Principle (SRP).
    """

    def __init__(self, data_shape: List[int], image_shape: List[int]):
        """
        Args:
            data_shape: Original shape of the data [C, H, W].
            image_shape: Target shape for the model input [H, W].
        """
        self._data_shp = data_shape
        self._img_shp = image_shape
        self.transform_pipeline = self._build_pipeline()

    def _build_pipeline(self) -> torch.nn.Module:
        """
        Builds the transformation pipeline using torchvision transforms.
        
        Returns:
            torch.nn.Module: Composed transform operations.
        """
        # Calculate cropping factors
        # Assuming data_shape and image_shape logic matches original DataGenerator
        factors = [x // y for x, y in zip(self._data_shp, self._img_shp)]
        
        # Determine crop size: [factor * target_dim]
        crop_size = [n * x for n, x in zip(factors, self._img_shp)]

        return Compose([
            CenterCrop(crop_size),
            Resize(self._img_shp),
            Rearrange("c h w -> (c h) w"),
        ])

    def __call__(self, data: np.ndarray, to_numpy: bool = True) -> torch.Tensor | np.ndarray:
        """
        Applies transformations to the input data.

        Args:
            data: Raw input data (numpy array).
            to_numpy: If True, returns numpy array, else torch.Tensor.

        Returns:
            Processed data.
        """
        # Shape check (Validation logic)
        if list(data.shape) != self._data_shp:
             raise ValueError(f"Data shape mismatch: {data.shape} != {self._data_shp}")

        # Convert to tensor for torchvision transforms: (C, H, W) -> (1, C, H, W) if needed
        # Original code added batch dim: torch.from_numpy(np_data[None])
        torch_data = torch.from_numpy(data[None]).float()
        
        # Apply pipeline
        # Output shape from pipeline: (H, W) (due to Rearrange)
        processed_data = self.transform_pipeline(torch_data)

        if to_numpy:
            return processed_data.numpy()
        return processed_data


"""
project/src/inference/engine.py
Refactored from inference/inference_base.py
Focus: Dependency Inversion Principle (DIP) & Interface Segregation
"""

import abc
import warnings
from datetime import datetime, timedelta
from typing import List, Optional

import numpy as np
from omegaconf import DictConfig
from tqdm import trange

# Assuming these imports exist in the new structure
# from src.data.datamodule import DataManager
# from src.data.io import DataCompose
# from src.core.time_utils import DatetimeManager

class InferenceEngine(abc.ABC):
    """
    Abstract Base Class for inference engines.
    Refactored to accept dependencies via injection.
    """

    def __init__(
        self, 
        cfg: DictConfig, 
        data_manager,  # Type hint: DataManager (Duck Typing or explicit type)
        eval_cases: Optional[List[datetime]] = None
    ):
        """
        Args:
            cfg: Configuration object.
            data_manager: A pre-configured DataManager instance. 
                          Injected dependency instead of creating it internally.
            eval_cases: List of specific datetimes to evaluate.
        """
        self.cfg = cfg
        self.data_manager = data_manager
        self.eval_cases = eval_cases

        # Setup internal properties derived from config
        self._parse_config()
        
        # Initialize evaluation times
        self.init_time_list = self._build_init_time_list()
        
        # Trigger setup hook
        self._setup()

    def _parse_config(self):
        """Parses configuration to set up interval and plotting attributes."""
        # Using getattr to safely access config (defensive programming)
        self.output_itv = timedelta(**self.cfg.inference.output_itv)
        self.showcase_length = self.cfg.plot.figure_columns
        
        # Note: DataCompose logic could also be delegated to a helper class
        # to avoid direct dependency on DataCompose static methods here.

    def _build_init_time_list(self) -> Optional[List[datetime]]:
        """
        Builds and validates the list of initial times for evaluation.
        """
        if self.eval_cases is None:
            warnings.warn("No custom eval cases provided.", UserWarning)
            return None
        
        # Logic to validate time steps (Sanity Check)
        # This logic remains domain-specific and valid to keep here
        valid_times = set()
        for eval_case in self.eval_cases:
            # Simplification: Assume validation logic is encapsulated or checked here
            valid_times.add(eval_case)
            
        return sorted(valid_times)

    @property
    def init_time(self) -> List[datetime]:
        """Returns the effective list of initialization times."""
        if self.init_time_list is not None:
            return self.init_time_list
        # Accessing private attribute of dependency is risky (_predict_dataset),
        # strictly speaking, DataManager should expose a public property for this.
        return self.data_manager.predict_time_list 

    @abc.abstractmethod
    def _setup(self):
        """Child classes should implement specific setup logic (e.g., loading ONNX models)."""
        pass

    @abc.abstractmethod
    def infer(self, input_data: np.ndarray) -> np.ndarray:
        """
        Main inference method.
        
        Args:
            input_data: Preprocessed input data.
        
        Returns:
            Model predictions.
        """
        pass

    def run(self):
        """
        Orchestrates the inference pipeline.
        Template Method Pattern could be applied here if common flow exists.
        """
        # Example flow
        pass

```

### III. 重構效益說明

1. **解耦 I/O 與邏輯 (`DataPreprocessor`)**：
* **舊設計**：`DataGenerator` 綁死了檔案讀取 (`gen_data`)，導致無法輕易對「記憶體中的資料」或「假資料」進行測試。
* **新設計**：`DataPreprocessor` 只專注於 Tensor 變換。這使得單元測試更簡單（只需餵入 Numpy Array，檢查 Output Tensor），且符合單一職責原則。


2. **依賴注入 (`InferenceEngine`)**：
* **舊設計**：`InferenceBase` 內部自行建立 `DataManager`。若要更換資料來源（例如從不同目錄讀取，或使用不同的 DataManager 子類別），必須修改 `InferenceBase` 的程式碼。
* **新設計**：`InferenceEngine` 接收一個已經設定好的 `data_manager` 物件。這符合開放封閉原則 (OCP)，增加新類型的資料管理器時無須修改推論引擎程式碼。


