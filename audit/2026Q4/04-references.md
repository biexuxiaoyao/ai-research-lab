---
title: "文献与引用真实性审计（task-4）"
date: "2026-12-03"
lang: zh-CN
owner: "archivist"
scope: "reports/11-结论与参考文献.md 106 条编号文献 + 全书 57 条正文外链"
---

# 文献与引用真实性审计：106 条编号文献 + 57 条外链

> 基线：本地工作树 `ai/ai-research-lab`（HEAD `0449fa4` + 142 项未提交改动，v2 修订版）。
> 时间基准：**2026-12**。线上站点（2026-06 旧版）不作为基线。
> 本文只读 `reports/`、`topics/`、`site/`、`evidence/`，未改动其中任何文件；产出仅本文件。

## 0. 结论摘要

### 0.1 五类错误计数（已确认，每条只计一个主类）

| 类别 | 命中数 | 条目 |
|---|---|---|
| 虚构（查无此文/此报告） | **2** | A1、A19 |
| 作者/年份/题名/机构错误 | **10** | R4、R10、R11、R22、L10、D4、A4、A5、A12、A18 |
| 链接失效 | **2** | `usagebox.com` 文章（不可达）、`dl.acm.org/doi/10.1007/s11704-025-41376-3`（错误域名/指向非所引文献） |
| 张冠李戴（引文与结论不符） | **7** | R1、R21、P12、E8、A20、D5、Pyramid MoA（外链 arXiv 2602.19509） |
| 结论越界（正文结论超出原文范围） | **2** | 第 15 章「3 法官为最优面板」（arXiv 2605.29800）、第 15 章「EU AI Act 2027 使法官校准成为监管要求」（L1） |
| **合计** | **23** | 另有 3 条越界嫌疑、4 条「不可核」单列于 §7 |

### 0.2 最严重的三条

1. **R1 指标口径被改写后进入正文**：Octoverse 2025 讲的是「AI 生成项目中的 Shell 脚本使用量 +206%」（另见 LLM SDK 仓库 +178%），正文与文献表写成「AI 生成项目同比增长 206%」（`topics/07-CICD与DevOps/README.md:34`），属核心量化论据失真。证据：<https://techreport.ngo/ai-ml/how-ai-is-reshaping-developer-choice-and-octoverse-data-proves-it/>、<https://www.forbes.com/sites/janakirammsv/2025/11/01/10-key-takeaways-from-github-octoverse-2025-report/>。
2. **第 15 章两处关键数字与原文背离**：Pyramid MoA 行写「61% 计算减少 / 93.0% vs 98.0% Oracle」，论文原文为「最高 42.9% 计算节省、接近 68.1% Oracle 基线」（<https://arxiv.org/abs/2602.19509v1>）；「3 个法官为最优面板大小」与 Nine Judges 论文结论（9 法官≈2 个有效独立票，最佳单法官即可匹敌整组）相反（<https://browse-export.arxiv.org/abs/2605.29800>）。
3. **引用身份系统性错挂**：`dl.acm.org/doi/10.1007/s11704-025-41376-3` 实际解析为 Springer《Frontiers of Computer Science》2026 年 Weng 等《Data preparation and quality…》，正文却标注「Kuang et al., ACM TOSEM (2025)」；A4/A5/A12 三条 arXiv 论文的题名与真实论文不符（A4 真实题为 *Beyond Prototyping…*、A5 为 *Beyond Similarity Search…*、A12 为 *Network-Level Guardrails…*）；A1、A19 查无此文。

### 0.3 覆盖度

| 组 | 总条数 | 本次核验 | 说明 |
|---|---|---|---|
| R 行业报告 | 22 | **22** | 全核（按任务要求） |
| A 学术论文 | 20 | **20** | 计划抽 8，因 arXiv/DOI 可机器核验，扩到全量 |
| P 产品 | 12 | 4 | 计划抽 3（P1/P6/P12），另核 P3 |
| L 法规/标准 | 12 | 3 | L1 / L10 / L12 |
| O 开源项目 | 10 | 9 | 计划抽 3，GitHub/npm/crates API 成本低，扩到 9 |
| M 技术媒体 | 9 | 2 | M1 / M9 |
| E 企业实践 | 8 | 2 | E1 / E8 |
| T 思想领袖 | 7 | 2 | T1 / T7 |
| D 数据平台/基准 | 6 | 3 | D4 / D5 / D6（D5 经 A12 交叉核验） |
| **合计** | **106** | **67（63%）** | 高于任务下限（47 条） |

外链层面：57 条**不重测存活**（沿用 2026-12-02 的 48/57 直连 200 基线），按来源构成比例抽 **20 条**读正文比对结论（博客/媒体 10、arXiv 5、官方 4、DOI 1），见 §4。

> **方法学限制（先声明）**：`reports/11-结论与参考文献.md` 内 **0 个 URL**，且正文 **没有任何 `[Rn]/[An]` 式内联引用标记**。因此「编号文献 ↔ 正文结论」的对应只能靠 ①文献表自带的一句话说明、②`reports/附录D-参考文献章节交叉索引.md` 的章节映射、③正文中以来源名/数字出现的表述。凡属推断对应，本文均标注「映射依据」；不能坐实的，按「不可核/待核」处理，不硬判。

---

## 1. 审计对象与基线核对

### 1.1 106 条编号文献的实际构成

实测 `reports/11-结论与参考文献.md` 表内唯一编号 **106 条**：R22 / A20 / P12 / L12 / O10 / M9 / E8 / T7 / D6，与任务给定一致；文件内 URL 数为 **0**（`grep -c http` = 0）。

### 1.2 57 条外链的口径还原

全库（`topics/**` + `reports/**` 非生成件）去重后得到 **62 个唯一 URL**，差额恰好可解释：

```text
62 唯一 URL
 − 2 版权页/仓库自引用（creativecommons.org 许可协议、github.com/biexuxiaoyao/ai-research-lab）
 − 3 实体主页（kiro.dev、tessl.io、onlook.com，2026-07-26 勘误新增，非引用类外链）
 = 57 条正文引用外链
```

57 条来源构成实测与基线完全一致：**博客/媒体/SEO 29 + arXiv 13 + 官方文档/仓库 11 + 期刊 DOI 4**（分类脚本见 §8.1）。这解释了「57 vs 62」的口径差，也说明 2026-12-02 的基线可信。

### 1.3 编号体系的两个内部冲突（影响核验）

- **D 组同号异义**：`reports/11-结论与参考文献.md` 的 D1–D6 是「数据平台与基准测试」，而 `reports/附录C-待验证数据清单.md` 的 D1–D27 是「待验证数据点」。两套编号在正文与附录交叉使用，极易误引（本审计按「参考文献 D 组」口径执行）。
- **A16 与 O6 重复登记**：`DDD-Enforcer` 同时作为 A16（IEEE 2026 论文）与 O6（开源项目）出现，实为同一成果，属重复计数。

