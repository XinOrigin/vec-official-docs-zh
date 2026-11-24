# 02. 三大任务、9 张榜单契约与 SHA-256 校验表

> 对应官方页面：`/challenge/tasks`、`/challenge/tasks/temporal`、`/challenge/tasks/spatial`、`/challenge/tasks/perturbation`、`/challenge/data`、`/challenge/rules`（§10）

---

## 1. 三大赛题任务与工程避坑点

### Task 1：时序单细胞转录组外推（Temporal · `/challenge/tasks/temporal`）
- **数据规格**：全转录组 scRNA-seq（**`32,285` 基因**，已完成 `log1p` 归一化，围绕心脏中心解剖取样，**不包含**空间坐标）。
- **阶段划分**：
  - **训练集**：`E8.5`（571 MB）、`E9.5`（590 MB）。注意没有 `E9.25`；`E7.75` 因作为 T2 全胚测试集而不公开。
  - **验证集**：`E10.5`（647 MB，P3 阶段可通过 Opt-in 获取）。
  - **测试集**：`E12.5`（隐藏）。
- **官方指出的两大难点**：
  1. 细胞类型演化剧烈：`E8.5` 与 `E9.5` 仅共享 5 种细胞类型，后期约 **2/3 细胞属于新分化类型**；
  2. 取样解剖偏移与标签未统一（`t1_composition.json`）：例如 Neural Tube 在 `E8.5` 占 `4.6%` 而在 `E9.5` 降为 `0%`，部分标签未对齐（如 `Endocardium` vs `Endocardium-1/2`）。
- **外部数据政策**：官方**明确鼓励**在 T1 引入公开外部 scRNA-seq 数据，但必须随提交如实披露来源。

### Task 2：3D 空间时序形态发生（Spatial-temporal · `/challenge/tasks/spatial`）
- **数据规格**：3D MERFISH 空间转录组（`500` 基因核心面板，需同时输出 `.X` 与 `obsm["spatial_3D"]`）。每个胚胎采用**各自独立的局部坐标系**，跨时期未做刚性配准。榜单分为 **心脏（Heart）** 与 **全胚（Whole Embryo，原肠胚期，更难）** 两条线独立计分：
  - **Heart 线**：训练 `E8.25`（`225 MB`）、`E8.75`（`84 MB`，同时也是 T3 野生型对照）、`E9.5`（`164 MB`）；验证 `E8.5`（内插，`85 MB`）与 `E10.5`（外推，`484 MB`）；测试 **`E12.5`（仅外推，隐藏）**。
  - **Embryo 线**：训练 `E6.75`、`E7.25`、`E8.0`；验证 `E7.5`（内插）；测试 **`E7.75`（仅内插，隐藏）**。
- **常见错误**：
  - 直接用坐标 MSE 回归位置（指标对局部坐标系对齐不敏感，盲目回归反而不如形变统计量匹配）；
  - 通过补零或强行截断改变真实细胞密度与尺度；
  - 过度追求 `morans_I_agreement`（它是报告型约束项，不计入主排名加权）；
  - 官网提示：官方基线 `spatiotemporal_ode` 的高分主要来自解析式增长率外推，而非 ODE 积分本身。

### Task 3：基因敲除扰动预测（Perturbation · `/challenge/tasks/perturbation`）
- **数据规格**：3D MERFISH（`500` 基因，`.X` + `obsm["spatial_3D"]`），基于 *Mesp1-Cre* 中胚层条件性基因敲除，每个基因型含 **2 个生物学重复**。
- **阶段划分**：
  - **训练集**：`Mab21l2 KO @ E9.5`（`458 MB`）+ 匹配 WT `@ E9.5`（`164 MB`）。
  - **验证集**：`Gata4 KO @ E8.75`（`Mesp1-Cre; Gata4 F/F; Gata6 F/+`，两个重复 `374 + 409 MB`）+ 匹配 WT `@ E8.75`（`84 MB`）。
  - **测试集**：`β-catenin KO @ E8.75`（`Mesp1-Cre; β-catenin F/F`，表达更广泛弥散，2 个重复，隐藏）。
- **关键易错点**：提交物必须是**预测的突变体胚胎本身（Mutant Embryo）**，而**不是**敲除差值（Delta）。直接照搬野生型 WT 的 `pseudobulk_pearson` 就能虚高到 `0.956`，因此必须重点盯防 `de_score`、`de_direction` 与 `severity_slope`（详见下一章）。

---

## 2. 全部 9 张官方榜单契约（基因数陷阱与细胞数上下限）

> 面板索引 JSON：`https://virtualembryo.ai/challenge/panels/index.json`

