---
title: "项目配置"
date: "2026-12-03"
lang: zh-CN
---

# AI Research Lab — 项目配置（Agent 入口）

> 本文件是 Agent 每次启动时读取的工作契约。
> **原则：凡涉及数字、路径、命令，一律用命令实测，不要照抄本文件的示例值。** 会变的量不写死，只写获取它的命令。

## 项目定位

对 AI 驱动软件工程的范式变革做**系统性、分层递进**的研究。每项研究遵循三层递归方法论：

- **第 1 层**：现状与工具生态 — 关键数据、主流产品、企业实践
- **第 2 层**：深层机制 — 底层原理、因果链、结构性矛盾
- **第 3 层**：未来影响 — 趋势预测、反直觉洞察、应对策略

## 目录结构

```text
ai-research-lab/
├── CLAUDE.md                  # 本文件（Agent 入口）
├── README.md                  # 对外说明
├── RESUME-PROMPT.md           # 会话恢复提示词
├── RESEARCH-OUTLINE.md        # 研究大纲（Agent 状态地图，Markmap 兼容）
├── assemble.py                # 装配 / 统计 / 发布工具（零依赖）
├── check.sh                   # 门禁薄壳（转调 mdtool）
├── mdtool.toml                # 工具链配置（路径/构建/检查参数）
├── gen_appendices.py          # 生成附录 B（图表索引）与附录 D（文献索引）
├── render_mermaid.py          # mermaid → PNG/SVG（ePub 用 PNG，HTML/PDF 用 SVG）
├── hooks/                     # 版本化的 git 钩子（pre-push 跑六层门禁）
├── topics/                    # 18 个方向的研究正文（L1 目录 + L2 子文件）
├── reports/                   # 总纲零部件、附录 A–D、装配产物、版权页、核查报告
│   └── split/                 # 18 章分卷
├── evidence/                  # 主张台账：claims.json + claims.schema.json
├── docs/                      # 项目分析与核查方法（PROJECT-ANALYSIS / AUDIT-BRIEF / DOC-UPDATE-PLAN）
├── audit/2026Q4/              # 2026Q4 核查明细（8 份分角色记录 + 收口报告）
├── site/                      # mdBook 源（src/）、主题（theme/）、book.toml
└── references/                # 外部材料（Markdown 工程化工具等）
```

分层规则：L1 = 目录，L2 = 独立文件（超 1000 行建议拆），L3 = 文件内 `##`，L4 = 文件内 `###`。

## 常用命令

```bash
# 装配
python3 assemble.py topic 01                 # 按主题装配
python3 assemble.py depth 3                  # 按深度装配
python3 assemble.py path 1.1.1               # 按节点编号装配（支持 L3/L4）
python3 assemble.py full <output.md>         # 全量装配（单文件 + 锚点）
python3 assemble.py split [dir]              # 按章拆 18 个文件
python3 assemble.py pdf-ready <output.md>    # PDF 就绪版
python3 assemble.py site [dir]               # 生成 mdBook 站点
python3 assemble.py markmap [output.html]    # 思维导图
python3 assemble.py epub [output.epub]       # ePub（需要 Pandoc）
python3 assemble.py pdf [output.pdf]         # 生成 PDF（xelatex 优先，缺失时用 Chrome 无头）
python3 assemble.py publish                  # 一键发布（site+epub+pdf-ready+split+markmap+html+pdf）

# 体检与统计
python3 assemble.py stats                    # ★ 研究节点统计（文档里所有节点数以此为准）
python3 assemble.py status                   # 文件行数与拆分健康度
python3 assemble.py suggest-splits           # 超阈值文件拆分建议
python3 assemble.py index                    # 文件路径索引
python3 assemble.py backlinks                # 反向链接报告
python3 assemble.py env-check                # 发布环境检查

# 质量门禁
bash check.sh                                # 六层全跑
bash check.sh headings                       # 只跑某一层
bash check.sh external                       # 外部链接抽查（联网；默认不在 all 里跑）
PYTHONPATH=$MDTOOL_HOME python3 -m mdtool --root . check external   # 同上，单跑
python3 gen_appendices.py --check            # 附录 B/D 是否与源文件一致（不写文件）
python3 -m mdtool --root . check claims       # 台账校验（逾期即 exit 1）
```

> `assemble.py path` 曾在 2026-12 修复：旧版只解析 `#` 开头行，导致 L3/L4 节点（`- 1.1.1 …`）永远匹配不到。

## 质量门禁（六层）

| 层 | 脚本 | 检查内容 | 失败含义 |
|---|---|---|---|
| 1 | markdownlint-cli2 | 结构 Lint | 格式不合规（需 `npm i -g markdownlint-cli2`） |
| 2 | `mdtool.checks.headings` | 标题层级与编号 | 章号重复或跳级 |
| 3 | `mdtool.checks.links --strict` | 链接可达 | 引用文件丢失 / 外链失效 |
| 4 | `mdtool.checks.anchors` | 锚点有效 | 目录跳转失效 |
| 5 | `mdtool.checks.claims` | 台账与隔离内容 | 标记未登记 / 隔离内容回流 |
| 6 | `assemble.py` | 装配验证 | 装配失败（节点与文件对不上） |

