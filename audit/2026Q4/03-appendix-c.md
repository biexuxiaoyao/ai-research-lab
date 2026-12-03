---
title: "附录 C 待验证数据核查（task-3）"
date: "2026-12-03"
lang: zh-CN
owner: "verifier-c"
---

# 附录 C 27 条待验证数据核查

> **对象**：`reports/附录C-待验证数据清单.md`（工作树 2026-07-26 版，27 条）。对照 HEAD `0449fa4` 的 2026-06-18 旧版（26 行、统计声明 28、P0 5 条）。
> **基线**：本地工作树 v2（HEAD `0449fa4` + 未提交改动；线上 `https://biexuxiaoyao.github.io/ai-research-lab/` 为 2026-06 旧版，只作旧版对照，不作基线）。
> **时间基准**：2026-12。所有网络证据抓取于 **2026-12-03**。
> **写盘约束**：本次只写本文件；未修改 `reports/`、`topics/`、`site/`、`evidence/` 下任何文件。变体测试为内存测试，未落盘。
> **任务边界**：覆盖附录 C 的 27 条三分类、P0 隔离复核、P1 替代来源、2026-07-26 勘误判断。Kiro/Tessl/Onlook 只作勘误核验，不重做正文审计。

## 0. 结论 TL;DR

1. **27 条判定**：可溯源事实 **18** 条 / 口径混淆 **8** 条 / 完全编造 **1** 条（D15）。
2. **P0 六条**：源文件层（主题正文、引言、`15-章节要点速览`、README、附录 B）**确已移除**，全书 grep 命中 0；但**隔离理由 6/6 不成立**——D2/D3/D7/D8/D13/D27 全部能找到可定位来源，其中 5 条数据本体基本成立、D2 部分成立。隔离属于**过度隔离（假阴性）**。
3. **隔离不闭环**：仓库内非发布面（`RESEARCH-OUTLINE.md`、`RESUME-PROMPT.md`）仍有 7 处关键词残留；两份构建产物 HTML 仍分别含 21/23 处命中；线上旧版仍在引言展示「Google 75% / Cursor 35%」。
4. **`check_claims.py` 只能部分阻止回流**：它只对 53 个受保护 md 文件做**字面**匹配，24 个改写变体中 11 个可绕过；不覆盖装配稿实际包含的 `10-交叉洞察.md`/`11-结论与参考文献.md`，不覆盖 `site/src`、PDF-ready、split、HTML；17 条逾期只告警不阻断；且台账与门禁文件尚未提交（`?? evidence/`、`?? check_claims.py`），HEAD 历史里没有这道门。
5. **2026-07-26 勘误**：事实层**正确**（首轮审计确实判过 Kiro/Tessl/Onlook 不存在，三个官方站点均可访问），但**范围不足**：同一类假阴性在 P0 清单里还有 5 条未纠；「旧审计结论已经在相关章节修正」只部分成立；Tessl 的 `$125M` 其实有官方披露（tessl.io 自家 Blog），勘误说「不自动确认融资金额」过于保守。
6. **附录 C 自身**：27 行与统计自洽（v2 已修），但 `CLAUDE.md` 仍写 28；P4 为空集；D15 章节错位且「医疗公司」在正文无对应；D9 理由「Figma 为私有公司」事实错误；D13 年份、D21 标题、D22/D23 标题均需重写；附录未附任何 URL/复核日期，违反其自身第 134–139 行的复核规则；每季度复查（2026-10-26）已逾期。

## 1. 判定口径与证据票制

| 分类 | 定义（本审计采用） | 例 |
|---|---|---|
| **可溯源事实** | 数据点（含实体、数字、标题、出处）可定位到一手或可核二手来源，且所述值/归属基本成立；允许标注 as-of、自报口径等限定 | D9 Figma 财报、D10/D11 CVE、D23 arXiv |
| **口径混淆** | 实体/来源真实存在，但数字、年份、作者、范围或统计口径被错置、误读或拼接，导致「数据不成立」 | D21 把「N=19 requirements」读成「19%」；D26 拼接 2020/2022 两期报告 |
| **完全编造** | 所述实体/事件/归属无可定位来源，且与可查记录矛盾 | D15「某医疗公司 AI 生成代码数据损坏（至少两起）」 |

- **「不可核」不等于「不存在」**：核不到的子项在表中标注「不可核」并列出检索式（见第 8 节），但主判定仍按上述三分类给出。
- **票制落实**：P0/P1 每条至少 1 个一手来源 + 1 个交叉证据；P2 至少 1 个一手来源（必要时补 1 个交叉）；P3/P4 1 个来源。所有条目均附可点开 URL。
- **区分「实体存在」与「数据成立」**：品牌/项目/论文存在只解决身份层；数字、日期、效果数据另行判定（本审计中 D1/D5/D7/D8/D13/D16/D20/D22/D23/D24/D27 都按此拆开）。

## 2. P0 六条隔离复核

### 2.1 全书 grep 方法

- 工具：`grep -rl --include=*.md`（工作树）与 `git grep HEAD`（旧版对照）；关键词族：`Luna Studio` / `SpecDD` / `Open Design` / `Reframe` / `AvestaHQ` / `Avesta` / `Google 75` / `Cursor 35` / `38.7×` / `26 倍交付` / `唯一阅读的规格`。
- 范围：`reports/`、`topics/`、`README.md`（受保护发布面）；另扫 `site/`、`RESEARCH-OUTLINE.md`、`RESUME-PROMPT.md`、`docs/`、`audit/`、`reports/*.html` 作残留对照。
- 结果：**受保护发布面 0 命中**；残留集中在内部文档、旧构建产物、线上旧版（下表）。

| 关键词 | 工作树发布面（reports/00、14、15、附录B、topics、README） | 内部文档残留 | 构建产物残留 |
|---|---|---|---|
| Luna Studio | 0（仅附录 C 自身） | `RESUME-PROMPT.md:54`（"Luna 26×"） | `reports/研究报告.html` 1 处 |
| SpecDD | 0（仅附录 C 自身） | `RESUME-PROMPT.md:54` | `reports/AI驱动软件工程范式变革-v2.html` 1 处、`reports/研究报告.html` 1 处 |
| Open Design | 0（仅附录 C 自身） | `RESEARCH-OUTLINE.md:98,107` | 两份 HTML 各 4–5 处 |
| Reframe | 0（仅附录 C 自身） | `RESEARCH-OUTLINE.md:98,119` | 两份 HTML 各 6 处 |
| AvestaHQ | 0（仅附录 C 自身） | `RESEARCH-OUTLINE.md:326` | 两份 HTML 各 3 处 |
| Google 75 / Cursor 35 | 0（仅附录 C 自身） | `RESEARCH-OUTLINE.md:157,212` | 两份 HTML 各 7 处（合计）+ 引言 |

