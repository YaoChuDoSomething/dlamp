# AI/ML 實作課程：模型訓練原理與架構 (Theory of Model Training)

> **適用對象**：大學理工科系二年級學生
> **先備知識**：基礎微積分 (梯度)、矩陣運算 (線性代數)、機率統計基礎

本課程將深入探討透過深度學習進行數值天氣預報 (Numeric Weather Prediction, NWP) 的核心數學理論與架構設計。不同於傳統透過求解納維-斯托克斯方程 (Navier-Stokes Equations) 的動力模式，AI 氣象模式是透過「數據驅動 (Data-Driven)」的方式，學習大氣物理的演變規律。

---

## 1. 問題定義：從物理到統計 (Problem Formulation)

天氣預報在本質上是一個**初始值問題 (Initial Value Problem)**。

### 1.1 傳統動力模式 vs. AI 模式
*   **動力模式**: 已知物理方程 $\frac{\partial \mathbf{X}}{\partial t} = \mathcal{F}(\mathbf{X})$，透過數值積分求解下一時刻的狀態。
*   **AI 模式**: 未知 $\mathcal{F}$，但在擁有大量歷史觀測數據 $\{(\mathbf{X}_t, \mathbf{X}_{t+\Delta t})\}$ 的情況下，試圖尋找一個參數化的函數 $NeuralNet_\theta$ 來逼近 $\mathcal{F}$。

$$ \theta^* = \arg\min_\theta \mathbb{E}_{(\mathbf{X}, \mathbf{Y}) \sim \mathcal{D}} [ \mathcal{L}(NeuralNet_\theta(\mathbf{X}), \mathbf{Y}) ] $$

其中 $\mathcal{L}$ 為損失函數 (Loss Function)，$\theta$ 為模型參數 (Weights)。

---

## 2. 核心架構：視覺變換器 (Vision Transformer, ViT)

本專案採用的骨幹網路為 **Pangu-Weather**，其核心為 **Swin Transformer**。這是一種將 Transformer 應用於二維圖像處理的主流架構。

### 2.1 為什麼不用 CNN (卷積神經網路)?
傳統 CNN (如 ResNet) 的感受野 (Receptive Field) 隨層數線性增長，捕捉**長距離依賴 (Long-range Dependency)** 的能力較弱。
*   *氣象意義*: 台灣的天氣可能受到遠在數千公里外的颱風或高壓系統影響。Transformer 的 **自注意力機制 (Self-Attention)** 能夠直接計算圖面上任意兩點的關聯強度，無論距離多遠。

### 2.2 3D Earth-Specific Positional Bias
由於地球是球體，傳統的 2D 圖像處理會面臨經緯度變形的問題。Pangu-Weather 引入了針對地球幾何特性的**位置編碼 (Positional Embedding)**，讓模型理解：
1.  **緯度特性**: 赤道與極地的網格面積不同。
2.  **高度分層**: 大氣垂直結構 (例如 850hPa vs 500hPa) 具有強烈的物理關聯。模型輸入形狀為 $(C \times 13 \times H \times W)$，將不同氣壓層視為 3D 體積數據進行處理。

---

## 3. 生成對抗與擴散模型 (Generative & Diffusion Models)

為了捕捉極端天氣 (Extreme Weather) 與其隨機性 (Stochasticity)，本專案實驗性地引入了 **DDPM (Denoising Diffusion Probabilistic Models)**。

### 3.1 為什麼需要機率生成模型？
傳統回歸模型 (Regression, e.g., MSE Loss) 傾向於預測「平均值」。
*   *後果*: 預測出來的颱風結構常常是模糊 (Blurry) 的，因為這是多種可能路徑的平均。
*   *生成模型*: 目標是學習數據的**分佈 (Distribution)** $p_{data}(\mathbf{X})$，而不僅僅是期望值。這讓我們能生成 **銳利且保有物理細節** 的高解析度預報。

### 3.2 擴散過程 (Forward Process)
假設真實的大氣狀態為 $\mathbf{x}_0$，我們逐步加入高斯雜訊 $\epsilon$，直到變成純雜訊 $\mathbf{x}_T$：
$$ q(\mathbf{x}_t | \mathbf{x}_{t-1}) = \mathcal{N}(\mathbf{x}_t; \sqrt{1-\beta_t}\mathbf{x}_{t-1}, \beta_t \mathbf{I}) $$

### 3.3 逆向去噪 (Reverse Denoising)
訓練一個神經網路 $\epsilon_\theta(\mathbf{x}_t, t)$ 來預測雜訊。推論時，從純雜訊開始，一步步扣除預測出的雜訊，還原出清晰的天氣圖：
$$ \mathbf{x}_{t-1} = \frac{1}{\sqrt{\alpha_t}} (\mathbf{x}_t - \frac{1-\alpha_t}{\sqrt{1-\bar{\alpha}_t}} \epsilon_\theta(\mathbf{x}_t, t)) + \sigma_t \mathbf{z} $$

這就像是從一團混亂的隨機訊號中，透過物理規律的引導，逐漸雕刻出未來的氣象場。

---

## 4. 最佳化目標 (Optimization Landscape)

### 4.1 損失函數 (Loss Functions)
1.  **L1 / L2 Loss (MAE/MSE)**:
    *   用途: 確保大尺度場 (如高壓、低壓位置) 準確。
    *   缺點: 容易產生平滑效應，丟失高頻細節 (如鋒面結構)。
2.  **SSIM / Spectral Loss**:
    *   用途: 在頻域上進行約束，確保能量譜密度 (Power Spectral Density) 符合大氣湍流理論 (例如 Kolmogorov -5/3 律)，讓生成的風場具有合理的物理擾動。

### 4.2 梯度下降與收斂
訓練過程中，我們透過 **AdamW** 優化器進行權重更新。
*   **Warmup Strategy**: 訓練初期先線性增加學習率，避免模型在參數尚未穩定時掉入局部極小值 (Local Minima)。
*   **Cosine Annealing**: 後期緩慢降低學習率，讓模型微調參數，收斂至更平坦的極值區 (Flatter Minima)，提高泛化能力 (Generalization)。

---

## 5. 總結與應用 (Summary)

透過這個訓練流程，AI 學習到的不僅僅是圖像的紋理，而是潛藏在數據背後的大氣動力學 (Atmospheric Dynamics)。
*   **输入**: 過去的氣象狀態。
*   **核心**: Transformer 捕捉長距離關聯，Diffusion 捕捉隨機細節。
*   **输出**: 未來大氣狀態的機率分佈。

這使得 AI 天氣預報在速度上比傳統數值模式快上 1000 倍以上 (inference takes seconds vs. hours)，為即時災害預警提供了全新的可能性。