---

## 2. 五类错误清单

### 2.1 虚构（2 条）

| 编号 | 原文 | 判定依据 | URL / 检索式 |
|---|---|---|---|
| A1 | CMU. (2025). "On the Perils of Over-Specification in AI-Assisted Development." / 「过度指定性能下降 19%」 | **查无此文**。精确题名检索 0 命中；最接近的真实研究是 RPI+IBM 的《Between Spoilers and Guesswork: Avoiding Over-Specification in Coding Benchmarks》（arXiv 2610.22760），主题是基准题面过度提示，与「19% 性能下降」无关。该条已被 `reports/附录C-待验证数据清单.md` 的 D21 标为待验证，但 `topics/01-需求工程/README.md:13,128` 仍当作已证实结论使用 | 未定位到原文；近似真实文献 <https://gist.science/zh/paper/2610.22760>。检索式：`"On the Perils of Over-Specification in AI-Assisted Development"`；`CMU "Over-Specification" AI-assisted development 2025 19% performance`；`CMU over-specification coding agents 19%` |
| A19 | ICPEC. (2025). AI Code Provenance. / 「AI 代码来源与版权标记」 | **查无此文**。ICPEC 2025 会议录（OASIcs Vol.133）全量目录中无 provenance/attribution 主题论文；检索「AI code provenance ICPEC 2025」仅返回同会议的其他主题（安全漏洞、ChatGPT 教学）与 ICPC 2025 的 copyleft 论文 | 会议录：<https://drops.dagstuhl.de/entities/volume/OASIcs-volume-133>。检索式：`ICPEC 2025 AI generated code provenance copyright paper`；`"AI Code Provenance" ICPEC` |

> 另有 1 条「疑似虚构但保留」：O9 `SKILLJECT (2026) Prompt Injection 安全测试框架` —— 本次未抽检，**不计入**。M9（Netcentric Figma-to-Code 商业案例）检索两轮未定位，按「不可核」处理而非虚构（见 §7）。

### 2.2 作者/年份/题名/机构错误（10 条）

| 编号 | 原文标注 | 实际 | 证据 URL |
|---|---|---|---|
| R4 | DORA. (2025). "Accelerate State of DevOps Report." | 2025 年报告已改名 **"State of AI-assisted software development"**；"Accelerate State of DevOps" 是 2024 及以前名称 | <https://dora.dev/research/2025/dora-report/>、<https://assets.theregister.com/2025/09/24/googlesponsored_dora_report_reframes_ai> |
| R10 | Veracode. (2025). "State of Software Security: Threat Report." | 数据实际出自 2025 年度回顾 **"Threat Research Year In Review – 2025"**；题名非 SOSS 系列 | <https://www.veracode.com/blog/threat-research-year-in-review-2025/> |
| R11 | ReversingLabs. (2025). "Software Supply Chain Security." / 「恶意包同比增长 73%」 | 实际为 **2026 Software Supply Chain Security Report**，2026-01-27 发布（73% 为 2025 年同比）——年份差一年 | <https://www.reversinglabs.com/press-releases/reversinglabs-2026-software-supply-chain-security-report-identifies-73-increase-in-malicious-open-source-packages> |
| R22 | CSA. (2026). "Five Eyes Advisory on AI Code Security." / 「五眼联盟 AI 代码安全建议」 | 实际文件为五眼六机构 2026-05-01 联合发布的 **"Careful Adoption of Agentic AI Services"**（面向 agentic AI 安全，非「代码安全」）；CSA 只发表了分析白皮书，**不是发布者** | <https://www.cisa.gov/resources-tools/resources/careful-adoption-agentic-ai-services>、<https://labs.cloudsecurityalliance.org/research/csa-whitepaper-five-eyes-agentic-ai-guidance-analysis-202605/> |
| L10 | CSA. (2025). "Securing Agentic Applications Guide (v1.0)." / 「Agent 权限治理四层架构」 | 该指南实际由 **OWASP**（GenAI Security Project）发布，非 CSA | <https://genai.owasp.org/resource/securing-agentic-applications-guide-1-0/> |
| D4 | VLAIR Benchmark. (Counsel Stack). / 「法律引用校验基准」 | VLAIR 实际由 **Vals AI** 发布（2025-10-14 行业报告；Berkeley 2025-02 版为前身），「Counsel Stack」查无此机构 | <https://www.vals.ai/industry-reports/vlair-10-14-25> |
| A4 | arXiv:2512.06046. (2025). "AI4UI Benchmark." | 真实题名为 **"Beyond Prototyping: Autonomous, Enterprise-Grade Frontend Development from Pixel to Production via a Specialized Multi-Agent Framework"**（AI4UI 是系统名，不是论文题名）；描述「200 名专家盲审」与原文一致 | <https://arxiv.org/abs/2512.06046> |
| A5 | arXiv:2605.03275. (2026). "Production RAG Failure Modes." | 真实题名为 **"Beyond Similarity Search: A Unified Data Layer for Production RAG Systems"** | <https://arxiv.org/abs/2605.03275> |
| A12 | arXiv:2604.04426. (2026). "ShieldNet." / 「MCP 网络层 MITM 代理防御」 | 真实题名为 **"Network-Level Guardrails against Supply-Chain Vulnerabilities in Agentic Systems"**；论文提出 MCPTool Trojan/MCPTrojanBench，摘要中无 "ShieldNet"、无 MITM 代理 | <https://arxiv.org/abs/2604.04426> |
| A18 | Virginia Tech / William & Mary. (arXiv, 2025). "PII Learning Difficulty and Leakage." | 真实题名 **"Understanding Privacy Risks in Code Models Through Training Dynamics: A Causal Approach"**（arXiv 2512.07814）；作者单位为 William & Mary（A. Velasco）**与 NC State**（S. Fang），非 Virginia Tech | <https://arxiv.org/abs/2512.07814> |

> 轻微（不计入）：A13 题名系改写（真实为 *From Prompt to Process…*，arXiv 2606.04967）；A14 题名系概括（真实为 *Engineering Better Requirements…*，DOI 10.24251/HICSS.2026.515）；A15 题名系概括（真实为 *AI for Requirements Engineering: Industry Adoption…*，arXiv 2511.01324）；A17 未给 arXiv ID，仅内容（21 模块）可核；R13 CISQ 缺年份（最新为 2022 报告）；O5 `braintrustdata/braintrust` 仓库路径不存在（org 下为 `braintrust-sdk-*`/`braintrust-proxy`，产品站为 braintrust.dev）。

### 2.3 链接失效（2 条）