- 构建产物具体计数：`reports/AI驱动软件工程范式变革-v2.html`（mtime 2026-07-25 23:06）命中 AvestaHQ 3、Cursor 35% 3、Google 75% 4、Open Design 4、Reframe 6、SpecDD 1；`reports/研究报告.html` 另有 Luna Studio 1。两份文件均早于 v2 正文本轮改写，属**过期产物**。
- 线上旧版（2026-12-03 抓取）：`https://biexuxiaoyao.github.io/ai-research-lab/` 引言仍显示「当 Google 75% 的新代码由 AI 生成、Cursor 35% 的合并 PR 来自自主 Agent……」，与 `docs/AUDIT-BRIEF-2026Q4.md` 第 19 行基线一致。

### 2.2 「已从正文/引言/速览移除」是否属实

**在源文件层属实**，有 diff 为证：

- `reports/00-引言.md`：摘要把「Google 75% / Cursor 35%」改写为「当候选变更的生成速度超过团队的验证和吸收能力……」，并加 `<!-- claim:CLM-CORE-001 -->`（HEAD 旧句见 `git diff HEAD -- reports/00-引言.md`）。
- `reports/15-章节要点速览.md`：引言章「关键数据：Google 75%……」整行删除，改为 `<!-- claim:CLM-CORE-001 -->` + 定性表述；第一章/第二章的「关键数据」改为「待独立复核数据」（`git diff HEAD -- reports/15-章节要点速览.md`）。
- 正文（`topics/01`、`topics/02`、`topics/06`）：HEAD 版中的「Luna Studio / SpecDD / 26× / ROI 38.7×」段、「Open Design（57K Stars）/ Reframe」段、「AvestaHQ」段已整段替换为审计注/概念框架（`git show HEAD:topics/...` 对照工作树）。

**但「发布面已隔离干净」不成立**：

1. **线上旧版仍在线**：公开站点引言仍是旧文案（见 2.1），v2 未部署 = 对外仍可见被隔离数字。
2. **仓库内非发布面残留**：`RESEARCH-OUTLINE.md`（6 处）、`RESUME-PROMPT.md`（1 处）、`reports/*.html`（44 处命中，两份文件）。这些若随仓库/产物分发，等于未清。
3. **HEAD 版装配物曾含全部关键词**：HEAD 的 `reports/研究报告-pdf-ready.md`、`reports/split/1-…`、`split/2-…`、`split/6-…` 均命中；工作树已重新生成（mtime 2026-07-26 00:26，现为 0 命中），但检查器**不监控**这些文件（见 2.3）。
4. **审计类文档引用属有意保留**：`docs/AUDIT-BRIEF-2026Q4.md`、`docs/PROJECT-ANALYSIS.md`、`audit/2026Q4/*` 中的关键词是被审计对象，不算回流。

**判定**：「已从主题正文、引言和章节速览移除」= ✔；「只在证据清单保留 / 发布面隔离」= ✘（公开站点与过期产物仍带旧数据）。

### 2.3 `check_claims.py` 能否阻止回流

运行实测（2026-12-03）：

```text
$ python3 check_claims.py
WARN: …17 条 review overdue（截至 2026-10-26）
Claim ledger valid: 23 claims (partial=15, quarantined=6, verified=2); 53 protected files; 17 warning(s)
EXIT 0
```

**机制现状**：`evidence/claims.json` 定义 6 条 `quarantined` 主张，每条带 `quarantine_patterns`；`check_claims.py` 把这些正则只对 `protected_surfaces` 命中出的 **53 个 md 文件**做字面扫描（`check_claims.py:111-113, 247-257`）；同时检查 claim marker 是否已注册（`259-266`）。受保护面 = `README.md`、`reports/00-引言.md`、`reports/14-实践检查清单.md`、`reports/15-章节要点速览.md`、`reports/附录B-图表索引.md`、`topics/**/*.md`（`claims.json:4-11`）。

**有效面**：对现在的 53 个受保护文件，6 组隔离词（含 `SpecDD`、`Reframe`、`Open Design`、`Luna Studio`、`AvestaHQ`、`Google 75%`、`Cursor 35%` 等）确实 0 命中；在受保护面上直接写回原文会被拦。这一点成立。

**七类失效（因此不能称「阻止回流」）**：

| # | 失效 | 证据 | 后果 |
|---|---|---|---|
| 1 | 保护面不覆盖装配稿的组成部分 | `assemble.py:380-430` 的 `assemble_full()` 明确拼接 `00-引言` + 18 章 topics + `10-交叉洞察.md` + `11-结论与参考文献.md`；而 10/11 **不在** `protected_surfaces` | 把被隔离主张写回 `reports/10-交叉洞察.md` 或 `11-结论与参考文献.md`，检查通过，且会进入最终报告 |
| 2 | 发布源 `site/src` 完全不受检 | `check_claims.py:80-90` 的 canonical 扫描排除 `site`；`site/src/**` 也不在保护面 | 写回 mdbook 发布源（真正上线内容）不报错 |
| 3 | 构建产物不覆盖 | `check_claims.py:81` 排除 `site/`、`split/`；`:87-88` 按名排除 `研究报告-pdf-ready.md`；`*.html` 不在 .md 扫描范围 | 当前两份 HTML 仍含 44 处命中，但检查器 exit 0 |
| 4 | 字面匹配可绕过 | 内存实测 24 个改写变体，**11 个绕过**：`Google 75 %`（多空格）、无主语的「75% 的新代码由 AI 生成」、`OpenDesign`、`Avesta HQ`、`ROI 38.7 倍`、`26 倍交付提速`、`26x delivery`、`Luna 的 SDD 实践` 等 | 简单改写即可回流 |
| 5 | marker 检查只查「未注册 ID」 | `check_claims.py:259-266` 只对未注册 marker 报错；`locations` 只要求原位置 marker 存在 | 把已注册 claim（如 D3 的整句）连同 marker 复制到 10/11，不报错 |
| 6 | 装配后无文本复检 | `check.sh` 第六层 `run_assemble()`（`check.sh:140-156`）只验证「装配成功 + 行数」 | 装配稿/HTML 中的回流不会被发现 |
| 7 | 无阻断级时效门禁 + 门禁未入库 | 17 条 `review_due` 逾期仅 `WARN`，`report()` 不改变退出码（`check_claims.py:164-173, 271-294`）；`git status` 显示 `?? check_claims.py`、`?? evidence/`，HEAD 的 `check.sh` 没有 claims 层、HEAD `deploy.yml` 不调用 `check.sh` | 「有制度无门禁」：台账和检查器还是未提交文件，历史/CI 不依赖它 |

