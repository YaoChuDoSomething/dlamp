# AI/ML 實作課程：推論與不確定性 (Inference & Uncertainty)

> **適用對象**：大學理工科系二年級學生
> **先備知識**：機率統計 (馬可夫鏈)、數值分析 (誤差傳遞)、線性代數

在數值天氣預報中，「推論 (Inference)」不僅僅是執行模型，更是一場與「混沌 (Chaos)」的對抗。本章節探討 AI 模型如何進行時間序列預測，以及我們如何量化預報的不確定性。

---

## 1. 遞迴預測與誤差傳遞 (Recursive Prediction)

AI 氣象模式通常採用 **自回歸 (Autoregressive)** 的方式進行預測。這可以用 **馬可夫鏈 (Markov Chain)** 的概念來近似：

$$ P(\mathbf{X}_{t+1} | \mathbf{X}_t, \mathbf{X}_{t-1}, \dots, \mathbf{X}_0) \approx P(\mathbf{X}_{t+1} | \mathbf{X}_t) $$

也就是說，我們假設未來的狀態僅取決於當前的狀態。

### 1.1 誤差累積 (Error Accumulation)
假設模型 $F$ 在每一步的預測誤差為 $\epsilon$，即 $\hat{\mathbf{X}}_{t+1} = F(\mathbf{X}_t) + \epsilon_t$。
當我們進行多步預測時：
1.  Step 1: $\hat{\mathbf{X}}_1 = F(\mathbf{X}_0) + \epsilon_0$
2.  Step 2: $\hat{\mathbf{X}}_2 = F(\hat{\mathbf{X}}_1) + \epsilon_1 = F(F(\mathbf{X}_0) + \epsilon_0) + \epsilon_1$

透過泰勒展開 (Taylor Expansion)，我們可以觀察到誤差是如何被放大的：
$$ \hat{\mathbf{X}}_2 \approx F(F(\mathbf{X}_0)) + \mathbf{J}_F \cdot \epsilon_0 + \epsilon_1 $$

其中 $\mathbf{J}_F$ 是模型 $F$ 的雅可比矩陣 (Jacobian Matrix)。如果 $\mathbf{J}_F$ 的特徵值大於 1，初始的微小誤差 $\epsilon_0$ 將隨時間呈指數級放大。這在動力系統中稱為 **李雅普諾夫指數 (Lyapunov Exponent)** 為正，也就是俗稱的 **蝴蝶效應 (Butterfly Effect)**。

---

## 2. 邊界值問題 (Boundary Value Problem)

由於我們運行的是 **區域模式 (Limited Area Model)**，數學上這是一個 **初值邊界值問題 (Initial-Boundary Value Problem, IBVP)**。

### 2.1 數學描述
$$
\begin{cases}
\frac{\partial \mathbf{X}}{\partial t} = \mathcal{F}(\mathbf{X}) & \text{in } \Omega \times (0, T] \\
\mathbf{X}(\mathbf{s}, 0) = \mathbf{X}_0(\mathbf{s}) & \text{on } \Omega \text{ (Initial Condition)} \\
\mathbf{X}(\mathbf{s}, t) = \mathbf{G}(\mathbf{s}, t) & \text{on } \partial\Omega \times (0, T] \text{ (Boundary Condition)}
\end{cases}
$$

其中 $\Omega$ 是我們的預報區域 (台灣周圍)，$\partial\Omega$ 是區域邊界。

### 2.2 為什麼邊界很重要？
根據雙曲型偏微分方程 (Hyperbolic PDE) 的特性，資訊會沿著特徵線 (Characteristics) 傳播。如果邊界沒有正確的資訊流入 ($\mathbf{G}$)，錯誤會以聲速或重力波的速度從邊界向中心傳播，迅速汙染整個預報場。

在 AI 實作中，我們使用 `InferenceBase.inverse_boundary_swap` 強制將邊界的數值替換為全球模式 (Global Model) 的邊界條件，這在數學上對應於 **Dirichlet Boundary Condition** 的實作。

---

## 3. 系集預報 (Ensemble Forecasting)

由於大氣系統的混沌特性，單一確定性預報 (Deterministic Forecast) 在 3-5 天後幾乎不可信。解決方案是 **系集預報**：預測一系列可能的未來狀態，而非單一結果。

$$ P(\mathbf{Y} | \mathbf{X}) = \int P(\mathbf{Y} | \mathbf{Z}) P(\mathbf{Z} | \mathbf{X}) d\mathbf{Z} $$

### 3.1 傳統 vs. AI 系集
*   **傳統系集**: 擾動初始條件 (Perturbed Initial Conditions) 跑 50 次物理模式。運算成本極高。
*   **AI 系集 (本專案)**: 透過 **DDPM (擴散模型)** 或 **Dropout** 來取樣。
    *   在推論時，我們可以對 DDPM 進行多次採樣，每次生成一個略有不同的天氣場。這些場在統計上都符合大氣物理規律，但展現了不同的颱風路徑或降雨強度。

---

## 4. 實際應用案例 (Applications)

### 4.1 颱風路徑與強度預測 (Typhoon Track & Intensity)
*   **挑戰**: 傳統模式常低估颱風快速增強 (Rapid Intensification) 的速度。
*   **AI 優勢**: 透過學習大量的歷史衛星雲圖與雷達回波，AI 模式 (尤其是結合 Diffusion) 更能捕捉颱風眼牆的細微結構與非線性增強過程。

### 4.2 再生能源預測 (Renewable Energy)
*   **風能**: 預測海面風速場 (`U10m`, `V10m`) 對於離岸風電的發電量估算至關重要。
*   **太陽能**: 預測雲量與短波輻射 (`DSWRF`)。AI 能夠較好地處理雲層的生消過程，這是傳統參數化 (Parameterization) 最困難的部分。

---

## 5. 結論 (Conclusion)

AI 氣象預報不僅僅是「預測下一張圖」，它涉及了深刻的數學問題：
1.  **穩定性**: 如何在自回歸過程中抑制誤差放大？
2.  **一致性**: 如何在區域邊界與全球背景場之間保持物理一致？
3.  **不確定性**: 如何誠實地量化我們對未來無知的程度？

掌握這些原理，你們將不僅是 AI 工具的使用者，而是能夠改進下一代氣象模式的開發者。
