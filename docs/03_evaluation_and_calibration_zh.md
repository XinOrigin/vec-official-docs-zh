# 03. `.h5ad` 提交契约、官方指标公式与验证校准锚点

> 对应官方页面：`/challenge/evaluation`、`/challenge/baselines`

---

## 1. `.h5ad` 格式硬性契约（静默陷阱提示）

- **表达矩阵 `.X`**：2D `[n_cells, n_genes]`，`float32`，有限且**非负**，**必须已完成 `log1p` 对数归一化**（传入 raw counts 或未取 log 的归一化计数会**通过格式检查但静默得错分**！）。
- **基因列顺序 `var_names`**：必须与目标榜单对应的 `.genes.txt` 面板列表与顺序完全一致（线上不自动重排；仅本地 `score_h5ad.py` 支持 `--allow-reorder`）。
- **细胞类型 `obs["celltype"]`**：可选且会被官方评测**完全忽略**——每次评测都在留出集上运行统一的冻结分类器 `q(·)` 重新打标。
- **空间坐标 `obsm["spatial_3D"]`**：**T2 和 T3 必填**（形状 `(n_obs, >= 3)`，评测读取前 3 列且须全为有限值）。支持任意平移/旋转局部坐标（左右镜像手性为官方已知检测盲区）。T1 不读取空间字段。

---

## 2. 九大核心评估指标公式一览

### 通用表达与分布指标（`common/core_metrics.py`）
1. **DES (`de_score`) — 差异基因恢复率**：
   - 使用双侧 Mann-Whitney U 检验 + Benjamini-Hochberg FDR（`α = 0.05`）且满足效应量门槛 `|truē_g - ref̄_g| >= 0.25` 确定真实上/下调基因集合 `U_true, D_true`；
   - 按预测变化 `Δ_p = pred̄ - ref̄` 取最大/最小对应个数集合 `U_p, D_p`，计算重叠率 `overlap` 并扣除随机/均值锚点基线 `chance = max(overlap(+ref̄), overlap(-ref̄))`：  
     `DES = (overlap - chance) / (1 - chance)`。
2. **DCS (`de_direction`) — 偏相关表达方向**：
   - 在扣除基线均值 `rank(ref̄)` 影响后的秩变换偏相关：`DCS = (C_pt - C_pr * C_tr) / sqrt((1 - C_pr^2)(1 - C_tr^2))`。
3. **MMD (`mmd_u`) — 无偏多核 RBF 最大均值差异**：
   - 在基于真实目标单独拟合的 30 维主成分（PC）空间中（最多抽取 2,000 个细胞），以 `s ∈ {0.25, 0.5, 1, 2, 4} × γ₀` 多带宽高斯核计算无偏 MMD。
4. **CSS (`variogram`) — 细胞状态共变差（Variogram）**：
   - 随机抽取 20,000 对不同基因 `(i ≠ j)`，计算经验变差函数 `v(i, j) = E_cells |x_i - x_j|^0.5` 的均方误差。

### T2 3D 空间结构指标（`common/shape_metrics.py`、`T2/metrics.py`）
5. **SDD (`d2_shape`)**：在 2×10^5 对随机细胞点对上，按均方根（RMS）半径归一化后的成对欧氏距离分布 Wasserstein-1 距离 `W_1(D_2(pred), D_2(true))`。
6. **ODS (`occupancy_dice`)**：经中心化与 RMS 半径归一并旋转至 PCA 主轴后，在 `[-3, 3]` 范围 `16^3` 体素网格上取 4 种 `det = +1` 旋转符号翻转下的最大 Dice 系数。
7. **TSR (`scale_log_ratio`)**：空间尺度对数比 `log(rms(pred_C) / rms(true_C))`（双边指标，按绝对值 `|TSR|` 计分，越接近 `0` 越好）。
8. **NFS (`neighborhood_mmd`)**：对每个细胞的 15 近邻（15-NN）局部平均表达向量计算无偏 MMD。