**过度阻断（反向失效，同样重要）**：quarantine 正则按字面拦实体名，导致**带一手来源的正确提法也不能写回**。例如在 `topics/01-需求工程/README.md` 写「SpecDD 是开源 SDD 框架（https://specdd.ai/）」会触发 `CLM-Q-003: quarantined pattern 'SpecDD' found`；写「Open Design 是 2026 年开源的 AI 设计工作区」会触发 `CLM-Q-004`。即：在修好附录/台账之前，**恢复真实来源的正文修改会被门禁拒绝**——把错误结论固化成了机制。

### 2.4 P0 六条来源复核（详见第 3 节判定表）

| # | 实体/来源是否可定位 | 数据本体是否成立 | 隔离理由「来源无法定位」 |
|---|---|---|---|
| D2 | ✔ Luna Base Inc. 官方案例（lunabase.ai，Wayback 2026-05-16 快照） | ◐ 18 个月→3 周 ≈ 26× 可推导；`$875K` 节省、90.3% 工量降可核；**ROI 38.7×、160K LOC/2 周不可核**（官方为 137K LOC、2–3 周） | ✘ 不成立 |
| D3 | ✔ specdd.ai + github.com/specdd/specdd | ✔ 开源框架真实存在 | ✘ 不成立 |
| D7 | ✔ github.com/nexu-io/open-design（2026-04-28 创建；现 110,754 stars） | ✔ 2026-06-07 第三方实测约 60.2k stars，与「~62K」吻合；57K 应为更早快照 | ✘ 不成立 |
| D8 | ✔ github.com/ilya-makarov-dev/Reframe（README 明示 37 audit rules + 8 aesthetic metrics）；Product Hunt 页 | ✔ | ✘ 不成立 |
| D13 | ✔ avestahq.com/blog/tests-are-the-spec-ai-reads（2026-05-18，Harsh Parmar） | ◐ 观点与出处成立，但年份应为 **2026** 而非 2025 | ✘ 不成立 |
| D27 | ✔ Cursor 官方 Blog（2026-02-26，35%）；Google CEO 在 Cloud Next 2026 博文（75%，TOI/ET 2026-04-23 转引） | ✔ 两个数字均有原始出处；口径均为公司自报 | ✘ 不成立 |

**判定**：P0 的「隔离执行」到位（源文件确实移除了），但「隔离理由」对 6/6 不成立；这是与 Kiro/Tessl/Onlook 同型的**审计假阴性未纠**。建议 P0 从「按实体名永久隔离」改为「按具体不可核数字隔离 + 保留来源」。

## 3. 27 条判定总表

> 状态列「原→建议」：原 = 2026-07-26 附录状态；建议 = 本审计建议（✅ 可核 / ⚠️ 需改口径 / ⛔ 不可核/隔离）。判定分类见第 1 节。

