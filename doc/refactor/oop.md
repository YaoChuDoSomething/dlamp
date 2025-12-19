# doc/refactor/oop.md

以下列出物件導向程式設計 (OOP) 的核心架構概念與設計原則，旨在建立高內聚、低耦合 (High Cohesion, Low Coupling) 的系統。

### I. OOP 四大核心支柱 (The Four Pillars)

這四個概念是 OOP 的基礎，定義了物件如何互動與存儲資料。

1. **封裝 (Encapsulation)**
* **定義**：將資料 (Attributes) 與操作資料的方法 (Methods) 捆綁在一起，並隱藏內部實作細節。
* **目的**：保護物件狀態，僅透過公開介面 (Public Interface) 進行互動，降低外部干擾。
* **實作**：在 Python 中使用 `_` (protected) 或 `__` (private) 前綴，以及 `@property` 裝飾器。


2. **繼承 (Inheritance)**
* **定義**：子類別 (Child Class) 繼承父類別 (Parent Class) 的屬性與方法。
* **目的**：程式碼重用 (Code Reusability) 與建立層級關係 (`is-a` relationship)。
* **注意**：避免過度深層的繼承樹，這會導致「脆弱基類問題 (Fragile Base Class Problem)」。


3. **多型 (Polymorphism)**
* **定義**：不同類別的物件可以透過相同的介面進行操作，但表現出不同的行為。
* **目的**：增加系統的彈性與可擴充性。
* **實作**：方法覆寫 (Method Overriding) 或 Python 的鴨子型別 (Duck Typing)。


4. **抽象 (Abstraction)**
* **定義**：隱藏複雜的實作邏輯，僅暴露出必要的操作介面。
* **目的**：降低系統複雜度，使開發者專注於高層次邏輯。
* **實作**：使用抽象基類 (Abstract Base Classes, `abc` 模組) 定義介面規範。



---

### II. SOLID 設計原則

SOLID 是物件導向設計的五大原則，用於解決架構腐化問題。

1. **單一職責原則 (SRP - Single Responsibility Principle)**
* **原則**：一個類別應該只有一個改變的理由 (One reason to change)。
* **應用**：將資料讀取、邏輯處理、報告輸出拆分為不同的類別。


2. **開放封閉原則 (OCP - Open/Closed Principle)**
* **原則**：軟體實體應該對擴展開放，對修改封閉。
* **應用**：透過繼承或策略模式 (Strategy Pattern) 增加新功能，而不是修改現有的原始碼。


3. **里氏替換原則 (LSP - Liskov Substitution Principle)**
* **原則**：子類別必須能夠替換掉父類別，且不影響程式的正確性。
* **應用**：子類別不應改變父類別的預期行為 (例如：父類別方法回傳 float，子類別不應回傳 None 或拋出異常)。


4. **介面隔離原則 (ISP - Interface Segregation Principle)**
* **原則**：客戶端不應被迫依賴它們不使用的方法。
* **應用**：建立多個專門的小介面，而非一個通用的大介面 (Fat Interface)。


5. **依賴反轉原則 (DIP - Dependency Inversion Principle)**
* **原則**：高層模組不應依賴低層模組，兩者都應依賴於抽象。
* **應用**：使用依賴注入 (Dependency Injection)，針對介面 (`Interface` 或 `ABC`) 寫程式，而非針對具體實作 (`Concrete Class`)。



---

### III. 架構最佳實踐 (Architectural Best Practices)

1. **組合優於繼承 (Composition over Inheritance)**
* 優先使用物件組合 (`has-a` 關係) 來擴展功能，而非繼承 (`is-a` 關係)。這能避免類別爆炸並提高靈活性。


2. **關注點分離 (Separation of Concerns)**
* 將系統劃分為互不重疊的部分，例如 MVC (Model-View-Controller) 或分層架構 (Layered Architecture)。


3. **DRY 原則 (Don't Repeat Yourself)**
* 抽象化重複的邏輯，避免維護多份相同的程式碼。



---

### IV. Python 實作範例

以下範例展示如何運用 **抽象 (Abstraction)**、**多型 (Polymorphism)** 以及 **依賴反轉 (DIP)** 來設計一個可擴充的氣象資料處理架構。

**專案結構路徑:**

```text
project/
└── weather_system.py

```

```python
"""
project/weather_system.py
"""

from abc import ABC, abstractmethod
from typing import List
import numpy as np

class WeatherDataSource(ABC):
    """
    Abstract Base Class for weather data sources.
    Defines the contract that all concrete data sources must follow.
    """

    @abstractmethod
    def fetch_temperature(self, lat: float, lon: float, date: np.datetime64) -> float:
        """
        Retrieves temperature data for a specific location and time.

        Args:
            lat: Latitude.
            lon: Longitude.
            date: The target date using numpy.datetime64.

        Returns:
            Temperature in Kelvin.
        """
        pass

class GFSProvider(WeatherDataSource):
    """
    Concrete implementation for GFS (Global Forecast System) data.
    """

    def fetch_temperature(self, lat: float, lon: float, date: np.datetime64) -> float:
        # Simulation of fetching GFS data
        # In production, this would connect to an API or read a GRIB file.
        print(f"Fetching GFS data for {date} at ({lat}, {lon})")
        return 295.15

class ERA5Provider(WeatherDataSource):
    """
    Concrete implementation for ERA5 reanalysis data.
    """

    def fetch_temperature(self, lat: float, lon: float, date: np.datetime64) -> float:
        # Simulation of fetching ERA5 data
        print(f"Fetching ERA5 data for {date} at ({lat}, {lon})")
        return 294.88

class WeatherAnalyzer:
    """
    High-level module that depends on abstraction (WeatherDataSource),
    not concrete classes. This adheres to the Dependency Inversion Principle (DIP).
    """

    def __init__(self, data_source: WeatherDataSource):
        """
        Dependency Injection happens here.
        
        Args:
            data_source: Any object that implements the WeatherDataSource interface.
        """
        self.data_source = data_source

    def analyze_heatwave(self, locations: List[tuple], date: np.datetime64) -> List[bool]:
        """
        Analyzes if specific locations are experiencing a heatwave (> 300K).
        """
        results = []
        for lat, lon in locations:
            temp = self.data_source.fetch_temperature(lat, lon, date)
            is_heatwave = temp > 300.0
            results.append(is_heatwave)
        return results

# --- Usage Example ---
if __name__ == "__main__":
    # Define a date
    target_date = np.datetime64('2025-06-26')
    locations = [(25.03, 121.56), (35.68, 139.69)] # Taipei, Tokyo

    # 1. Use GFS Source
    # We can switch providers easily without changing the Analyzer logic (OCP).
    gfs = GFSProvider()
    analyzer_gfs = WeatherAnalyzer(gfs)
    print("GFS Results:", analyzer_gfs.analyze_heatwave(locations, target_date))

    # 2. Use ERA5 Source
    era5 = ERA5Provider()
    analyzer_era5 = WeatherAnalyzer(era5)
    print("ERA5 Results:", analyzer_era5.analyze_heatwave(locations, target_date))

```