| 链接 | 引用语境 | 判定 | 证据 |
|---|---|---|---|
| <https://usagebox.com/articles/prompt-caching-cost-optimization-claude-gpt-gemini-2026> | `topics/15-模型选型与评估/154-成本管理与优化.md:105,107`，作为 Prompt Caching「90% vs 50% 折扣 / 3-4 倍成本优势」的来源 | **不可达**：curl `-L`（含浏览器 UA）返回 `000`，DNS/连接层失败；2026-12-02 基线中 2 条不可达之一 | `curl -s -o /dev/null -w "%{http_code}"` → `000`（2026-12-03 实测） |
| <https://dl.acm.org/doi/10.1007/s11704-025-41376-3> | `topics/15-模型选型与评估/155-微调与定制.md:164` 来源行：「Kuang et al., ACM TOSEM (2025)」 | **错误域名**：ACM DL 只托管 `10.1145/*` DOI，该 DOI 属 Springer；Crossref 解析为 *Frontiers of Computer Science*, Weng/Feng/Yin/Zhang/Xu, 2026-02-12 | <https://api.crossref.org/works/10.1007/s11704-025-41376-3>、<https://doi.org/10.1007/s11704-025-41376-3> |

> 反爬类**不计**：`deepwiki.com`（429）、`npmjs.com`（403）为反爬拦截，不等同失效；`dl.acm.org` 的 403 同样是反爬，但该条仍计「链接失效」，原因是 DOI 挂错域名（Springer DOI 不可能在 ACM DL 解析），与 403 无关。以上均与基线「403/429 多为反爬」一致。

### 2.4 张冠李戴（7 条）

| 编号/外链 | 正文或文献表所写 | 原始来源实际 | 证据 URL |
|---|---|---|---|
| R1 | 「AI 生成项目同比增长 206%」（文献表 R1 + `topics/07-CICD与DevOps/README.md:34`） | Octoverse 2025：**AI 生成项目中 Shell 脚本使用量 +206%**；AI 相关仓库的另一种口径是 LLM SDK 仓库 **+178%**；不存在「AI 生成项目同比 +206%」这一指标 | <https://techreport.ngo/ai-ml/how-ai-is-reshaping-developer-choice-and-octoverse-data-proves-it/>、<https://www.forbes.com/sites/janakirammsv/2025/11/01/10-key-takeaways-from-github-octoverse-2025-report/> |
| R21 | CSA. (2026). "Research Notes: AI-Generated Code CVE Analysis." / 「2026 Q1 **56** 个 AI 来源 CVE」；正文 `topics/10-安全工程/README.md:11,18` 与 `topics/07-CICD与DevOps/README.md:14,72` 写「56 个 CVE 超过 2025 全年 **3 倍**」 | 可定位的 CSA 研究笔记为：Georgia Tech Vibe Security Radar 截至 2026-03 确认 **74 个** AI 关联 CVE，1→3 月新增速度约 **6 倍**，真实值估计为 5–10 倍（400–700 个）。「56」与「3 倍」在两份 CSA 公开材料中均未出现 | <https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-codegen-vulnerability-debt-20260406-csa/> |
| P12 | LogicMonitor. (2026). Edwin AI. / 「MTTR -85%」；正文 `topics/08-生产运维/README.md:11,25,52,111,164` | 可定位的 Edwin AI 原始案例：ANS Group **告警量 -83%**、500% ROI；Syngenta **MTTR 快 30%**。未见「MTTR -85%」的厂商或客户一手表述 | <https://www.businesswirenews.com/news/home/20261104417166/it>、<https://www.logicmonitor.com/wp-content/uploads/2024/10/LM_CaseStudy_Syngenta_2024_Final.pdf> |
| E8 | 「KubeCon EU. (2026). Gravitee 2026 Survey. / 900+ 组织 API 管理调查」；正文 `topics/08-生产运维/README.md:199`、`topics/16-多Agent系统与协作/README.md:29` | 实际为 Gravitee **"State of AI Agent Security"** 报告（900+ 安全与工程负责人，主题是 Agent 身份/API 密钥治理），**非 API 管理调查**，也未定位到 KubeCon EU 发布记录 | <https://www.gravitee.io/>（AI Security Report 入口）；<https://www.promptmetrics.dev/blog/god-agent-vs-team-of-agents>（转引 900+ 样本） |
| A20 | PurpCode. (NeurIPS, 2025). AI Code Attribution. / 「AI 代码归因技术」 | PurpCode 是 **NeurIPS 2025 的「安全代码生成」后训练方法**（Rule Learning + RL，产出 PurpCode-32B），与「代码归因/attribution」无关；正文 `topics/10-安全工程/README.md:146` 对它的用法（安全规则训练）反而是对的，说明是文献表描述错 | <https://dl.acm.org/doi/10.52202/085713-1844>、<https://aiconfpaper.com/author/Gang%20Wang> |
| D5 | SC-Inject-Bench. (arXiv 2604.04426). / 「10,000+ 恶意 MCP 工具测试集」 | 该 arXiv 论文提出的是 **MCPTrojanBench**（139 个真实 MCP 服务器 + 29 类网络可见攻击），全文摘要无「SC-Inject-Bench」、无「10,000+」。名称虚构 + 规模数据错误 | <https://arxiv.org/abs/2604.04426> |
| 外链 arXiv 2602.19509 | 第 15 章表：「Pyramid MoA — 61% 计算减少（GSM8K）；93.0% vs 98.0% Oracle」 | 论文原文：最高 **42.9%** 计算节省；GSM8K/MMLU 上「接近 **68.1%** Oracle 基线」；MBPP 上拦截 81.6% bug。三个数字均与正文不符 | <https://arxiv.org/abs/2602.19509v1> |

### 2.5 结论越界（2 条 + 3 条越界嫌疑）

