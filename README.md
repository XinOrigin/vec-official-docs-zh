# vec-official-docs-zh

> **Virtual Embryo Challenge (NeurIPS 2026) 完整官方规则与赛题文档中文伴读指南 + 9 榜单校验参考库**  
> 快照对齐官方线上页面（`https://virtualembryo.ai/challenge/*`，核验时间：**2026-11-24**，含已开启的 **P3 测试榜与 11 月 25 日 23:59 AoE 新截止时间**）。

## 为什么做这套中文伴读库？

官网页面涵盖 10 余个分散子页面（Tasks 三个子页、Data 9 张榜单配额、Evaluation 双曲 Skill 缩放与校准锚点、P3 验证集 Opt-in 不可逆规则、Agent 赛道证据锁定规范与 `$112,000` 奖项细则）。本仓库提供：
1. **逐页对照的结构化中文完整伴读文档**（精确保留英文官方字段名、文件名、SHA-256 校验和、公式与限制数字，避免直译失真）；
2. **生物信息与 3D 胚胎发育中英术语双语词典（30+ 词条）**；
3. **离线可验证的 Python 参考表与双曲 Skill 计算模块**（`vec_docs_zh/reference.py` + `pytest` 单测覆盖全部 9 张榜单契约与 5 张验证榜锚点）。

## 文档导航 / Documentation Map

| 文档 | 对应官方页面 | 核心内容 |
|---|---|---|
| [01. 总览、时间线与 P3 Opt-in 机制](docs/01_overview_and_timeline_zh.md) | `/challenge`, `/timeline`, `/rules` §10–11 | P1→P2→P3 阶段切换、**11-25 23:59 AoE 截止调整**、P3 每榜 2 次机会与 Opt-in 永久锁死 P2 的触发边界 |
| [02. 三大任务、9 张榜单契约与 SHA-256 校验](docs/02_tasks_and_data_contracts_zh.md) | `/tasks/*`, `/data`, `/rules` §10 | T1/T2/T3 切分与避坑、9 张榜单准确基因数（含 `498`/`497` 陷阱）与细胞上限、官方数据 SHA-256、外部数据排除窗口 |
| [03. 评分公式、双曲缩放与校准锚点](docs/03_evaluation_and_calibration_zh.md) | `/evaluation`, `/baselines` | `.h5ad` 契约、9 大指标（DES/DCS/MMD/CSS/SDD/ODS/TSR/NFS/PSS）精确公式、各任务权重、5 榜 Floor/Ceiling 锚点与 8 个对抗对照 |
| [04. 奖项分配、Agent 赛道规范与 FAQ](docs/04_rules_prizes_agent_track_faq_zh.md) | `/prizes`, `/rules`, `/faq` | `$112K` 奖池划分、10 人队伍与回避规则、Agent 证据锁定（`trajectory` + `200 MiB/文件`）与 14 天报告义务 |
| [05. 单细胞与 3D 胚胎发育中英术语词典](docs/05_glossary_en_zh.md) | 全站跨页术语 | 50+ 关键生物信息、空间转录组与评测指标中英对照 |

## 本地快速校验 / Verification

```bash
git clone https://github.com/XinOrigin/vec-official-docs-zh.git
cd vec-official-docs-zh
pip install -e ".[dev]"
pytest -v
```

## 免责声明 / Scope & Attribution

- 本项目为社区非官方中文伴读与工程参考，所有权威条款、截止日期与数据集解释均以 [virtualembryo.ai/challenge](https://virtualembryo.ai/challenge) 英文原页为准。
- 挑战赛数据集由 UCSD **Dr. Qingquan Zhang 与 Dr. Neil Chi** 团队构建，赛外复用与发表须按官方要求事先取得许可并规范致谢。

## 社区算力与 AI 公益支持 / Community AI Support

<p>
  本项目的 AI API 支持由
  <a href="https://tokeness.ai" target="_blank" rel="noopener">
    <img src="https://docs.tokeness.ai/logo.svg" alt="Tokeness" height="20" style="vertical-align: middle;" />
    Tokeness.ai
  </a>
  赞助提供。
</p>