### T3 扰动强度指标
9. **PSS (`severity_slope`)**：在真实 DE 基因子集上做过原点最小二乘斜率 `β = (Δ_t^DE · Δ_p^DE) / (Δ_t^DE · Δ_t^DE)`；若 `β > 0` 且 `R^2 > 0.01` 则 `PSS = log β`，否则计为 `undefined`（缺失/NaN 时该项 Skill 得 **0 分**）。同样按 `|PSS|` 计分。

---

## 3. 双曲 Skill 缩放公式与任务权重

每个原始指标 $m$ 都会通过参考锚点 `(Floor, Ceiling)` 映射到 `[0, 100]` 的榜单分（**Floor = 50，Ceiling = 100**）：
- 定义距离 $d(m)$：越大越好指标取 $m_{\text{ceil}} - m$；越小越好取 $m - m_{\text{ceil}}$；以 0 为中心的双边指标（`TSR` / `PSS`）先取绝对值再求 $|m| - |m_{\text{ceil}}|$；基线跨度 $d_{\text{floor}} = |m_{\text{ceil}} - m_{\text{floor}}|$（双边指标先取绝对值）。
- 归一化分数：$$\text{skill}(m) = 100 \times \min\left(\frac{d_{\text{floor}}}{d_{\text{floor}} + d(m)},\; 1\right)$$

各任务最终加权权重：
- **T1**：DES `25%` + DCS `25%` + MMD `30%` + CSS `20%`
- **T2**：表达变化 `25%`（DES `0.50` / DCS `0.50`）+ 细胞分布 `25%`（MMD `0.60` / CSS `0.40`）+ 组织形态 `25%`（SDD / ODS / TSR 各 `1/3`）+ 局部邻域 `25%`（NFS `1.0`）
- **T3**：响应基因恢复 `30%`（DES）+ 方向 `25%`（DCS）+ 扰动幅度 `25%`（PSS）+ 细胞分布 `20%`（MMD `0.60` / CSS `0.40`）

---

## 4. 5 张验证榜单 Floor / Ceiling 官方校准锚点

*(代码 `vec_docs_zh/reference.py` 已内置全部数值并经过单元测试：代入 Floor 严格得 `50.0`，Ceiling 严格得 `100.0`)*

| 验证榜 | 指标 | Floor | Ceiling |
|---|---|---:|---:|
| `T1:val` | `de_score` / `de_direction` | `0.0` / `0.0` | `0.8464` / `0.7901` |
| `T1:val` | `mmd_u` / `variogram` | `0.08359` / `0.005219` | `0.00406` / `0.000158` |
| `T2:embryo:val_interp` | `de_score` / `de_direction` | `0.0` / `0.0` | `0.8413` / `0.9185` |
| `T2:embryo:val_interp` | `d2_shape` / `occupancy_dice` / `scale_log_ratio` / `neighborhood_mmd` | `0.05306` / `0.7047` / `-0.3063` / `0.21105` | `0.00268` / `0.7661` / `0.0053` / `0.01128` |
| `T2:heart:val_extrap` | `d2_shape` / `occupancy_dice` / `scale_log_ratio` / `neighborhood_mmd` | `0.00933` / `0.7747` / `-0.268` / `0.07184` | `0.00342` / `0.9465` / `0.0074` / `0.0004` |
| `T2:heart:val_interp` | `d2_shape` / `occupancy_dice` / `scale_log_ratio` / `neighborhood_mmd` | `0.03079` / `0.6748` / `0.3284` / `0.05728` | `0.00412` / `0.8796` / `-0.0119` / `0.00432` |
| `T3:gata4` | `de_score` / `de_direction` / `severity_slope` | `0.0` / `0.0` / `-6.9078` | `0.8696` / `0.9247` / `-0.0088` |

---

## 5. 官方 8 项对抗控制组（`/challenge/baselines`）

`bake.py` 用于校验任何指标漏洞不会被低质量投机方案刷分（全部必须压在 `<= Floor (50)` 以下）：`ctrl_scale_ref`、`ctrl_shrink_ref`、`ctrl_one_cell`、`ctrl_random_cube`、`ctrl_squashed_ref`、`ctrl_scale_wt`、`ctrl_shrink_wt`、`ctrl_random_dir`。