| # | 正文结论 | 原文边界 | 判定 | 证据 |
|---|---|---|---|---|
| 1 | `topics/15-模型选型与评估/153-评估基础设施.md:71`：「**3 个法官为最优面板大小** — 分别来自 Anthropic/OpenAI/Google 不同家族」 | Nine Judges 论文结论：9 个前沿法官仅提供约 **2 个独立有效票**，面板 74% 的名义独立性因同错而丢失；**最佳单法官即可匹敌或超过整个面板**。原文不支持「3 个是最优面板」，且「3 个来自三家」无法保证独立性 | **越界** | <https://browse-export.arxiv.org/abs/2605.29800> |
| 2 | `topics/15-模型选型与评估/153-评估基础设施.md:73`：「合规驱动 — **EU AI Act 2027 年分阶段执行使可证明的法官校准成为监管要求**」 | EU AI Act (Reg. 2024/1689) 无「LLM 法官校准」相关条款；2027-08 节点针对 Annex I 高风险系统，与评测面板校准无直接对应 | **越界**（把行业最佳实践写成法定义务） | <https://eur-lex.europa.eu/eli/reg/2024/1689/oj> |
| 3 | `topics/07-CICD与DevOps/README.md:13,164,236`：CircleCI 数据显示「MTTR 升至 72-80 分钟」「PR 审查中位时间增加 400%」 | CircleCI 2026 公开摘要只确认：28M+ 工作流、主分支成功率 **70.8%**（五年最低）、「AI 生成代码故障更多、修复更久」；`72-80 分钟`、`400%` 未在公开材料中定位（完整 PDF 为 gated，未能复核） | **越界嫌疑（待 PDF 复核，暂不计入）** | <https://circleci.com/blog/five-takeaways-2026-software-delivery-report/> |
| 4 | `topics/15-模型选型与评估/152-模型选型决策框架.md:92-99`：HyDRA 行「54.1% 成本节省；激进模式 72.5%」、RouteNLP 行「58% 成本降低；p99 1847→387ms；91% 接受率；ACL 2026」 | HyDRA 摘要只给「86ms 路由延迟 + 4 维能力匹配」；RouteNLP 摘要只给「企业月成本 >$200K、70% 查询可降级、成本改善 >2 倍」。具体 54.1/72.5/58/毫秒数/会议名均未在摘要出现 | **越界嫌疑（待正文 PDF 复核，暂不计入）** | <https://arxiv.org/abs/2605.17106>、<https://browse-export.arxiv.org/abs/2604.23577> |
| 5 | `topics/15-模型选型与评估/152-模型选型决策框架.md:48,51`：「Llama 4 能力接近 GPT-5.4 91-96%」 | 被引的 AIVanguard 页面已把 GPT-5.4 视为「older comparison target」，页面正文未检出 91-96% 表述；futureagi/DataVLab 是否为该数字来源未能确认 | **越界嫌疑（来源不支持，暂不计入）** | <https://aivanguard.tech/llama-4-vs-gpt-5-4-open-source-vs-proprietary-2026/> |

> 计数规则：一条引用只计一个主类；如 R21 同时含「数字错配」与「正文放大」，只计「张冠李戴」。越界嫌疑项须拿到一手 PDF 后再升级为确认错误。

---

## 3. 分层核验明细

### 3.1 R 组（22/22 全核）

| 编号 | 官方/一手线索 | 判定 |
|---|---|---|
| R1 | <https://techreport.ngo/ai-ml/how-ai-is-reshaping-developer-choice-and-octoverse-data-proves-it/> | **报告存在，指标错配** → 计入 §2.4 |
| R2 | <https://stackoverflow.blog/2025/12/29/developers-remain-willing-but-reluctant-to-use-ai-the-2025-developer-survey-results-are-here/> | ✅ 存在（49k 样本、AI 信任度新低），描述成立 |
| R3 | <https://circleci.com/newsroom/circleci-publishes-2026-state-of-software-delivery/> | ✅ 28M+ 工作流、70.8% 主分支成功率均可核；正文附加数字见 §2.5-3 |
| R4 | <https://dora.dev/research/2025/dora-report/> | ❌ 题名/命名错误 → §2.2 |
| R5 | <https://www.thoughtworks.com/radar>（第 34 期，认知债务/harness/SDD） | ✅ 存在；「2025-2026」双年标注可接受 |
| R6 | <https://cast.ai/gartner-market-guide-for-ai-sre-tooling/>、<https://itbrief.co.nz/story/gartner-names-komodor-key-vendor-in-ai-sre-tooling> | ✅ 2029 年 85% 可核（Gartner Market Guide for AI SRE Tooling）；题名缺 "Tooling" 属轻微 |
| R7 | <https://tei.forrester.com/go/Figma/DevMode/>、<https://www.figma.com/es-es/reports/forrester-tei-dev-mode/> | ✅ 351% ROI、NPV $7.9M 可核；委托关系（Figma 委托 Forrester）文献表已注明 |
| R8 | <https://www.sonatype.com/press-releases/q2-2025-open-source-malware-index> | ✅ 188% 可核（年度累计 845,204 个恶意包） |
| R9 | <https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/> | ✅ 存在（100+ 模型 / 80 任务 / Java >70%）；「71.5%」精度为二手转述，**待核**（不计错） |
| R10 | <https://www.veracode.com/blog/threat-research-year-in-review-2025/> | 数据 ✅（206,632；混淆 78,740→1,062,697 = **+1,249.6%**）、题名 ❌ → §2.2 |
| R11 | <https://www.reversinglabs.com/press-releases/reversinglabs-2026-software-supply-chain-security-report-identifies-73-increase-in-malicious-open-source-packages> | 数据 ✅（73%）、年份 ❌ → §2.2 |
| R12 | <https://www.alixpartners.com/newsroom/alixpartners-2026-enterprise-software-technology-predictions-report/> | ✅ 存在（2025-12-11 发布，题为 2026 预测）；原表标「⚠️待验证」，现已可核 |
| R13 | <https://www.it-cisq.org/the-cost-of-poor-quality-software-in-the-us-a-2022-report/> | ✅ 存在（2022 版：CPSQ ≥$2.41T）；**未标年份**，建议补「2022」 |
| R14 | <https://designerfund.com/blog/ai-in-design-2026> | ✅ 存在（2026-05-20，900+ 设计师、60+ 国家） |
| R15 | <https://foundationcapital.com/ideas/how-ai-is-reshaping-design-in-tech> | ✅ 存在，但与 R14 为**同一份联合报告**（Designer Fund × Foundation Capital）→ 重复来源（见 §5） |
| R16 | <https://www.faros.ai/blog/ai-speed-trap-takeaways> | ✅ 存在（22,000 开发者 / 4,000 团队）；题名应为其 *AI Engineering Report / The Speed Trap* |
| R17 | <https://hrsea.economictimes.indiatimes.com/news/industry/software-engineers-with-ai-skills-command-25-higher-salaries-in-singapore/130789909> | ✅ 230,000+ 数据点可核 |
| R18 | <https://motionrecruitment.com/it-salary> | ✅ 2026 Tech Salary Guide 存在 |
| R19 | <https://www.pwc.com/gx/en/issues/artificial-intelligence/jobs-barometer.html>（403 反爬） | ✅ 存在（PwC AI Jobs Barometer 2024）；数据未逐页复核 |
| R20 | <https://www.ibm.com/reports/data-breach> | ✅ 存在（Cost of a Data Breach 2025） |
| R21 | <https://labs.cloudsecurityalliance.org/research/csa-research-note-ai-codegen-vulnerability-debt-20260406-csa/> | ❌ 56/3 倍与 74/6 倍不符 → §2.4 |
| R22 | <https://www.cisa.gov/resources-tools/resources/careful-adoption-agentic-ai-services> | ❌ 发布者/主题双错 → §2.2 |

### 3.2 A 组（20/20 全核，抽样下限 8）