| 榜单 ID | 阶段 | 基因数 | 细胞数上下限 | 官方面板文件名 | 特别注意 |
|---|---|---:|---:|---|---|
| `T1:val` | P1/P2 (val) | `32,285` | `1,000 – 5,118` | `T1__val.genes.txt` | 无空间坐标 |
| `T2:embryo:val_interp` | P1/P2 (val) | **`498`** | `583 – 5,000` | `T2__embryo__val_interp.genes.txt` | **少了 `Casp4`、`Pnliprp1`** |
| `T2:heart:val_extrap` | P1/P2 (val) | `500` | `1,000 – 25,179` | `T2__heart__val_extrap.genes.txt` | 需含 `spatial_3D` |
| `T2:heart:val_interp` | P1/P2 (val) | `500` | `1,000 – 17,616` | `T2__heart__val_interp.genes.txt` | 需含 `spatial_3D` |
| `T3:gata4` | P1/P2 (val) | `500` | `1,000 – 7,449` | `T3__gata4.genes.txt` | 需含 `spatial_3D` |
| `T1:test` | P3 (test) | `32,285` | `638 – 5,118` | `T1__test.genes.txt` | 无空间坐标 |
| `T2:heart:test_extrap` | P3 (test) | `500` | `1,000 – 34,641` | `T2__heart__test_extrap.genes.txt` | 需含 `spatial_3D` |
| `T2:embryo:test_interp` | P3 (test) | **`497`** | `1,000 – 5,000` | `T2__embryo__test_interp.genes.txt` | **测试集为 497 基因！** |
| `T3:bcatenin` | P3 (test) | `500` | `1,000 – 7,449` | `T3__bcatenin.genes.txt` | 需含 `spatial_3D` |

**重采样性能提示**：评测器会先把参考数据集下采样至 **10%**（如 `E9.5` 的 17,057 细胞降至 1,706），而高开销指标（`MMD` / `variogram` / `energy_distance`）上限采样分别仅取 `2,000` / `1,500` 个细胞；因此单份提交控制在 ~2,000 个高质量采样细胞通常最稳妥且远低于 1200 MB 上限。

---

## 3. 官方发布数据集字节数与 SHA-256 校验表

| 文件路径 | 精确字节数 | SHA-256 |
|---|---:|---|
| `T1/E8.5_RNA.h5ad` | `570,917,395` | `8eab2d0ccaa89f92861b09816b76b6a731b8ed6b5995e4af196d9ed8ff76e504` |
| `T1/E9.5_RNA.h5ad` | `589,907,081` | `0296e0043842f944a663f3c11ac1542d1bbee733c1cd657bd56f75af65958361` |
| `T2/E8.25_late.h5ad` | `225,091,568` | `d56f94d3e2d719ed3074d86c03eae457ccf90b24145d33300f9958f0e8078593` |
| `T2/E9.5.h5ad` | `163,640,212` | `371ca6530e084de2b6cd6703b49d95f4bb59546c9291659809575382a630ee9a` |
| `T2/E6.75.h5ad` | `17,454,701` | `ab58b9217d1b9a18b0181f498475a9eb821ac2c92ab2b7e45a623da0e4fffe70` |
| `T2/E7.25.h5ad` | `33,572,151` | `c34192a31036b783b97ce1877ac50fc920b39faa3e00dc3c637b3e7e04255ee6` |
| `T2/E8.0.h5ad` | `117,703,446` | `17530e23fbfa6a139ff68d0353a489d83790f5b60f036b7d2f58303a1ff8a810` |
| `T2/E8.75.h5ad` | `83,750,668` | `149ab6df7c99ad85046c8aebebcf0c43689b3720c59ffb7cc550edcf2f13a83c` |
| `T3/E9.5_mab21l2_ko.h5ad` | `457,667,084` | `5b1668ab982e64f7683fbf5f905218fab311c63548de5f5bc18a74f9d4d357e0` |

---

## 4. 外部数据禁用窗口边界（Rules §10）

- **必须披露**：所有使用的外部数据必须在提交时**完全披露来源**，未披露即违规。
- **外推目标禁止窗口（T1 & T2 Heart）**：严禁使用**严格晚于 `E9.5` 且不晚于 `E13.5`** 的胚胎外部数据（即 `(E9.5, E13.5]` 区间禁止；`E9.5` 本身允许；`E13.5` 禁止；严格 `> E13.5` 在披露后允许）。
- **内插目标禁止窗口（T2）**：严禁使用处于夹逼训练期之间的时期数据（Heart 为 `(E8.25, E8.75)`；Embryo 为 `(E7.25, E8.0)`），包括以体节数（somite）或 Theiler 分期折算后落入该区间的等价数据。
- **T3 基因型禁用范围**：严禁使用任何 `Gata4` 或 `β-catenin` 敲除数据集、同时期等价等位基因突变数据，或已知模拟其表型的扰动数据。