| # | 数据点（附录原文） | 原状态 | 判定 | 可点开证据（一手/可核二手） | 关键说明与建议 |
|---|---|---|---|---|---|
| D1 | XITASO 公司长期研究（2024-2026） | 🔍 | **可溯源事实** | [ESEM 2026 论文 DOI:10.4230/LIPIcs.ESEM.2026.91](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.91)、[arXiv:2606.01772](https://arxiv.org/abs/2606.01772)、[复现包](https://zenodo.org/records/20344124) | 作者 Jan-Philipp Steghöfer 隶属 XITASO GmbH；论文基于 2024 年公司级调研与 8 位 PO 访谈（复现包明确为 XITASO 的 P1–P8）。正文三条定性观察（工具集成瓶颈、「比团队快、比客户快」、开发者不总欢迎 AI 制品）与论文摘要一致。建议 ✅，状态说明改为「研究存在，数字待逐条对表」 |
| D2 | Luna Studio SDD 26× 交付加速、ROI 38.7× | ⛔ | **口径混淆** | [Luna Base 官方案例（Wayback 2026-05-16）](https://web.archive.org/web/20260516113930/https://lunabase.ai/case-studies/buy-v-build)、[VS Code Marketplace: Luna Studio](https://marketplace.visualstudio.com/items?itemName=lunabaseai.luna-co-pilot) | 官方案例：东南亚电信项目 18 个月 → 3 周（≈26×）、137K LOC、$875K 节省、90.3% 工量下降、98.1% UAT。26× 可推导；**ROI 38.7× 与「160K LOC/2 周」不可核**（检索式见第 8 节）。建议 ⚠️：只引用官方案例原值，删除 38.7×/160K |
| D3 | SpecDD 开源框架 | ⛔ | **可溯源事实** | [specdd.ai](https://specdd.ai/)、[github.com/specdd/specdd](https://github.com/specdd/specdd) | 开源框架真实，2026 年活跃（CLI/插件/语言规范）。正文 HEAD 版把它与 Luna 的 26×/38.7× 写进同一「L4 案例」，属跨实体混写（问题记在 D2 口径项）。建议 ✅ |
| D4 | 民生银行 SDD 实验具体数据 | 🔍 | **口径混淆** | [张斌（民生银行 CIO）演讲全文，和讯 2026-04-14](https://m.hexun.com/bank/2026-04-14/223984944.html)（2026-12 复核：链接已失效） | 「日均 Token 40 亿 / 6.3 万用户 / 40 项目 / 260 场景」是**全行生成式 AI 总量**，非 SDD 实验数据；文中 SDD 只有定性描述（「多个团队应用」）。建议 ⚠️：数字改挂「全行生成式 AI」，SDD 只保留定性 |
| D5 | SNCF Connect & Tech SDD 实验报告 | 🔍 | **可溯源事实** | [SNCF Connect & Tech 官网 2026-02-13](https://www.sncf-connect-tech.fr/fr/actualites/mieux-developper-ia-retour-experimentation-concrete/) | 官方一手记录：2026-02-05 在 Cantine X 分享 SDD 内部实验（2 周产品/规格 + 3 周实现）。与正文「2026.2」吻合。建议 ✅（官网对 bot 返 403，人工可访问） |
| D6 | Vercel 30%+ 部署由 AI Agent 发起 | ⚠️ | **可溯源事实** | [Vercel Blog《Agentic Infrastructure》](https://vercel.com/blog/agentic-infrastructure) | 原文：coding agents 发起部署「over 30%」，较半年前 +1000%；**2026-09 已升至 >50%**。建议 ✅ + 更新为「>50%（截至 2026-09）」 |
| D7 | Open Design（~57K Stars / ~62K Stars） | ⛔ | **可溯源事实** | [github.com/nexu-io/open-design](https://github.com/nexu-io/open-design)、[GitHub API 现 110,754 stars](https://api.github.com/repos/nexu-io/open-design)、[第三方实测 2026-06-07 约 60.2k](http://mp.weixin.qq.com/s?__biz=MzUzMjczMDQ5OA==&mid=2247496969&idx=1&sn=c9d64674116d1bc52a2a714c38a11d02) | 项目 2026-04-28 创建，增长快；~62K@2026-06 可核，~57K 应为 2026-05 快照。建议 ✅ 并标注「Star 数 as-of 日期」 |
| D8 | Reframe 37 Audit Rules | ⛔ | **可溯源事实** | [github.com/ilya-makarov-dev/Reframe](https://github.com/ilya-makarov-dev/Reframe)、[Product Hunt](https://www.producthunt.com/p/ast-for-ai-design-claude-design-etc) | README 明示「37 audit rules + 8 aesthetic metrics + 7 MCP tools」，与正文「37 条审计规则 + 8 项美学指标」一致。建议 ✅（注意项目仅 23 stars，属早期开源，不代表「新范式已成立」） |
| D9 | Figma Q1 2026 收入（$333.4M, +46% YoY） | ⚠️ | **可溯源事实** | [Figma Q1 2026 财报（BusinessWire 2026-05-14）](https://www.businesswire.com/news/home/20260514730702/en/Figma-Announces-First-Quarter-2026-Financial-Results)、[stockanalysis 季度数据](https://stockanalysis.com/stocks/fig/financials/?p=quarterly) | 收入 333.44M、同比 +46.12%，逐字吻合。附录理由「Figma 为私有公司，财务数据非公开」**事实错误**：Figma 2025 年 IPO（NYSE:FIG），该财报已公开。另：正文「企业客户留存率 136%」与电话会披露 139% 不一致，建议一并核。建议 ✅ |
| D10 | CWE-287 OAuth Token 存储漏洞案例 | ⚠️ | **可溯源事实** | [NVD CVE-2026-34953](https://nvd.nist.gov/vuln/detail/CVE-2026-34953)、[PYSEC-2026-468](https://github.com/pypa/advisory-database/blob/main/vulns/praisonai/PYSEC-2026-468.yaml) | PraisonAI `OAuthManager.validate_token()` 对内部存储中不存在的 token 返回 True，存储默认空。与正文「OAuth Token 存储器默认为空，validate_token() 对不存在的 Token 返回 True」逐字吻合。建议 ✅ |
| D11 | CWE-306 Flask API 认证漏洞案例 | ⚠️ | **可溯源事实** | [GHSA-6rmh-7xcm-cpxj / CVE-2026-44338](https://github.com/advisories/GHSA-6rmh-7xcm-cpxj)、[INCIBE 预警条目](https://www.incibe.es/index.php/en/incibe-cert/early-warning/vulnerabilities/cve-2026-47393) | PraisonAI 代码生成器（`praisonai.deploy.api.generate_api_server_code`）生成的 Flask API server 默认禁用认证并绑定 0.0.0.0。与正文吻合。NVD 详情页反爬未能直取，用 GHSA/INCIBE 交叉。建议 ✅ |
| D12 | Agent-Guided Tree Search（2026.5）数据 | ⚠️ | **可溯源事实** | [arXiv:2605.27485](https://arxiv.org/abs/2605.27485) | 论文《Automating Formal Verification with Agent-Guided Tree Search》（2026-05-26，78 页）存在；摘要给出 state-based / context-based 编排器对比结论。正文「⚠️ 数据待验证」可改为引用摘要结论并标注论文性质（学位论文/预印本）。建议 ✅ |
| D13 | AvestaHQ（2025）「测试是 AI 唯一阅读的规格」观点出处 | ⛔ | **口径混淆** | [Avesta HQ Blog: Your Tests Are the Only Spec AI Reads（2026-05-18，Harsh Parmar）](https://avestahq.com/blog/tests-are-the-spec-ai-reads) | 出处已定位，标题与观点原文一致；但年份应为 **2026**（报告写 2025）。「出处无法定位」不成立。建议 ⚠️→改年份后可升 ✅ |
| D14 | GuardVibe 工具（335 条安全规则 + 36 个 MCP 工具） | ⚠️ | **口径混淆** | [github.com/goklab/guardvibe](https://github.com/goklab/guardvibe)（现描述 697 rules / 39 tools）、[Claude Marketplaces 快照 422 rules / 36 tools](https://claudemarketplaces.com/mcp/goklab/guardvibe)（2026-12 复核：链接已失效）、[LobeHub 45+ patterns](https://lobehub.com/mcp/goklab-guardvibe) | 工具真实、36 MCP 工具可核；但可查快照中规则数为 45+/422/649/697，**未见 335**。建议 ⚠️：写「报告写作时快照 335 条（待补快照日期）」或直接改为可核快照值 |
| D15 | 某医疗公司用 AI 生成代码导致数据损坏（至少两起） | ⚠️ | **完全编造** | 反向证据：[Frontiers 2026 综述明确「尚无临床领域记录在案事故」](https://www.frontiersin.org/journals/artificial-intelligence/articles/10.3389/frai.2026.1882814/pdf)；相近真实事件：[Replit 删库（2025-07）](https://airisk.mit.edu/ai-incidents/1152-llm-driven-replit-agent-reportedly-executed)、[PocketOS 删生产数据（2026）](https://mallory.ai/stories/019f69c2-7854-7962-91cf-b23310e52b98)；唯一近似：[水木匿名帖 2026-01-21](https://m.newsmth.net/article/Programming/single/223864) | 检索无任何「医疗公司 + AI 生成代码 + 数据损坏 + 至少两起」可定位记录；正文对应条目其实是「AI 生成 DDL 迁移事故」（`topics/05:196`、`topics/11:203`），附录把它改写为「医疗公司」并凑「两起」。建议 ⛔ 隔离并删除该行，或改回真实事件（Replit/PocketOS，非医疗、非迁移） |
| D16 | EY、Zencoder 等引用来源的精确报告标题 | 🔍 | **可溯源事实** | [EY《Will AI Specification-Driven Development Redefine Software Design?》](https://www.ey.com/en_ie/insights/ai/will-ai-spec-driven-development-redefine-design)、[Zencoder Docs《Spec-Driven Development with Zenflow: Why It Works》](https://docs.zencoder.ai/user-guides/guides/spec-driven-development) | 两个标题均可定位。但**标题可溯源 ≠ 数字归属成立**：正文「5-15% 规范开销 / 首年 ROI 50-100%」等数字是否出自这两份材料仍未被证实，建议逐项回原文核对。建议 ✅（标题）/⚠️（数字） |
| D17 | Copilot 1% 情况生成 150 字符以上逐字匹配 | ⚠️ | **可溯源事实** | [GitHub Blog《Introducing code referencing for GitHub Copilot》2023-08-03](https://blog.github.com/news-insights/product-news/introducing-code-referencing-for-github-copilot/)、[GitHub Docs 代码引用](https://docs.github.com/en/copilot/concepts/completions/code-referencing) | 原文：匹配出现在 **<1%** 的建议中；比对窗口约 **150 字符**。正文表述基本准确，建议改为「约 150 字符窗口比对、命中率 <1%」，并注明「集中在空文件场景」。建议 ✅ |
| D18 | 「Claude Opus 4.8」「GPT-5.5」等模型版本号 | ❓ | **可溯源事实** | [Anthropic Release Notes：Opus 4.8（2026-05-28）](https://support.claude.com/en/articles/12138966-release-notes)、[Introducing Claude Opus 4.8](https://www.anthropic.com/news/claude-opus-4-8)、[AWS Bedrock GPT-5.5 模型卡（launch 2026-06-01）](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-55.html) | 两个版本号均真实存在，且早于报告日期（2026-06-17）。❓ 存疑不成立。注意版本迭代快（Opus 5.5 已于 2026-09 发布），引用时标 as-of。建议 ✅ |
| D19 | DeepSeek V4 Pro 实测数据（P2 的「11%」） | 🔍 | **口径混淆** | [DeepSeek 官方 V4 预览发布（2026-04-24，v4-pro/v4-flash）](https://api-docs.deepseek.com/zh-cn/news/news260424/) | 模型真实；但正文称「数据来自社区实测（2026 Q2），非 DeepSeek 官方确认」，附录却称「N=19 小样本复现」——**归因不一致**；仓库无原始样本，外部不可复现。属弱证据而非编造。建议 ⚠️：统一为「内部小样本复现（N=19，CI 1.4%–33.1%）」并补实验记录 |
| D20 | AlixPartners 2026 Enterprise Software Predictions | ⚠️ | **可溯源事实** | [AlixPartners 官网新闻稿 2025-12-11](https://www.alixpartners.com/newsroom/alixpartners-2026-enterprise-software-technology-predictions-report/) | 报告全名《2026 Enterprise software technology predictions report. How AI will reshape the industry》；基于 300+ 软件公司；「AI Productivity Paradox」为其第 1 预测。与正文一致。建议 ✅ |
| D21 | CMU「Over-Specification in AI-Assisted Development」(2025)、「19%」数据 | ⚠️ | **口径混淆** | 真实论文：[ACL 2026 Findings《What Prompts Don't Say: Understanding and Managing Underspecification in LLM Prompts》](https://aclanthology.org/2026.findings-acl.441/)（PDF 第 3.4 节） | ① 被引标题不存在（疑似编造）；② 「性能下降 19%」实为把「N=19 条 requirements」误读为「19%」（论文：requirements 增至 19 条时精度下降约 15–20%）；③ 「选择性指定 +4.8%」实为 requirements-aware prompt optimization 平均提升 4.8%，非「选择性指定」。真实论文为 2026 年（非 2025）、CMU 作者参与。建议 ⚠️ 整条重写 |
| D22 | HICSS 2026「GenAI in Requirements Engineering」 | ⚠️ | **可溯源事实** | [dblp：Bluemelhuber & Junker, HICSS 2026](https://dblp.dagstuhl.de/pid/425/9613.xml)、[hdl:10125/111914](https://hdl.handle.net/10125/111914) | 论文存在，正式标题为《Engineering Better Requirements: Understanding the Impact of GenAI on Task Performance and Quality in Requirements Engineering》。附录/参考文献用缩写名，建议改为正式标题。建议 ✅ |
| D23 | ISE 2025「Survey on AI Adoption in RE」(ASE) | ⚠️ | **可溯源事实** | [arXiv:2511.01324](https://arxiv.org/abs/2511.01324) | 论文《AI for Requirements Engineering: Industry adoption and Practitioner perspectives》，ISE 2025 Workshop @ ASE 2025；55 名从业者，58.2% 使用、5.4% 完全自动化——与正文数字一致。建议 ✅ + 更正标题 |
| D24 | Karpathy「Agentic Engineering」X/Twitter (2026) | ⚠️ | **可溯源事实** | [Times of India 2026-02-09](https://timesofindia.indiatimes.com/technology/tech-news/tesla-former-ai-director-andrej-karpathy-who-coined-the-word-vibe-coding-has-a-new-word-for-engineers/articleshowprint/128098180.cms)、[IT之家/搜狐 2026-02-09](https://www.sohu.com/a/985268914_114760) | 两源均引 Karpathy 2026-02 X 帖：「个人目前最认可的叫法是『智能体工程』(agentic engineering)」。X 原帖有登录墙未直取——二手两源交叉成立，建议补原帖 URL 后升 ✅ |
| D25 | Willison「Normalization of Deviance」(2026) | ⚠️ | **口径混淆** | 原文：[Johann Rehberger《The Normalization of Deviance in AI》（embracethered.com，2025-12）](https://embracethered.com/blog/posts/2025/the-normalization-of-deviance-in-ai/)、[Simon Willison 的 blogmark 引述（明确写 "essay from Johann Rehberger"）](https://simonwillison.net/search/?tag=johann-rehberger&tag=security) | **作者与年份均错**：概念文章作者是 Rehberger（非 Willison），发表 2025-12（非 2026）；Willison 只是引述者。建议 ⚠️ 改为「Rehberger (2025-12)，Willison 转述」 |
| D26 | CISQ「Cost of Poor Software Quality」精确数据 | ⚠️ | **口径混淆** | [CISQ 2022 报告：至少 $2.41T](https://www.it-cisq.org/the-cost-of-poor-quality-software-in-the-us-a-2022-report/)、[CISQ 2020 报告：约 $2.08T](https://www.it-cisq.org/the-cost-of-poor-quality-software-in-the-us-a-2020-report/)（2026-12 复核：链接已失效） | 正文「美国每年因软件质量问题损失 $2.08–$2.41 万亿」把**2020 与 2022 两期报告**的数字拼成区间；应写「CISQ 2020 约 $2.08T、2022 至少 $2.41T」。建议 ⚠️ |
| D27 | Google 75% 新代码由 AI 生成、Cursor 35% 合并 PR 来自自主 Agent | ⛔ | **可溯源事实** | [Cursor 官方 Blog 2026-02-26《The third era of AI software development》](https://cursor.com/blog/third-era)、[Times of India 2026-04-23（引 Pichai 在 Cloud Next 2026 的博文：75%，up from 50% last fall）](https://timesofindia.indiatimes.com/technology/tech-news/google-ceo-sundar-pichai-says-ai-generates-75-codes-at-the-company-why-this-number-matters/articleshow/130451126.cms)、[Economic Times 2026-04-23](https://enterpriseai.economictimes.indiatimes.com/news/industry/google-ceo-sundar-pichai-reveals-75-of-new-code-is-ai-generated/130457744) | Cursor：内部合并 PR 的 35% 由云端 VM 自主 Agent 创建（原文「Thirty-five percent…」）；Google：75%（「Every line of that code is reviewed and approved by engineers」）。隔离理由「原始统计口径和可定位来源不足」不成立。建议 ✅，但保留「公司自报口径」限定；Google 一手 Blog 原文建议补链后升 S 级 |

### 3.1 判定分布

| 原状态 | 条数 | 可溯源事实 | 口径混淆 | 完全编造 |
|---|---|---|---|---|
| ⛔ 已隔离 | 6 | 4（D3/D7/D8/D27） | 2（D2/D13） | 0 |
| 🔍 待确认 | 5 | 3（D1/D5/D16） | 2（D4/D19） | 0 |
| ❓ 存疑 | 1 | 1（D18） | 0 | 0 |
| ⚠️ 待验证 | 15 | 10（D6/D9/D10/D11/D12/D17/D20/D22/D23/D24） | 4（D14/D21/D25/D26） | 1（D15） |
| **合计** | **27** | **18** | **8** | **1** |

一句话：**附录 C 的主要问题不是「编造太多」，而是「审计假阴性太多 + 若干数字被误读/错拼」。**

## 4. 2026-07-26 勘误复核（不是照抄，是判它对不对）

附录 C 第 11 行勘误原文含四个断言，逐条判断：

| 勘误断言 | 判断 | 证据 |
|---|---|---|
| 首轮审计曾把 Kiro、Tessl、Onlook 判为「公开信息中不存在」 | **✔ 属实** | HEAD `reports/split/1-01-需求工程.md:55,74`：「AWS 产品线中不存在名为 "Kiro" 的 SDD IDE，Tessl 作为公司实体和其声称的融资额无公开记录」「这些实体在公开信息中不存在对应的产品/公司记录」；HEAD `reports/split/2-02-原型设计.md:27` 把 Onlook 列入「无法查证」 |
| 复核官方站点后确认三个实体均存在 | **✔ 属实** | [kiro.dev](https://kiro.dev/)（[One year of Kiro，2026-07-14](https://kiro.dev/blog/one-year/)，AWS 的 SDD IDE）；[tessl.io](https://tessl.io/)（[Series A 公告，2024-11-15](https://tessl.io/blog/announcing-our-series-a-for-ai-native-software-development)）；[onlook.com](https://www.onlook.com/)（官网 200、GitHub 28.0k stars） |
| 旧审计结论已经在相关章节修正 | **◐ 部分成立** | 已加勘误注：`topics/01-需求工程/README.md:61,80`、`topics/02-原型设计/README.md:49`、`topics/18-…/186-DESIGN.md与意图工程.md:87`、`README.md:209`。但被删内容未恢复：Kiro/Tessl 仍不在「1.1.2 核心工具矩阵」（`topics/01:55-63` 只有 Spec-kit/AGENTS.md/Cursor Rules），Kiro 仅残留在 NQS 表 `topics/01:206`；Tessl 在正文除勘误注外无落点 |
| 只确认实体存在，不自动确认融资金额/日期/能力/效果 | **✔ 原则正确，但过宽** | Tessl 的 `$125M` 实际上有**公司官方披露**（tessl.io 自家 Blog：$25M seed + $100M Series A，2024-11-15），勘误把它继续留在「待核」是漏判；Kiro 的 GA 时间（2025-11）与 Onlook 产品定位也有官方可核材料 |

**结论**：勘误本身**事实正确、方向正确**（推翻自己此前的假阴性，方法论上值得肯定）；但它**只修了 3 个实体，没有把同一逻辑用于附录 C 的 P0 清单**——D3/D7/D8/D13/D27 都是同型假阴性；且「已修正」只完成到「加元注释」，被删的真实工具/来源未回填。因此 **勘误可以作为 v2 的可信度修复动作，但不能作为「附录 C 已可靠」的依据**。

## 5. P1 五条替代来源（可直接替换/降级）

| # | 现有问题 | 可定位替代来源 | 替代后能支持什么 | 仍不能支持什么 |
|---|---|---|---|---|
| D1 | 「实体在独立审计中无法查证」 | [ESEM 2026 论文（DOI:10.4230/LIPIcs.ESEM.2026.91）](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.91) | XITASO 真实、2024 年做过公司级 AI-RE 访谈研究；三条定性观察 | 正文若引用了具体百分比/工时数字，需逐条对论文（本审计未逐条核） |
| D4 | 把全行生成式 AI 数据当 SDD 实验数据 | [和讯 2026-04-14 张斌演讲全文](https://m.hexun.com/bank/2026-04-14/223984944.html)（2026-12 复核：链接已失效） | 40 亿 token/日、6.3 万用户、40 项目/260 场景（**全行生成式 AI**）；SDD 已在多团队应用（定性） | 民生银行 SDD 的量化收益（无公开数字）→ 正文应删除「SDD 实验具体数据」的量化暗示 |
| D5 | 「实验报告待确认」 | [SNCF Connect & Tech 官网 2026-02-13](https://www.sncf-connect-tech.fr/fr/actualites/mieux-developper-ia-retour-experimentation-concrete/) | SDD 内部实验真实（2026-02-05 分享；2 周规格 + 3 周实现） | 未公开的量化收益数字 |
| D6 | 「数据来源标注但不明确」 | [Vercel Blog《Agentic Infrastructure》](https://vercel.com/blog/agentic-infrastructure) | >30% 部署由 coding agents 发起（+1000% 环比）→ 2026-09 已 >50% | 全行业外推（仅 Vercel 平台口径） |
| D9 | 「Figma 私有公司/财务非公开」 | [Figma Q1 2026 财报（BusinessWire 2026-05-14）](https://www.businesswire.com/news/home/20260514730702/en/Figma-Announces-First-Quarter-2026-Financial-Results)、[stockanalysis](https://stockanalysis.com/stocks/fig/financials/?p=quarterly) | $333.44M、+46.12% YoY（精确吻合）；NYSE:FIG 上市公司 | 私有期数据；「Q1 2026 指引」需另引财报原文 |

## 6. 附录 C 自身一致性/完整性缺陷

1. **计数**：工作树 27 行与「统计」表 15/5/1/6=27 自洽；但 `CLAUDE.md:140` 仍写「28 个待验证数据点」。HEAD 旧版附录为 26 行却声明「16/6/6=28」（`git show HEAD:reports/附录C-待验证数据清单.md` 统计段与行数不符），v2 已修行数/统计，但外围文档未同步。
2. **P4 为空集**：`P4 已标注 | 其余 ⚠️ 标记项`，而 15 条 ⚠️ 已全部被 P1/P2 覆盖（15 = D6/D9 + D10/D11/D12 + D14/D15/D17 + D20–D26）→ P4 行实际无效，优先级表未闭合。
3. **D15 章节与正文错位**：附录放在「第八章：生产运维」，但正文对应叙述在 `topics/05-数据库与数据层/README.md:196`（2025 年至少 2 起 AI 生成 DDL 事故）与 `topics/11-法律合规与知识产权/README.md:203`（2024 年至少两起），且「医疗公司」在正文无任何对应段落。
4. **理由段的事实错误**：
   - D9 理由「Figma 为私有公司，财务数据非公开」← 错误（NYSE:FIG，Q1 2026 财报 2026-05-14 已公开）。
   - D13「AvestaHQ（2025）」← 原文发表于 2026-05-18。
   - D21 被引标题《On the Perils of Over-Specification in AI-Assisted Development》← 未找到该标题；真实论文标题见表格。
   - D1「该实体在独立审计中无法查证」← 已过时（ESEM 2026 论文）。
   - D22/D23 用缩写代标题，检索时会指向错误论文。
5. **无来源、无复核日期**：27 行没有任何 URL 或 per-item 复核日期，违反附录自身「审计结论的复核规则」（`reports/附录C-待验证数据清单.md:134-139`：「『已确认』必须附可定位来源和复核日期」）。本审计表格可作为回填底稿。
6. **复查周期已逾期**：附录「建议复查周期：每季度」，自 2026-07-26 起算首检应为 2026-10-26；今天 2026-12-03，**已逾期约 5 周**。
7. **与 claim ledger 不对齐**：27 条中只有 6 条（D2/D3/D7/D8/D13/D27，即 Q-001…Q-006）进入 `evidence/claims.json`；本审计认定的唯一编造项 D15 未入台账；D18/D19 等 P3 条目也没有 claim 级记录。
8. **「只在证据清单和 claim ledger 中保留」表述不准**：`evidence/` 下没有逐条证据清单文件（只有 `claims.json` 与 schema），被隔离内容实际保留在**附录 C 自身**与 claims.json 里；P0 的正文段落是被删除而非「保留在证据清单」。
9. **状态语义混用**：🔍 定义为「实体真实但具体数据/报告标题待公开验证」，但 D19（内部自测）也被放在 🔍；D18 是「公开信息无法查证版本号」却用 ❓。建议重定义为「可核/待核/不可核/编造」四档。

## 7. 修正建议与状态迁移（可直接执行，本审计不改文件）

### 7.1 附录 C / claims.json 状态迁移

| 对象 | 现状 | 建议 |
|---|---|---|
| CLM-Q-001（D27） | quarantined / Q | → **partial**；source_class=B；sources 加 Cursor Blog、Pichai/Cloud Next 报道；删除 `Google\s*75%`、`Cursor\s*35%` 两个宽正则（或改成只拦「75% 无主语」等误用形态） |
| CLM-Q-002（D2） | quarantined / Q | → **disputed**；加 lunabase.ai 官方案例为 source；正则收窄到「38.7」「160K LOC」等不可核数字，解除 `Luna Studio` 实体词封锁 |
| CLM-Q-003（D3） | quarantined / Q | → **verified**（实体/框架）；sources 加 specdd.ai、GitHub；删除 `SpecDD` 隔离词 |
| CLM-Q-004（D7） | quarantined / Q | → **verified**（项目身份，Star 数 as-of）；sources 加 GitHub/第三方快照；删除 `Open Design` 隔离词 |
| CLM-Q-005（D8） | quarantined / Q | → **verified**；sources 加 GitHub/Product Hunt；删除 `Reframe` 隔离词 |
| CLM-Q-006（D13） | quarantined / Q | → **partial**；sources 加 avestahq.com 原文；年份改 2026；删除隔离词 |
| 新增 D15 | 不在台账 | 新增 `CLM-RE-00x`，status=quarantined，source_class=Q，附「无医疗记录 + 真实非医疗事件」说明；quarantine_patterns 用「医疗公司」「至少两起」等 |
| D1/D5/D6/D9/D10/D11/D12/D16/D17/D18/D20/D22/D23/D24 | 未入台账或仅 ⚠️ | 按第 3 节证据补登；P0/P1 条目在附录 C 改 ✅ 并附 URL |
| D4/D19/D21/D25/D26 | 未入台账 | 新增 claim：disputed + 口径说明（非编造） |
| 附录 C 统计/理由/标题 | 见第 6 节 | 逐条修正；补「复核日期 2026-12-03」与来源 URL；D15 移动章节或删除；P4 行删除 |

### 7.2 门禁加固（`check_claims.py`）

1. **扫描真实发布面**：把 `assemble_full()` 的产物文本、`site/src/**/*.md`、`reports/*.html`、`reports/研究报告-pdf-ready.md`、`reports/split/*.md` 纳入隔离扫描（或至少在 `check.sh` 的 assemble 层加一次「装配稿关键词扫描」）。
2. **补保护面**：把 `reports/10-交叉洞察.md`、`reports/11-结论与参考文献.md` 加入 `protected_surfaces`（它们是装配稿的一部分）。
3. **匹配前归一化**：NFKC + 去空白/标点 + 全半角统一（可消除 `Google 75 %`、`OpenDesign`、`Avesta HQ` 类绕过）。
4. **解除实体词误伤**：quarantine_patterns 从「实体名」改为「不可核的具体数字/表述」；对实体名只做「警告」不阻断，或引入 `resolved_sources` 后自动放行。
5. **marker 全量核对**：每个已注册 claim 的 marker 出现次数/位置应与 `locations` 一致（防复制）。
6. **时效门禁**：`review_due` 逾期超过宽限期（如 30 天）应 `return 1`，不能只 WARN。
7. **入库**：`evidence/`、`check_claims.py`、`docs/`、`audit/` 与所有 v2 修订需提交；否则 HEAD/CI 没有这道门（当前 HEAD `check.sh` 无 claims 层、HEAD `deploy.yml` 不调 `check.sh`）。

### 7.3 发布与正文

1. 用干净的 v2 源重新生成 PDF-ready、split、HTML、mdbook 站点；**删除或重建**两份过期 HTML（`reports/研究报告.html`、`reports/AI驱动软件工程范式变革-v2.html`）。
2. 按第 3 节把可溯源的 P0/P1 数字**带来源写回**正文/引言/速览（尤其 D27、D9、D6），并同步台账——否则「移除」等于用丢失信息换取表面干净。
3. `RESEARCH-OUTLINE.md`、`RESUME-PROMPT.md` 同步更新或声明为内部文档（若随仓库发布，应一并清理旧数字）。
4. 部署 v2 后复抓线上站点，确认引言不再出现旧数字（当前仍在线）。

## 8. 检索式与「不可核」记录

| 条目 | 尝试的检索式/路径 | 结果 |
|---|---|---|
| D2 ROI 38.7× / 160K LOC | `"Luna Studio" SDD 26x delivery ROI 38.7 lunabase`；`Luna Base "38.7" ROI`；`lunabase "38.7" ROI`；`Luna Base AI case study ROI multiple cost savings 875K`；Wayback `lunabase.ai/case-studies/buy-v-build`（2026-05-16 快照） | 官方页只给 18 个月→3 周、137K LOC、$875K、90.3%、98.1%；**38.7× 与 160K LOC/2 周不可核** |
| D14 335 条规则 | `GuardVibe 335 security rules`；`GuardVibe 335 security rules 36 MCP tools GitHub`；GitHub API `goklab/guardvibe`；claudemarketplaces / LobeHub 快照 | 可核快照为 45+/422/649/697 rules、36/39 tools；**335 不可核**（可能为更早版本或笔误） |
| D15 医疗公司 | `AI generated code data corruption healthcare company`；`hospital AI-generated code corrupted patient data incident`；`"医疗公司" AI 生成代码 数据损坏`；`AI 生成 数据库迁移 事故 数据损坏 2025`；Replit/PocketOS 事件检索 | **无可定位医疗记录**；反而找到「临床领域尚无记录在案事故」的综述反向证据；相近真实事件为 Replit/PocketOS（非医疗） |
| D21 论文标题 | `"On the Perils of Over-Specification in AI-Assisted Development"`；`CMU study over-specification AI-assisted development 19%`；`"19 requirements" accuracy degradation LLM`；ACL Anthology `2026.findings-acl.441` | **被引标题不存在**；真实论文为 ACL 2026 Findings《What Prompts Don't Say…》，N=19 requirements、4.8% 优化提升 |
| D24 X 原帖 | `Karpathy "agentic engineering" X post February 2026`；`Karpathy agentic engineering x.com status`；TOI / IT之家（搜狐） | 二手两源确认（2026-02-09 报道引 X 帖）；X 原帖有登录墙，**原帖 URL 未直取** |
| D27 Google 一手博文 | `Google Cloud Next 2026 Pichai 75% AI code official`；`Pichai "75%" AI-generated code blog`；`blog.google …` | 只拿到 TOI / Economic Times 引述（两独立媒体）；**Google 一手 Blog URL 未定位**（建议发布前补链） |
| D25 Willison 直链 | `simonwillison.net blogmark "The Normalization of Deviance in AI"`；`embracethered.com "Normalization of Deviance"` | 找到 Rehberger 原文（2025-12）与 Willison 检索页引述；**Willison blogmark 的日期直链未捕获** |
| D5 官网 | 直接抓取 `sncf-connect-tech.fr` 文章页 | 对 bot 返回 403（Cloudflare）；搜索索引给出标题/日期/正文片段，可人工访问 |
| D10/D11 NVD | 直接抓取 `nvd.nist.gov/vuln/detail/CVE-2026-44338` | 反爬返回 NVD 首页；改用 GHSA/INCIBE/PYSEC 交叉确认 |
| D22 HICSS | `hdl.handle.net/10125/111914` | 重定向到 scholarspace 未被跟随；dblp 记录（作者/标题/会议）可核 |
| D1 ESEM | `XITASO ESEM 2026 requirements engineering`；`"Faster than the Team, Faster than the Customer"` | 找到 DOI 10.4230/LIPIcs.ESEM.2026.91 + arXiv:2606.01772 + Zenodo 复现包 |

## 9. 复核记录

- **读取**：`reports/附录C-待验证数据清单.md`（143 行）、`check_claims.py`（298 行）、`evidence/claims.json`（320 行）、`docs/AUDIT-BRIEF-2026Q4.md`、`assemble.py`（`assemble_full()`）、`check.sh`、`.github/workflows/deploy.yml`、HEAD 版 `reports/split/*` 相关段、`topics/01/02/05/11/15/18` 相关段。
- **本地命令**：`grep -rl --include=*.md`（工作树 + 关键词族）；`git grep HEAD`；`git diff HEAD -- reports/00-引言.md reports/15-章节要点速览.md reports/附录C-待验证数据清单.md`；`python3 check_claims.py`（EXIT 0，17 WARN，53 protected files）；Python 内存测试（24 个变体，11 绕过，未写盘）。
- **网络**：2026-12-03 抓取/检索上述 URL；标 403/反爬/重定向未跟随者已在第 8 节注明。
- **未做**：未修改任何被审文件；未创建子 agent；未联网复核正文其余 850 个百分比断言（不在本任务范围）。