| 编号 | 一手线索 | 判定 |
|---|---|---|
| A1 | 未定位（见 §7） | ❌ 虚构 → §2.1 |
| A2 | <https://www.nber.org/papers/w35275>（*Writing Code vs. Shipping Code*，10 万+ GitHub 开发者，2026-06） | ✅ 存在；「编码非瓶颈（任务级增益≠最终产出）」与原文一致 |
| A3 | <https://arxiv.org/abs/2603.25773>（Christo Zietsman, 2026-03-26） | ✅ 题名与内容一致；缺作者名，属可选补全 |
| A4 | <https://arxiv.org/abs/2512.06046> | ❌ 题名错误（内容描述成立）→ §2.2 |
| A5 | <https://arxiv.org/abs/2605.03275> | ❌ 题名错误 → §2.2 |
| A6 | <https://arxiv.org/abs/2606.03145>（*The Case for Text-to-SQL Friendly Logical Database Design*） | ✅ 主题一致：摘要确有 +A/+P/+R 三种「语义保持的 schema 转换」；题名为概括，可接受 |
| A7 | <https://arxiv.org/abs/2604.04990>（*Architecture Without Architects*） | ✅ 题名一致 |
| A8 | <https://arxiv.org/abs/2604.16323>（*Beyond the 'Diff'*） | ✅ 题名一致 |
| A9 | <https://arxiv.org/abs/2603.21692>（*Reasoning Provenance…*） | ✅ 题名一致 |
| A10 | <https://arxiv.org/abs/2509.22040>（*Your AI, My Shell*：对 Agentic 编码编辑器的 Prompt Injection） | ✅ 主题一致 |
| A11 | <https://arxiv.org/abs/2510.26103>（AI 生成代码安全大规模分析） | ✅ 主题一致（注意：该文结论是 Python 漏洞率最高，与 R9 的 Java 最高口径不同，正文已并列说明） |
| A12 | <https://arxiv.org/abs/2604.04426> | ❌ 题名错误 → §2.2；另见 D5 |
| A13 | <https://arxiv.org/abs/2606.04967>（*From Prompt to Process*，六维过程分类法，2026-06） | ⚠️ 题名系改写（可定位，不计错） |
| A14 | <https://doi.org/10.24251/HICSS.2026.515>（Bluemelhuber & Junker, HICSS 2026） | ✅ 实体存在；题名系概括，建议补原文题名 |
| A15 | <https://arxiv.org/abs/2511.01324>（ISE 2025 workshop @ ASE 2025，55 名从业者） | ✅ 存在；正文 58.2%/69.1%/HAIC 54.4% 与摘要一致 |
| A16 | <https://ieeexplore.ieee.org/document/11418529>（*DDD-Enforcer*，IEEE IISEC 2026） | ✅ 存在（venue 标「IEEE」可接受） |
| A17 | <https://github.com/edtechdev/aied/blob/main/content/en/articles/ase-26-agentic-software-engineering-curriculum.md> | ⚠️ 内容（21 模块）可核；「arXiv, 2026.5」无 ID，收录状态**不可核** |
| A18 | <https://arxiv.org/abs/2512.07814> | ❌ 机构错误 + 题名改写 → §2.2 |
| A19 | <https://drops.dagstuhl.de/entities/volume/OASIcs-volume-133> | ❌ 虚构 → §2.1 |
| A20 | <https://dl.acm.org/doi/10.52202/085713-1844>（PurpCode, NeurIPS 2025） | ❌ 张冠李戴 → §2.4 |

### 3.3 P / L / O 组（抽样 + 扩展）

| 编号 | 一手线索 | 判定 |
|---|---|---|
| P1 | <https://cursor.com/blog/third-era>（*The third era of AI software development*） | ✅ 三时代划分成立；题名微差（AI Coding vs AI software development）不计错。**附注**：该文即「Cursor 35% 内部 PR 由云 Agent 生成」的原始出处——`附录C` D27 将其隔离的理由「来源不可定位」在本次核验下不成立（假阴性风险，见 §5） |
| P3 | <https://github.com/github/spec-kit>（2025-08 创建） | ✅ 存在 |
| P6 | <https://www.crosscheck.cloud/blogs/ai-bug-reporting/>（转引 Sentry 2026 公开基准 94.5% 根因准确率） | ✅ 数据可核，但属**厂商自报基准**；正文已注明「缺乏独立第三方审计」，可接受 |
| P12 | <https://www.businesswirenews.com/news/home/20261104417166/it> | ❌ MTTR -85% 无一手支持 → §2.4 |
| L1 | <https://eur-lex.europa.eu/eli/reg/2024/1689/oj> | ✅ 法规存在、生效/分期节点正确；但正文衍生结论越界 → §2.5-2 |
| L10 | <https://genai.owasp.org/resource/securing-agentic-applications-guide-1-0/> | ❌ 发布机构应为 OWASP → §2.2 |
| L12 | <https://docs.kernel.org/process/coding-assistants.html>、<https://itsfoss.com/news/linux-ai-coding-assistants-policy/> | ✅ 存在（2025 Maintainers Summit 共识；DCO/署名要求均有） |
| O1 | <https://github.com/github/spec-kit>（15.3 万 stars） | ✅ |
| O2 | <https://github.com/penpot/penpot> | ✅ |
| O3 | <https://github.com/langfuse/langfuse> | ✅ |
| O4 | <https://github.com/promptfoo/promptfoo> | ✅ |
| O5 | <https://github.com/braintrustdata/braintrust> → 404；org 下为 `braintrust-sdk-*`/`braintrust-proxy` | ⚠️ 产品存在，仓库标识错误（不计入五类，见 §5） |
| O6 | 同 A16（<https://ieeexplore.ieee.org/document/11418529>） | ✅ 但与 A16 重复 |
| O7 | <https://github.com/jj-vcs/jj>（32.7k stars；源自 Google） | ✅ 存在；「(Google)」为起源标注，现为社区项目，可接受 |
| O8 | <https://github.com/meta/sapling>（facebook/sapling 301 → meta/sapling） | ✅ 存在 |
| O10 | <https://registry.npmjs.org/@forge-framework%2Fcli>（v1.2.0，AI-SBOM CLI） | ✅ 存在（npm 网页 403 为反爬） |

### 3.4 M / E / T / D 组（抽样）

