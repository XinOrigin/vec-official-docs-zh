# 05. 单细胞转录组、3D 胚胎发育与 VEC 评测中英术语词典

> 覆盖官网 `/tasks`、`/data`、`/evaluation`、`/baselines` 与 `/rules` 中的 50+ 高频专业术语。

| 英文官方术语 | 中文译名与赛事语境解释 |
|---|---|
| `AnnData (.h5ad)` | 单细胞标准数据结构；`.X` 存表达矩阵，`.obs` 存细胞元信息，`.var` 存基因名，`obsm` 存空间或降维矩阵 |
| `log1p-normalised expression` | 经细胞总计数归一化并取 $\ln(1+x)$ 变换后的表达值（VEC 契约强制要求，非 raw counts） |
| `Gene panel` | 基因面板（T1 为 32,285 全基因组变量；T2/T3 为 500 基因 MERFISH 空间面板） |
| `obsm["spatial_3D"]` | 三维空间细胞中心坐标矩阵（形状 `[n_cells, 3]`，每枚胚胎处于各自局部坐标系） |
| `Gastrulation` | 原肠胚形成期（对应 T2 Embryo 赛道的 E6.75–E8.0 早期发育阶段） |
| `Morphogenesis` | 形态发生（器官或胚胎三维几何尺寸、各向异性生长与细胞重排过程） |
| `Extrapolation` | 时序外推（利用早期胚胎预测更晚发育时间点，如 T1 `E8.5/E9.5 → E12.5`、T2 Heart `→ E12.5`） |
| `Interpolation` | 时序内插（利用前后双侧已知时期预测中间缺失时间点，如 T2 Embryo `E7.25 + E8.0 → E7.5/E7.75`） |
| `Conditional knockout (KO)` | 条件性基因敲除（T3 采用 *Mesp1-Cre* 在中胚层谱系特异性敲除 `Mab21l2` / `Gata4` / `β-catenin`） |
| `Wild-type (WT)` | 野生型正常对照胚胎（T3 作为预测突变的起始对照参考） |
| `Biological replicate` | 生物学重复样本（T3 每个敲除基因型含 2 个独立胚胎重复） |
| `Pseudobulk` | 伪批量均值（跨所有细胞求每个基因的平均表达量向量） |
| `DE (Differential Expression)` | 差异表达基因（本赛中按 Mann-Whitney U + BH FDR ≤ 0.05 且效应量 `|Δ| ≥ 0.25` 界定） |
| `DES (de_score)` | 差异基因恢复重叠分数（扣除了与基线均值 `ref̄` 重叠的偶然运气分） |
| `DCS (de_direction)` | 剔除基线表达量高低混杂因素后的偏相关差异方向分数 |
| `MMD (mmd_u)` | 无偏最大均值差异（在 30 维 target-PCA 空间内用多带宽 RBF 核度量细胞分布距离） |
| `Variogram (CSS)` | 基因间经验半方差函数 `E|x_i - x_j|^0.5`，度量基因-基因共变结构一致性 |
| `D2 shape distribution (SDD)` | 细胞对欧氏距离分布的 Wasserstein-1 距离（按 RMS 半径归一化） |
| `Occupancy Dice (ODS)` | 在 PCA 规范化坐标系内将细胞离散到 `16^3` 体素网格后的空间占据 Dice 重合度 |
| `Scale log ratio (TSR)` | 预测胚胎与真实胚胎 RMS 空间半径之比的对数（0 代表组织尺度完全匹配） |
| `Neighborhood MMD (NFS)` | 15 近邻（15-NN）局部空间微环境伪批量表达分布的 MMD 距离 |
| `Severity slope (PSS)` | 过原点回归估计的突变响应幅值缩放斜率对数 `log β`（衡量模型是否低估或放大了敲除效应） |
| `Moran's I agreement` | 空间自相关 Moran's I 的一致性报告项（用于诊断局部空间聚集，不直接计入主排名加权） |
| `Frozen classifier q(·)` | 官方在留出真实目标上固定训练的细胞类型分类器，忽略提交者自定义的 `obs["celltype"]` 标签 |
| `Split-half ceiling` | 同一真实数据随机半折对半折对比所得的物理噪声上限（对应 Skill = 100 分锚点） |
| `Floor baseline` | 无变化基线（`copy_last` 或 `wt_identity`）得分（对应 Skill = 50 分锚点） |
| `Hyperbolic skill scaling` | 双曲映射公式 `min(d_floor / (d_floor + d), 1) × 100`，避免单项极端失误把总分拖成负数 |
| `P3 validation opt-in` | P3 期间自愿领取 P2 验证集真实标注的选择权，一旦开启将永久锁死全队 P2 提交 |
| `Configuration lock` | Agent 赛道启动前的完整环境/模型/Prompt/工具只读锁定规则 |
| `Trajectory evidence` | Agent 赛道必交的完整工具调用与推理轨迹记录文件 |
| `Somite / Theiler stage` | 小鼠胚胎学解剖分期标准（体节数与 Theiler 图谱分期；外部数据边界同样换算至此检查） |
