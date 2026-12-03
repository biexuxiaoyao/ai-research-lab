---
title: "文档体检与更新计划（2026-12）"
date: "2026-12-03"
lang: zh-CN
---

# 文档体检与更新计划

> 检查方式：对说明文档逐项对照仓库实测（文件是否存在、命令是否可跑、数字是否可复现），不依赖阅读印象。
> 结论：**内容主体不算过时，但两份"入口文档"停留在 2026-06-18，从未随 v2 更新**；另有 4 处数字口径在多个文件里互相矛盾。

## 一、体检结果（12 项）

### A. 严重：入口文档整体过期

| # | 问题 | 证据 | 影响 |
|---|---|---|---|
| **D1** | `CLAUDE.md` 自创建起从未更新 | `date: 2026-06-18`，最后一次提交也是 6-18；全文 **0 次**提及 `evidence/`、`check_claims.py`、`audit/`、`PROJECT-ANALYSIS.md` | 这是 Agent 每次启动读的配置文档，等于让 Agent 按 6 月版的规则工作 |
| **D2** | `CLAUDE.md` 环境段写错平台 | `CLAUDE.md:164-168`：「Windows 11 Home China / Git Bash / `C:\Users\25220\Projects\ai-research-lab`」 | 实际在 macOS `/Users/xuyao/Projects/ai/ai-research-lab`，路径与 Shell 全错 |
| **D3** | `RESUME-PROMPT.md` 同样停在 6-18 | 写「41 个文件」「571 总节点」「454/571 = 79.5%」「管线 `check.sh` ✅✅✅」 | 实际 **159 个 md**、节点口径 586–632、`check.sh` 已 6 层；照它恢复会话会得到错误状态 |
| **D4** | 文件架构树缺三个新目录 | `CLAUDE.md` 的 `text` 树里没有 `evidence/`、`docs/`、`audit/`（v2 与核查新增） | 新读者不知道台账在哪 |

### B. 重要：数字口径互相矛盾

| # | 问题 | 证据 |
|---|---|---|
| **D5** | 节点数四值 | `README.md` 两处 **571**；`CLAUDE.md:89` **571**；`RESUME-PROMPT.md:24` **571**；`RESEARCH-OUTLINE.md:21` 与统计表 **591**；实测按节点行枚举 **632**、按符号出现 **644**，换规则在 586–632 间浮动 |
| **D6** | README 徽章建立在不可复现数字上 | `README.md:10`：「深度 479/591 ≥ L3」——分子分母都无法复现 |
| **D7** | 质量门禁层数不一 | `check.sh` 实际 **6 层**（结构 lint / 标题 / 链接 / 锚点 / 证据 / 装配验证）；`CLAUDE.md` 与 `RESUME-PROMPT.md` 仍写「三层」 |
| **D8** | 日期字段混乱 | 139 个 md 仍 `2026-06-18`，6 个 `2026-07-26`；`RESEARCH-OUTLINE.md:21` 内部还写「最后更新 2026-06-17」 |

### C. 功能性错误：文档写的命令/链接跑不通

| # | 问题 | 证据 |
|---|---|---|
| **D9** | 文档化的命令失效 | `CLAUDE.md` 示例 `python assemble.py path 1.1.1` → 实际输出「`[WARN] 路径 '1.1.1' 未匹配任何节点`」；而节点 1.1.1 确实存在（`RESEARCH-OUTLINE.md:31`），说明解析规则与文档描述不一致 |
| **D10** | 站点「Suggest an edit」链接全 404 | `site/book.toml:14` 的 `edit-url-template` 用 `/edit/main/{path}`，仓库实际分支是 **master** |

### D. 索引与内容时效

| # | 问题 | 证据 |
|---|---|---|
| **D11** | 索引漂移 | 附录 B 索引 **37 张图**、源文件实际只 **26 个** mermaid 块；附录 D **99 条**、正文 **106 条**（缺 T1–T7）；`reports/附录-总目录.md` 未收录 2026Q4 核查报告 |
| **D12** | 章节内容时效（详见 `audit/2026Q4/05-currency.md`） | Ch11 有 6 处法律节点落后（Doe v. GitHub 第九巡回 2026-09-16、EU AI Act 高风险延至 2027-12-02 等）；Ch14 MCP 已到 2026-07-28 无状态版；Ch15 主基准 SWE-bench Verified 已弃用 |

## 二、更新计划

### Phase 0 · 口径止损（约 0.5 小时，无争议、可立即做）

| 动作 | 验收 |
|---|---|
| 给"节点"下定义：按 `RESEARCH-OUTLINE.md` 的四级编号行计数，写进 `reports/13-研究方法.md` | 文档里出现唯一可复现的计数命令 |
| 用该命令重算总数与完成数，统一替换 README（两处）、CLAUDE.md、RESUME-PROMPT.md、RESEARCH-OUTLINE.md 的 571/591/479 | 全仓 `grep -E '571\|591 ?节点'` 无残留 |
| README 徽章改为可复现值 | 徽章数字与命令输出一致 |
| 修 `book.toml` 的 `/main/` → `/master/` | 站点任一页「Suggest an edit」可打开编辑器 |

### Phase 1 · 重写两份入口文档（约 2–3 小时，收益最大）

**`CLAUDE.md`**（重写而非打补丁）
- 环境段改为 macOS + zsh/bash + 当前路径（或改为"运行 `pwd` 获取"，避免再写死）
- 文件架构树补 `evidence/`、`docs/`、`audit/`
- `assemble.py` 用法整段重写：以 `python3 assemble.py` 实际输出为准（含 `split` / `site` / `markmap` / `epub` / `publish` / `pdf-ready`）
- 质量门禁从"三层"改为"六层"，并列出各层脚本与失败含义
- 新增「主张台账与核查」一节：`evidence/claims.json`、`check_claims.py`、`audit/` 的关系
- 新增「维护节奏」：季度复核、台账逾期处理、发布前检查清单