| 编号 | 一手线索 | 判定 |
|---|---|---|
| M1 | <https://www.infoq.com/articles/culture-trends-2026/>（InfoQ Culture & Methods Trends 2026） | ⚠️ InfoQ 2026 趋势报告存在，但文献表题名 "AI's Impact on Developer Workflow" 未定位；「编码从来不是瓶颈」亦未在该文检出 → **不可核**（§7） |
| M9 | 未定位 Netcentric「Figma-to-Code 商业案例」 | **不可核**（§7） |
| E1 | <https://0xzx.com/zh-tw/2026032600296178720.html>（theCUBE 于 KubeCon EU 2026 采访 Spotify/CNCF） | ✅ Spotify KubeCon EU 2026 分享存在；正文「47% goalie workload」未核 |
| E8 | <https://www.gravitee.io/>（State of AI Agent Security） | ❌ 主题/会议归属错 → §2.4 |
| T1 | <https://x.com/karpathy/status/1886192184808149383>（2025-02-02） | ✅ 概念提出时间/人物正确 |
| T7 | <https://gitnation.com/contents/from-prompt-spaghetti-to-bounded-contexts-ddd-for-agentic-codebases>（Nikita Golovko） | ⚠️ 讲者/主题可核；「Siemens」任职未证实 → 不可核项（不计错） |
| D4 | <https://www.vals.ai/industry-reports/vlair-10-14-25> | ❌ 机构错误 → §2.2 |
| D5 | <https://arxiv.org/abs/2604.04426> | ❌ 张冠李戴 → §2.4 |
| D6 | <https://www.swebench.com/>、<https://arxiv.org/abs/2310.06770> | ✅ 存在 |

---

## 4. 57 条外链审计：抽 20 条读正文比对结论

### 4.1 抽样规则

- **不重测存活**：沿用 2026-12-02 实测基线（直连 200 者 48/57；403/429 反爬；不可达 2 条）。
- **按构成等比例分层**：博客/媒体 29 条抽 10、arXiv 13 条抽 5、官方文档/仓库 11 条抽 4、期刊 DOI 4 条抽 1，共 20 条。
- **组内风险优先**：优先抽「正文挂了具体数字/被高权重章节引用」的条目。
- 身份核验工具：arXiv API（题名/作者/日期/摘要）、Crossref/Zenodo API（DOI）、GitHub/npm/crates.io API（包/仓库）、原文抓取（题名 + 关键数字 grep）。

### 4.2 20 条抽样结果

| # | 外链 | 被引语境 | 核验结果 |
|---|---|---|---|
| 1 | <https://arxiv.org/abs/2602.19509v1> | 第 15 章 Pyramid MoA 行（61%/93.0% vs 98.0%） | ❌ **不支持**：原文 42.9% 计算节省、68.1% Oracle → §2.4 |
| 2 | <https://browse-export.arxiv.org/abs/2605.29800> | 第 15 章「3 个法官最优面板」 | ❌ **与结论相反**：9 法官≈2 有效票 → §2.5-1 |
| 3 | <https://browse-export.arxiv.org/abs/2601.06007v1> | 第 15/18 章「缓存策略 61% 成本降低 / 90% vs 50% 折扣 / 3-4 倍优势」 | ⚠️ **部分支持**：论文确证缓存对多轮 Agent 的成本/延迟影响；61%、3-4 倍为正文推算，摘要未给 → 待核 |
| 4 | <https://browse-export.arxiv.org/abs/2604.23577> | 第 15 章 RouteNLP 行（58% / p99 1847→387ms / ACL 2026） | ⚠️ **部分支持**：论文存在且主题一致；具体数字与会议名未在摘要 → 待核 |
| 5 | <https://export.arxiv.org/abs/2606.03043> | 第 15 章「LLM 法官彼此高度一致但与人类弱一致」 | ✅ **支持**（法官间一致性≠人类对齐，几何检验） |
| 6 | <https://llm-stats.com/benchmarks/multi-swe-bench> | 第 15 章「参考来源（部分待验证）」 | ✅ **支持**（榜单页；其 Paper 指向 arXiv 2504.02605） |
| 7 | <https://aivanguard.tech/llama-4-vs-gpt-5-4-open-source-vs-proprietary-2026/> | 第 15 章「Llama 4 接近 GPT-5.4 91-96%」 | ❌ **不支持**：页面已把 GPT-5.4 降为旧靶标，未检出该比例 → 越界嫌疑 §2.5-5 |
| 8 | <https://futureagi.com/blog/llm-benchmarking-compare-2025/> | 第 15 章「futureagi.com LLM Benchmarks 2026」 | ✅ **支持**（页面 H1 即 *LLM Benchmarks 2026*） |
| 9 | <https://dev.to/tokenmixai/llm-api-pricing-in-2026-i-put-every-major-model-in-one-table-3lk9> | 第 15 章 API 定价全览（$0.28 vs $15 等） | ⚠️ **部分支持**：页面确为 40+ 模型价格表（$0.05–$180/M）；逐格数字未核 → 待核 |
| 10 | <https://thenextweb.com/news/deepseek-v4-pro-75-percent-price-cut-permanent> | 第 15 章 DeepSeek 75% 永久降价 | ✅ **支持**（V4 Pro 输出 $0.87/M，75% 折扣永久化） |
| 11 | <https://usagebox.com/articles/prompt-caching-cost-optimization-claude-gpt-gemini-2026> | 第 15 章缓存折扣来源 | ❌ **不可达**（`000`）→ §2.3 |
| 12 | <https://www.digitalapplied.com/blog/self-host-frontier-models-tco-analysis-2026> | 第 15 章自托管 TCO 四线模型 | ⚠️ **部分支持**：页面主题匹配（GPU/人力/拐点）；$25K/月等数字未核 → 待核 |
| 13 | <https://www.oreilly.com/radar/designing-effective-multi-agent-architectures/> | 第 16 章参考文献 4 | ✅ **支持**（200，题名一致） |
| 14 | <https://cognition.ai/blog/devin-annual-performance-review-2025> | 第 16 章参考文献 8 | ✅ **支持**（题名一致，已跳转 cognition.com） |
| 15 | <https://deepwiki.com/langchain-ai/langgraph-101/6-multi-agent-patterns> | 第 16 章参考文献 3 | ⚠️ **不可读**（429 反爬；DeepWiki 为 AI 生成百科，本身不宜作一手来源） |
| 16 | <https://github.com/anthropics/claude-code/issues> | 第 16 章引用 #8775 / #10599 / #3013 | ✅ **支持**：3 个 issue 均存在（closed，多 Agent 编排主题）；链接为 issues 首页，精度不足 |
| 17 | <https://docs.rs/crate/aura-merge/latest> | 第 16 章参考文献 12 | ✅ **支持**（v0.1.0 存在） |
| 18 | <https://www.npmjs.com/package/nerveplane> | 第 16 章参考文献 14 | ✅ **支持**（registry v0.17.0；网页 403 为反爬） |
| 19 | <https://about.gitlab.com/blog/introduction-to-gitlab-duo-agent-platform/> | 第 16 章参考文献 7 | ✅ **支持**（题名一致） |
| 20 | <https://dl.acm.org/doi/10.1007/s11704-025-41376-3> | 第 15 章「Kuang et al., ACM TOSEM (2025)」 | ❌ **不支持**：解析为 Weng 等《Frontiers of Computer Science》2026-02 → §2.3/§2.2 |