## 主张台账（v2 起）

- `evidence/claims.json`：高影响主张的机器可读台账（`claim_type` = fact/inference/forecast；`status` = verified/partial/quarantined）。
- 正文用不可见标记关联：`<!-- claim:CLM-XXX-NNN -->`。
- `quarantined` 内容只允许留在台账与 `reports/附录C-待验证数据清单.md`，不得进入摘要、图表结论、实践建议。
- 台账复核：每季度或重大版本前；**逾期未复核会让 `mdtool check claims` 以 exit 1 阻断**（`--allow-overdue` 仅供临时降级，需在提交信息里写明原因）。
- **`verified` 不等于可核对**：2026Q4 核查发现 2 条 `verified` 断言无法复现，因此新增要求——`verified` 必须附 `evidence.reproduce`（可运行命令或可点开链接）。详见 `reports/核查报告-2026Q4.md`。

## 研究方法论

1. **多源交叉验证**：学术论文 + 行业报告 + 一线实践 + 产品数据
2. **三层递归深挖**：每层覆盖现状、机制、影响
3. **主张分级**：事实（可核验）/ 推断（列前提与反例）/ 预测（给成立条件与失效信号），三种语气不得混写
4. **可操作输出**：每个方向给出可执行策略，而不是罗列现象

## 工作约定

- 细小修改直接编辑 `topics/` 对应文件；新增 L2 内容前先看文件行数（`assemble.py status`）。
- 改动涉及数字时，**先跑命令再写数字**；引用外部数据必须给可点开链接，写「官方称」不算证据。
- 重大改动后跑 `bash check.sh`，并在 `reports/` 重新装配受影响产物。
- 首次克隆后执行 `bash hooks/install.sh`：此后 `git push` 前会自动跑六层门禁，失败即阻断（绕过：`git push --no-verify`）。
- 引用来源记录在 `references/`；核查记录放 `audit/<季度>/`。
- 研究报告使用中文撰写，Markdown 格式。

## 当前研究状态

**不要在本文件写死节点数、完成率、文件数。** 需要时运行：

```bash
python3 assemble.py stats      # 节点总数 / 各层级 / 各状态 / 完成率
python3 assemble.py status     # 文件数 / 行数 / 拆分健康度
```

## 报告附录

| 编号 | 文件 | 说明 |
|---|---|---|
| A | `reports/附录A-缩略语表.md` | 英文缩写全称与中文译名 |
| B | `reports/附录B-图表索引.md` | Mermaid 图表索引（25 条 / 8 类，由 `gen_appendices.py` 生成） |
| C | `reports/附录C-待验证数据清单.md` | 待验证数据点与优先级（当前 27 条） |
| D | `reports/附录D-参考文献章节交叉索引.md` | 文献 × 章节交叉索引（106 条，由 `gen_appendices.py` 生成） |
| E | `reports/12-术语表.md` | 核心概念定义 |
| F | `reports/13-研究方法.md` | 研究设计、三层递归法、方法学局限 |
| G | `reports/14-实践检查清单.md` | 转型检查清单 |
| H | `reports/15-章节要点速览.md` | 18 章执行摘要 |
| I | `reports/16-多元视角补充.md` | 法律伦理/教育/行业差异/国际比较 |
| — | `reports/附录-总目录.md` | 附录导航 |
| — | `reports/11-结论与参考文献.md` | 结论与 106 条分类文献 |
| — | `reports/核查报告-2026Q4.md` | 2026Q4 核查报告（P0–P3 分级与纠偏路径） |

## 工具链位置

质量检查与部分构建逻辑已抽成独立包 **mdtool**，不在本仓库内：

- 默认位置：`~/Projects/active/python/md-toolkit`
- 解析顺序：`$MDTOOL_HOME` → 上述默认路径 → 已安装的 `mdtool` 包
- 本仓库只保留 `mdtool.toml`（配置）与 `check.sh`（薄壳）
- 装到其他机器：`pip install -e <toolkit-dir>`，或设置 `MDTOOL_HOME`

```bash
# 直接调用工具链
PYTHONPATH=~/Projects/active/python/md-toolkit python3 -m mdtool --root . check all
PYTHONPATH=~/Projects/active/python/md-toolkit python3 -m mdtool --root . check links
```

## 环境

路径与平台一律实测，不要假设：

```bash
pwd          # 当前工作目录
uname -a     # 平台
python3 -V   # 装配与检查脚本需要 python3
```

历史备注：本项目最初在 Windows 11 + Git Bash 下创建（旧路径 `C:\Users\25220\Projects\ai-research-lab`），现迁移到 macOS；若文档与实测冲突，**以实测为准**。