**`RESUME-PROMPT.md`**（重写）
- 当前状态改为"从仓库实时读取"的命令（`python3 assemble.py status`、`python3 check_claims.py`），而不是硬编码数字
- 删掉 Windows 路径、41 个文件、454/571 等固定值
- 补"最近一次核查"指向 `reports/核查报告-2026Q4.md`

### Phase 2 · 索引自动化（约 1–2 小时）

| 动作 | 验收 |
|---|---|
| 附录 B 改为脚本生成（扫 `topics/**` 的 mermaid 块） | 索引条目数 = 实际块数 |
| 附录 D 改为脚本生成（扫 `11-结论与参考文献.md` 的编号） | 99 → 106，T1–T7 归位 |
| `附录-总目录.md` 补 2026Q4 核查报告与附录 C/D 新状态 | 总目录条目数 = 实际附录数 |

### Phase 3 · 内容时效（约 4–6 小时，按章推进）

| 章节 | 动作 | 依据 |
|---|---|---|
| **Ch11 法律合规** | 优先级最高：6 个节点需重写（Doe v. GitHub 二审、EU AI Act 时间表、Ross/Bartz、科罗拉多、中国最高法 2026-09-07 第 13 条） | `05-currency.md` 54 条依据 |
| **Ch14 MCP** | 更新协议版本、生态数字、"无状态化"影响 | 同上 |
| **Ch15 模型选型** | 替换主基准（SWE-bench Verified → 现行基准）、重算性价比矩阵 | 同上 |
| Ch18 / IDE 形态 / 框架格局 | 局部更新，不重写 | 同上 |

### Phase 4 · 与核查报告联动（约 1–2 小时）

- 把 `reports/核查报告-2026Q4.md` 的 P1 项逐条落到对应章节：R1 引用、Pyramid MoA、AI Act 1.5%→1%、Cursor 35% 限定语、Faros 数字
- 清理隔离内容：`141:74` 的 Cursor 35%，重建装配产物（HTML 44 处命中归零）
- 台账：`verified` 增加 `evidence.reproduce` 字段；逾期改为阻断；纳入 `site/src` 与装配稿扫描

## 进度（2026-12-03 更新）

| 阶段 | 状态 | 实际动作 |
|---|---|---|
| **D9 诊断** | ✅ 完成 | 定位为 `assemble.py` 解析缺陷（只认 `#` 行，L3/L4 的 `- 1.1.1` 从未被解析）；已修复，`path 1.1.1` 恢复可用 |
| **Phase 0** | ✅ 完成 | 新增 `python3 assemble.py stats` 作为节点数唯一口径（632 节点 / ✅604 / 🔄13 / ⬜15 / 95.6%）；统一 README（徽章+2 处）、CLAUDE.md、RESEARCH-OUTLINE.md（头部+统计表）、00-引言（reports 与 site/src 双份）、版权页、附录总目录、pdf-ready；`book.toml` 的 `/edit/main/` → `/edit/master/` |
| **Phase 1** | ✅ 完成 | `CLAUDE.md` 重写（目录树补 evidence/docs/audit、命令补全、六层门禁、台账规则、环境改为实测）；`RESUME-PROMPT.md` 重写（改为先跑命令再谈状态，删除 571/41 个文件/Windows 路径） |
| **Phase 2** | ✅ 完成 | 新增 `gen_appendices.py`（539 行，支持 `--check`），附录 B 由 37→**26 条**（与源文件 mermaid 块一致）、附录 D 由 99→**106 条**（补齐 T1–T7），附录总目录补入核查报告；README/CLAUDE.md 的 37/99 同步更新 |
| **Phase 3** | ✅ 完成 | Ch11 六个法律节点重写（358→434 行，18 个一手外链）；Ch14 MCP 升级到 2026-07-28 无状态版 + Cursor 35% 限定语；Ch15 Pyramid 61%/93.0%→42.9%/68.1%、主基准换为 SWE-bench Pro V2 等；共 9 处数字更正 |
| **Phase 4** | ✅ 主体完成 | R1（Octoverse 206% 口径）、Pyramid、AI Act 1.5%→1%、Cursor 35%、PR 5 倍/400%→+98%/+91% 全部落正文；重建 HTML/ePub/site/split/pdf-ready，隔离词命中归零；剩余：台账 `source_level` 补全、13 条逾期复核 |

## 三、建议的推进顺序

```text
Phase 0（0.5h）→ Phase 1（2–3h）→ Phase 2（1–2h）→ Phase 4 前两项（1h）→ Phase 3（4–6h）
```

理由：
1. **先修数字和分支**——最便宜，且 4 个文件正在传播错误口径。
2. **再修入口文档**——CLAUDE.md 是 Agent 的工作契约，它过期会持续制造新的不一致。
3. **索引自动化**——一次性消除 37/26、99/106 这类漂移，之后不再复发。
4. **内容时效放最后**——它需要逐章核对，且部分条目（Ch11）依赖外部事实，不能和文档重构混在同一个提交里。

## 四、不建议做的事

- **不要给 139 个文件统一改 `date` 字段**：批量改日期只会掩盖"哪些是真更新"的信息，应该只给真正改过的文件更新日期。
- **不要把 571 直接替换成 632**：632 只是"节点行枚举"这一种口径，定义没写死之前，任何单一数字都会再次漂移。
- **不要先改 Ch11 再改 CLAUDE.md**：入口文档不修，下一轮 Agent 仍会按旧规则改出新的不一致。