**汇总**：支持 10（#5,6,8,10,13,14,16,17,18,19）、部分支持/待核 4（#3,4,9,12）、不支持/相反 4（#1,2,7,20）、不可达 1（#11）、反爬不可读 1（#15）。即：**抽样 20 条中，能明确支持所引结论的 10/20；明确不支持 4/20，另有 4 条需一手 PDF 才能定论。**
> 注：外链层面的「不支持」与五类错误的计数口径不同——例如 #7 aivanguard 仅列为「越界嫌疑」而不计入张冠李戴（无法排除数字出自同段的 futureagi/DataVLab），#20 同时计「链接失效」与「作者/机构错误」时只取主类。

### 4.3 外链层面的定性结论（回答「29 条博客/SEO 来源能否支撑研究报告定位」）

- **arXiv 13 条全部身份可核**（ID、题名、日期），但**引用方式不可靠**：正文把论文数字/结论串位（Pyramid MoA 的 42.9%→61%、68.1%→98.0%；Nine Judges 的「单法官可敌面板」→「3 法官最优」），说明「有链接」不等于「引对了」。
- **官方 11 条全部真实存在**，其中 1 条仓库路径错（O5）、1 条链接粒度过粗（GitHub issues 首页）。
- **DOI 4 条中 3 条可正确解析**（Crossref/Zenodo/ASCE），1 条错挂 ACM DL（实为 Springer）。
- **博客/媒体/SEO 29 条**：本次抽样 10 条中，**8 条可直接读取**（usagebox 不可达，deepwiki 429 反爬不可读），但性质多为二手汇总/营销内容（futureagi、aivanguard、datavlab、digitalapplied、usagebox、morphllm 等），且被大量用于「参考来源（部分待验证）」式罗列，而非句级引用。**结论：作为线索可以，作为「研究报告」的论据支撑不合格**——尤其第 15 章的成本/定价/路由数字几乎全部建立在博客汇总之上。
- **来源多样性被高估**：29 条博客外链中 **futureagi.com 一家独占 5 条**（17%）；编号文献侧 R14 与 R15 实为同一份联合报告（Designer Fund × Foundation Capital），计入两条属重复计数。

---

## 5. 其他结构性问题（不计入五类，但影响可信度）

| 问题 | 事实 | 证据 |
|---|---|---|
| 编号文献与正文零内联引用 | 106 条编号只出现在文献表与附录 D；正文用「来源名/数字」而非 `[R1]` 标记，无法机器追溯 → 本审计的「张冠李戴」只能靠附录 D 映射与数字比对，覆盖受限 | 全库 74 个正文 md 扫描 R/A/P/L/O/M/E/T/D 编号：仅命中文献表、附录 D 与 Mermaid 节点误匹配（如 `R1["..."]`），无真实内联引用 |
| 重复来源计入「来源数量」 | R14（Designer Fund）与 R15（Foundation Capital）是同一份联合报告 *AI in Design 2026*；A16 与 O6 是同一成果 DDD-Enforcer | <https://designerfund.com/blog/ai-in-design-2026>、<https://foundationcapital.com/ideas/how-ai-is-reshaping-design-in-tech> |
| 审计假阴性风险（反向） | `附录C` D27 以「来源不可定位」隔离了「Cursor 35% 合并 PR 来自自主 Agent」，但 P1 官方博客即该数字出处（35% of internal PRs by cloud agents）→ 隔离理由不成立，属旧审计另一类假阴性 | <https://cursor.com/blog/third-era> |
| 二手转述精度 | 71.5%（Veracode Java 失败率）、94.5%（Sentry Seer）均为二手/自报口径，正文未标样本量 | <https://www.veracode.com/press-release/ai-generated-code-poses-major-security-risks-in-nearly-half-of-all-development-tasks-veracode-research-reveals/>、<https://www.crosscheck.cloud/blogs/ai-bug-reporting/> |
| 已自标「待验证」仍进正文 | A1（附录C D21 已标待验证）仍在 `topics/01-需求工程/README.md:13,128` 作为「反直觉」核心结论（19% 性能下降）；文献表 ⚠️ 组 R12–R22 共 11 条本次全部可定位，但其中 R21/R22 有数据/归属错误（见 §2.4、§2.2），说明「标了待验证」不等于风险已受控 | `topics/01-需求工程/README.md:13,128`；§3.1 表 |
| 附录 D 索引残缺 | 附录 D 99 条，缺 T1–T7 整组（见 `audit/2026Q4/01-baseline.md` 1d），且 7 条编号正文有、附录无 | 同左 |
| 编号冲突 | 参考文献 D1–D6 与附录 C D1–D27 同号异义，跨文档引用易错 | `reports/11-结论与参考文献.md:206-211` vs `reports/附录C-待验证数据清单.md` |

---

## 6. 修正建议（按优先级）

| 优先级 | 动作 |
|---|---|
| **P0（发布前必改）** | ① R1 改为「Octoverse 2025：AI 生成项目中 Shell 脚本使用量 +206%」，或删除该数字及其在 `topics/07-CICD与DevOps/README.md:34` 的转述；② 第 15 章 Pyramid MoA 行改为 42.9%/68.1%；③ 删除/替换第 15 章「3 个法官最优」「EU AI Act 要求法官校准」两处结论；④ A1、A19 从文献表删除或降级为「查无此文」；⑤ 修正 `dl.acm.org` 链接为 `https://doi.org/10.1007/s11704-025-41376-3`，作者改为 Weng 等、期刊 FCS 2026 |
| **P1** | ⑥ 修正 R4/R11/R22/L10/D4 的书目信息；⑦ A4/A5/A12 改用真实题名；⑧ A18 机构改为 William & Mary / NC State；⑨ P12 的 -85% 删除或改为「厂商自报（未获一手确认）」；⑩ E8 改为「Gravitee《State of AI Agent Security》900+ 样本」；⑪ D5 改名 MCPTrojanBench（139 服务器/29 攻击），删除 10,000+；⑫ R21 改为 74 条/6 倍并注明截至 2026-03 |
| **P2** | ⑬ 对 29 条博客/SEO 来源统一加「二手汇总」等级标注，禁止直接支撑量化结论；⑭ 建立「链接快照 + 90 天复测」机制（优先 usagebox、deepwiki、mint 类易失效站）；⑮ 合并 R14/R15、A16/O6 重复来源；⑯ D 组编号加前缀（如 REF-D vs DATA-D）；⑰ 在正文关键结论加 `[Rn]` 内联编号，恢复可追溯性；⑱ 用可用一手源替代 usagebox 的缓存折扣引用 |

---

## 7. 不可核项与「已尝试」检索记录（按验收要求）

| 项 | 结论 | 尝试过的检索式 / 操作 |
|---|---|---|
| A1 | **不可核 → 判定虚构**（见 §2.1） | `"On the Perils of Over-Specification in AI-Assisted Development"`；`CMU "Over-Specification" AI-assisted development 2025 19% performance`；`over-specification AI coding 19% performance drop`（仅得 RPI/IBM arXiv 2610.22760 与 Ziskind 论文，均非该题） |
| A19 | **不可核 → 判定虚构**（见 §2.1） | `ICPEC 2025 AI generated code provenance copyright paper`；`"AI Code Provenance" ICPEC`；并全量抓取 <https://drops.dagstuhl.de/entities/volume/OASIcs-volume-133> 目录检索 `provenance/attribution` → 0 命中 |
| M1 | **不可核**：文献表题名 "AI's Impact on Developer Workflow"（InfoQ 2026.3）未定位；正文「编码从来不是瓶颈」无法回指该文 | `InfoQ "AI's Impact on Developer Workflow" 2026`；`InfoQ 2026 AI coding not the bottleneck`；`site:infoq.com AI developer workflow 2026` |
| M9 | **不可核**：Netcentric「A Business Case for Figma-to-Code Automation」(2025) 未定位 | `Netcentric "Figma-to-Code" business case automation`；`netcentric figma to code business case 2025`；Netcentric 官网检索仅得 Adobe/AEM 案例白皮书 |
| T7（Siemens 归属） | **不可核**：讲者与主题可核（GitNation《From Prompt Spaghetti to Bounded Contexts》），但「Siemens」任职未证实 | `Golovko Siemens DDD AI domain-driven design agent 2026`；`Nikita Golovko Siemens`；GitNation 讲者页未标 Siemens |
| A17（arXiv 收录） | **不可核**：内容（21 模块）可核，但「ASE-26 (arXiv, 2026.5)」无 arXiv ID，无法核收录状态 | `"Agentic Software Engineering Curriculum" arXiv 2026 21 modules`；arXiv 站内检索 `Agentic Software Engineering Curriculum` → 未定位到对应预印本 |
| O9 SKILLJECT | **未抽检**（不在分层样本内，本次不作判定） | — |
| P1 日期 | 页面可核但「2026」发布时间未取到精确日 | 抓取 <https://cursor.com/blog/third-era>（title 确认） |
| R19 数据 | 页面 403 反爬，未能逐页核数据（仅确认报告存在） | `PwC AI Jobs Barometer 2024` + 直接访问官网（403） |

---

## 8. 复现方法附录

### 8.1 外链口径复现（57 条）

```bash
# 全库唯一 URL 去重（topics/** + reports/** 非生成件）
python3 - <<'PY'
import re,pathlib
URL=re.compile(r'https?://[^\s<>"\'()\[\]{}（），。；、]+')
s={}
for p in list(pathlib.Path('topics').rglob('*.md'))+[q for q in pathlib.Path('reports').rglob('*.md')
        if 'split' not in str(q) and 'pdf-ready' not in str(q)]:
    for m in URL.finditer(p.read_text(encoding='utf-8',errors='ignore')):
        s.setdefault(m.group(0).rstrip('.,;:!?`）]，'),set()).add(str(p))
boiler=[u for u in s if 'creativecommons' in u or 'biexuxiaoyao' in u]
entity=[u for u in s if any(d in u for d in ('kiro.dev','tessl.io','onlook.com'))]
cites=[u for u in s if u not in boiler and u not in entity]
print(len(s), len(boiler), len(entity), len(cites))   # → 62 2 3 57
PY
```

### 8.2 arXiv 身份批量核验（25 个 ID）

```bash
curl -s "https://export.arxiv.org/api/query?id_list=2603.25773,2512.06046,2605.03275,2606.03145,2604.04990,2604.16323,2603.21692,2509.22040,2510.26103,2604.04426,2606.04967,2512.07814,2511.01324,2602.19509,2605.29800,2601.06007,2604.23577,2605.17106,2606.13241,2606.03043,2603.18096,2510.14453,2505.02279,2510.12120,2510.18893&max_results=30"
```

### 8.3 DOI 解析

- <https://api.crossref.org/works/10.1007/s11704-025-41376-3> → Frontiers of Computer Science，Weng 等，2026-02-12
- <https://api.crossref.org/works/10.37547/tajet/v8i2-319> → The American Journal of Engineering and Technology，Nutakki，2026-02-09（期刊质量存疑，属低可信来源）
- <https://api.crossref.org/works/10.1061/JCCEE5.CPENG-6386> → Journal of Computing in Civil Engineering，Du 等，2026-03（Text2BIM，引用正确）
- <https://zenodo.org/api/records/19142775> → Ivchenko，*Fine-Tuning Economics*，2026-03-21（Zenodo 自存档，非同行评审）

### 8.4 仓库/包核验（O 组）

- GitHub API：`/repos/github/spec-kit`、`/repos/penpot/penpot`、`/repos/langfuse/langfuse`、`/repos/promptfoo/promptfoo`、`/repos/jj-vcs/jj`、`/repos/meta/sapling`（200）；`/repos/braintrustdata/braintrust`（404）
- npm registry：`nerveplane@0.17.0`、`@forge-framework/cli@1.2.0`
- crates.io：`aura-merge@0.1.0`、`weave-crdt`（0.2.8 存在于版本历史，当前 0.7.0）、`vellaveto-engine@6.1.1`
- GitHub issues：`anthropics/claude-code#8775`、`#10599`、`#3013` 均存在（closed）

### 8.5 外链可达性抽测（2026-12-03，含浏览器 UA）

| URL | HTTP |
|---|---|
| usagebox.com 文章 | **000（连接失败）** |
| deepwiki.com 页面 | 429（反爬） |
| npmjs.com/package/nerveplane | 403（反爬） |
| dl.acm.org DOI 页 | 403（Cloudflare；且域名本身错误） |
| 其余抽样链接（11 条 HTML 页面 + 5 条 arXiv 摘要页） | 200（cognition.ai 301→cognition.com；`arxiv.org/abs/2512.06046` 抽测 200） |

---

## 9. 验收自检

- [x] 五类错误逐类计数并列表（§2.1–§2.5）
- [x] 每条判定附 URL（不可核项例外，按 §7 给检索式）
- [x] 分层核验覆盖：R 22/22、A 20/20、P 4、L 3、O 9、M 2、E 2、T 2、D 3（共 67/106，高于任务下限 47）
- [x] 外链 57 条不重测存活，抽 20 条比对「链接内容是否支持所引结论」（§4）
- [x] 已解释 57 与 62 的口径差（§1.2）
- [x] 仅写本文件，未改动 `reports/`、`topics/`、`site/`、`evidence/`
