---
title: "时效性复查：4a 五维 / 4b Ch11 合规 / 4c 实证基线（task-5）"
date: "2026-12-03"
lang: zh-CN
owner: "chronologist"
---

# 时效性复查（时间基准 2026-12）

> 对象：`ai/ai-research-lab` v2 工作树。报告定稿日 `2026-07-26`，但正文 139 个文件的页面日期仍为 `2026-06-18`（见 `audit/2026Q4/01-baseline.md`），因此 2026-07 之后的变化基本未进入正文；2026 年下半年（尤其 8–12 月）的关键更替全部落在报告视野之外。
> 方法：先按 4a/4b/4c 在正文定位到行；再以 2026-12 为基准检索一手源（官方文档/EUR-Lex/法院文书/官方博客）或权威二级源；最后给三档判定。判定只对「时效」负责，不重复 facts/hallucination 核查（那部分见 task-2/3/4）。
> 三档口径：**已过时**＝结论事实错误、或核心数据/版本/时间表已被取代；**需更新**＝分析框架仍成立，但数字、版本号、清单或时间表要改；**仍成立**＝无需改动。
> 行号约定：`reports/split/NN-*.md` 是 52 个发布页的拆分页（`topics/` 同源文件不重复列行号）；引用格式 `文件:行号`。

---

## 0. 结论速览

| # | 维度 | 报告位置 | 判定 | 一句话 |
|---|------|----------|:----:|--------|
| 4a-1 | Ch15 模型能力/性价比路由矩阵 | `15-…:11, 28, 79, 168-178, 191-200, 204-248, 450-479, 578-591, 770-778` | **已过时** | 纵轴（SWE-bench Verified）已被官方弃用/归档，模型版本与价格表整体落后两代 |
| 4a-2 | Ch18 上下文工程约束 | `18-…:208-244, 245-296, 297-362, 699-712`；旁证 `14-…:385-403` | **需更新**（局部已过时） | context rot 原则仍成立，但「128K/200K 预算」「2024 年末模型排名」「30K 硬上限」已被 1M 窗口 + compaction 实践取代 |
| 4a-3 | Ch14 MCP 与其他互操作协议生态 | `14-…:283-294, 312, 605-616`；`16-…:302-333` | **已过时** | 规范已升到 MCP 2026-07-28（无状态核心），治理转入 AAIF，规模从 2.1 万服务器量级变为官方 Registry 7.9 万条 |
| 4a-4 | IDE/CLI/无头 Agent 形态演进 | `14-…:89-158`（Cursor 2.0/Windsurf 13/SWE-1.6/35% 合并 PR） | **需更新**（三路径分类仍成立） | Cursor 3 → 并入 SpaceX → 更名 Grok Build；后台/无头 Agent 成为 CLI 标配 |
| 4a-5 | 主流框架格局 | `16-…:230, 256-262`；`17-…:117, 127, 920` | **需更新** | AutoGen 并入 Microsoft Agent Framework 1.0；LangChain/LangGraph 1.0；Claude Agent SDK 成熟 |
| 4b | Ch11 合规（EU AI Act / 版权判例） | `11-…:11, 26, 30, 89-135, 166-190, 317-329` | **实质性落后** | 1 条核心法律结论被上诉法院改写、2 个时间表被推迟、3 条重要判例/规则缺失 |
| 4c-1 | SWE-bench 饱和与污染 | `15-…:11, 28, 79`；`18-…:699-712` | **已过时** | 2026-02-23 OpenAI 停止上报；2026-09-01 Vals AI 归档为 saturated（97%） |
| 4c-2 | 新一代基准 | `15-…:79` | **需更新** | 报告点名清单不完整，需加入 Terminal-Bench 2.x、DeepSWE、EC-SWE、SWE-bench Pro V2 |
| 4c-3 | 2026 中后期 RCT | `15-…:117-128`；`11-…:333-343` | **已过时** | 基线仍是 2025 企业试点；2026 已有 4,867 人三场 RCT（+26.08%）与 METR 后续实验 |

**一句话回答指令问题**：五维里 **Ch15 模型/价格路由矩阵** 与 **Ch14 MCP 协议生态** 两维已过时；Ch18 上下文约束、IDE/CLI 形态、框架格局三维属「需更新」。**Ch11 有实质性落后**——不是措辞问题，而是「Copilot 案的判决状态与法律结论」「EU AI Act 高风险时间表」「开源许可司法规则」三处会直接误导工程决策。

---

## 1. 4a：五个维度逐项对照

### 1.1 Ch15 模型能力/性价比路由矩阵 —— 判定：**已过时**

报告位置与原文要点：

- `15-15-模型选型与评估.md:11`（TL;DR）：「SWE-bench Verified/Pro 排行榜是动态战场，Claude Code 在确定性代码生成上领先（98.4%）」。
- `:79`：「SWE-bench Verified 面临数据污染争议……LiveCodeBench、SWE-bench Pro 和 APEX-SWE 成为更受关注的替代基准」。
- `:83-95`：梯队表（Claude Opus 4 / Sonnet 4、GPT-4o、o3；Gemini 2.5 Pro、DeepSeek-V3/R1；Llama 4、Qwen3）；`:92-93` Gemini 3 Flash / DeepSeek-V4 均 76.2%。
- `:168-178`：能力-成本二维图，标注「2026 Q2」，纵轴 SWE-bench Verified，Claude 15 USD/88.6%、GPT-5 12/82.6、Gemini 3 5/79.8、DeepSeek V4 0.87/76.2。
- `:191-200`：模型定位表（Claude 88.6%、GPT-5 82.6%、Gemini 3 79.8%、DeepSeek V4 76.2%、Llama 4、Mistral）。
- `:204-248`：80/15/5 路由矩阵与四档价位（DeepSeek V4 $0.14、Gemini 3 $5、Claude $15、GPT-5 $12）。
- `:450-479`、`:578-591`：两张定价表（Opus 4.6 $5/$25、GPT-5.5 $5/$30、GPT-5.4 Pro $30/$180、Gemini 3.1 Pro $2/$12、DeepSeek V4 Pro $0.435/$0.87 等）。
- `:770-778`：总结仍以「Claude Opus 4.8 88.6% 统治 SWE-bench / GPT-5.4 统治终端 / DeepSeek V4 Pro 93.5% 统治 LiveCodeBench」收尾。

2026-12 基准下的实际状态：

1. **纵轴已失效**。SWE-bench Verified 在 2026-02-23 被 OpenAI 停止上报（审计发现至少 **59.4%** 题目存在测试设计缺陷，功能正确的提交被判错，且「increasingly contaminated」，官方建议改用 SWE-bench Pro），见 [OpenAI: Why we no longer evaluate SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)；2026-09-01 Vals AI 将其归档为 saturated（500 题，最高 **97.00%**、第三名 96.20%，不再跑新模型），见 [Vals AI 归档页](https://www.vals.ai/benchmarks/swebench) 与 [arXiv:2610.38977](https://arxiv.org/html/2610.38977v1) 的独立复核。**用一张饱和/弃用榜做选型纵轴，结论方向本身失真。**
2. **模型版本整体落后两代**。现行主力：Claude Opus 5.5（2026-09-22 发布，1M 上下文，**$4/$20**，知识截止 2026-06，自适应思考常开）与 Sonnet 5.5（$2/$10）、Fable 5.2（$8/$40），见 [Anthropic 官方定价页](https://platform.claude.com/docs/en/about-claude/pricing) 与 [Claude Opus 5.5 模型页](https://platform.claude.com/docs/en/models/opus-5-5/overview)；GPT-6 Astra（2026-09 上线，**1,050,000** 上下文，$10/$50，>272K 输入按 2× 输入/缓存、1.5× 输出计费），见 [OpenAI GPT-6 Astra 模型页](https://developers.openai.com/api/docs/models/gpt-6-astra)；Gemini 4 Argon（2026-10-14 起提供，**1M** 上下文、$2/$10 首发价、缓存输入 95% 折扣），见 [Google 官方博客](https://blog.google/intl/zh-tw/products/explore-get-answers/introducing-gemini-4-argon/)；DeepSeek-V4-Pro-0813 与 V4.1-Flash-1017（均 1M，峰时 **$1.32 输入 / $0.044 缓存 / $3.96 输出**；Flash **$0.30 / $0.006 / $1.20**），见 [DeepSeek 官方定价页](https://api-docs.deepseek.com/quick_start/pricing)。
3. **中间代际被跳过**。报告点名的 Claude Opus 4.8、GPT-5.4/5.5、Gemini 3.1 已被 Opus 5/5.5、GPT-6、Gemini 4 取代；报告时代的 Gemini 3.5 Pro 实际 **已确认不再发布**（2026-09-30 Google 对 Reuters 表态，由 Gemini 4 Argon 接替），见 [AI 革命社整理](https://ai-revolution.co.jp/media/what-is-gemini-3-5-pro/)。
4. **路由矩阵的经济性失效**。`:212-234` 的「常规 80% 用 $0.14/M、15% 用 $5/M、5% 用 $15/M」与 2026-12 实际价目对不上：DeepSeek 已改为峰谷计价（峰时输出 $3.96），旗舰自身就是多档位（GPT-6 272K 加价、Gemini 4 缓存 95% 折扣、Opus 5.5 缓存读取仅 10% 基价）；`80/15/5` 只能作为方法论模板，具体档位需按新价目重算。`:479` 的「DeepSeek V4 Pro 75% 促销 2026-05 转永久」已被 2026 年峰谷计价取代。
5. **仍成立的部分**：`:180-187` 的六维权重框架（能力/成本/延迟/隐私/合规/生态）、`:237-248` 的「路由降本」方向、Prompt Caching 是首要成本杠杆、按任务类型分层选型——这些方法论无需改，但支撑数字必须整体换掉。

**判定：已过时（数据与纵轴）＋需更新（框架保留、数字重算）。**

### 1.2 Ch18 上下文工程约束 —— 判定：**需更新（局部已过时）**

报告位置与原文要点：

- `18-18-提示工程与上下文工程.md:208-244`：以 **128K token 窗口**为基准的预算分配表（System 10-15%、Tools 10-15%、RAG 20-25%……）。
- `:229-232`：引 ainl-context-compiler（2026）工业共识——压缩触发点 70% 利用率、**无论理论窗口多大总上下文保持 ~30K tokens**。
- `:284-295`：「2025 年已废止 ROUGE/Embedding 评估，改探针式评估」。
- `:297-362`：长上下文衰减分级表、Databricks/BABILong/RULER 数据、**「模型长上下文健壮性排名（2024 年末）」**（Gemini 1.5 Pro、GPT-4o、Claude 3.5 Sonnet 为最佳档）。
- `:699-712`：SWE-bench Verified 2024-2025 榜单（Trae 71%、Warp 71%、人类 67-73%，结论「已接近人类基线」）。
- 旁证 `14-…:385-403`（14.4.1）：以 **200K 窗口**为基准的 Claude Code 预算，自动压缩在 ~95%（190K）触发。

2026-12 基准下的实际状态：

1. **窗口前提已过时**：当前一线模型名义窗口普遍 1M——Opus 5.5（1M / 128K 输出）、GPT-6 Astra（1,050,000 / 922K 输入）、Gemini 4 Argon（1M 输入、Long Decode 下输出可到 1M）、DeepSeek V4（1M）。保留「128K 预算表」会让 2026 年的读者按错误分母做分配；应改为「名义 1M 窗口 + 有效上下文预算 + 压缩触发点」三段式。
2. **「30K 硬上限」不再是共识**：2026H2 的主流工程答案是「按信号压缩」而不是「永远 ≤30K」。Anthropic 2026-03-20 的 context engineering cookbook 把策略归为 **memory / compaction / tool clearing** 三类，并明确 context rot 的存在，见 [Claude Cookbook: Context engineering](https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools)；AutoCompact（2026-10，[arXiv:2610.02163](https://browse-export.arxiv.org/abs/2610.02163)）把「何时压缩」做成可学习策略，在 SWE-bench Verified +9.2pp、SWE-PolyBench Verified +5.0pp，并覆盖 256K 不溢出与 16K 回退压缩两种预算。30K/70% 可作为一类保守基线保留，但不能写成「工业共识」。
3. **衰减数据与模型排名必须换**：`:301-307`、`:352-362` 的模型与结论（GPT-4o/Claude 3.5/Gemini 1.5）已被 2026 旗舰取代；但「context rot / 有效上下文远小于名义窗口」的机制判断 **仍成立**（Chroma 2025 的 18 模型实验、Anthropic cookbook 与 AUTOCOMPACT 均复述该结论），需用 2026 数据重写曲线。
4. **探针式评估判断仍成立**（`:286`），但需补充 2026 的新口径：压缩评测要看任务成功率与成本联合，不只是 Recall/Artifact 探针。
5. **需注意的自相矛盾**：Ch18 说 128K/30K，Ch14.4 说 200K/190K，两套预算互不衔接，且都早于 1M 窗口事实。

**判定：需更新；其中「128K 预算表」「2024 年末排名」「SWE-bench 榜单」三块属已过时。**

### 1.3 Ch14 MCP 与其他互操作协议生态 —— 判定：**已过时**

报告位置与原文要点：

- `14-14-Agent-Harness与运行时.md:283`（14.2.1）：MCP SDK 月下载 2026-03 达 **9700 万**（970×/18 个月）；去重公共服务器 2026 中 **21,000+**；89.4% 采用 2025-03-26 稳定协议、93% 使用 Streamable HTTP；2025.12 捐献给 Linux Foundation AAIF。
- `:289-294`（14.2.2）：2025-11-25 规范为最新（Tasks 实验、Sampling 工具调用、JSON Schema 2020-12 默认等）；**2026 年 5 月** IETF 草案提议 MCP 工具名称 IANA 注册表。
- `:312`（14.2.4）：**33+** 个注册表/市集（Glama 21,500+、MCP.so 20,000+、PulseMCP 12,650、Smithery 7,000-8,000）。
- `:605-616`（14.6.2）与 `16-…:302-333`（16.2.1）：Agent 间通信三模式；A2A/MCP/ACP/ANP 协议对比表（「2025 年三足鼎立」）。
- `:205`：工具层仍以「9700 万 SDK 下载、21K+ 服务器」为 MCP 规模注脚。

2026-12 基准下的实际状态：

1. **规范版本已换代**：现行规范为 **MCP 2026-07-28**（第 5 个正式版本），核心变化是从有状态双向协议改为 **request/response 无状态核心**：取消 `initialize`/`initialized` 与 `Mcp-Session-Id`；用 Multi Round-Trip Requests 取代 server 发起的 sampling/elicitation；`Mcp-Method`/`Mcp-Name` 头路由；list 结果带 TTL/缓存提示；授权硬化（RFC 9207 issuer 校验、CIMD 取代 DCR）；Tasks 移入扩展；Roots/Sampling/Logging 与旧 HTTP+SSE 进入 12 个月弃用期。见 [MCP 官方博客：The 2026-07-28 Specification](https://blog.modelcontextprotocol.io/posts/2026-07-28/) 与 [Anthropic：Bringing MCP 2026-07-28 to Claude](https://claude.com/resources/articles/bringing-mcp-2026-07-28-to-claude)。报告仍停在 2025-11-25，且把 IETF 名称注册表草案当作最新进展——**协议层已过时一个完整大版本**。
2. **治理已落地**：AAIF（Agentic AI Foundation）2025-12-09 在 Linux Foundation 下成立，创始项目包括 **MCP、goose、AGENTS.md**；技术委员会章程 2026-03-03 通过。见 [AAIF 治理说明](https://safeguard.sh/resources/blog/agentic-ai-foundation-explained-linux-foundation-governance-for-mcp-and-agent-standards) 与 [LF《Open Source and the Future of AI》2026 报告](https://www.linuxfoundation.org/hubfs/Research%20Reports/Open%20Source%20and%20the%20Future%20of%20AI_Report_2026.pdf)。报告只写「2025.12 捐献」，未写治理架构与 AGENTS.md 同属 AAIF 的事实。
3. **规模口径已换代**：官方 MCP Registry 在 **2026-12-01** 快照有 **79,330** 条 latest server 条目、48,221 个命名空间（其中 1,189 条标记 deprecated；90.7% 命名空间只有 1 个 server），见 [官方 Registry 数据统计](https://dev.to/fast_data_asap/who-actually-publishes-the-official-mcp-registry-79330-servers-and-one-namespace-accounts-for-19356)（2026-12 复核：链接已失效）；Tier-1 SDK 月下载在 2026-07 已「接近 5 亿/月」（TS/Python 累计破 10 亿），见 [MCP 2026-07-28 博客](https://blog.modelcontextprotocol.io/posts/2026-07-28/)。「21,000+ 服务器 + 33+ 注册表」的碎片化叙事需改为「官方 Registry 主导 + 长尾 namespace」。
4. **互操作协议层已收敛为三层**：MCP（Agent-Tool，AAIF）+ A2A（Agent-Agent，Linux Foundation；2026-04 支持组织 **150+**、GitHub **22,000+** stars、进入 Microsoft/AWS 平台与生产），见 [LF A2A 新闻稿](https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year)；AGENTS.md（指令层，AAIF，**60,000+** 项目采用，Amp/Cursor/Devin/Gemini CLI/Copilot/VS Code 原生读取），见 [LF Agentic AI 标准中心报道](https://itbrief.co.uk/story/linux-foundation-launches-agentic-ai-open-standards-hub)。`16-…:302-333` 的「A2A/ACP/ANP 三足鼎立（2025 数据）」与 ProtocolBench 具体数字应降级为历史对照；ACP/ANP 在 2026 的现状本报告未核到一手源，建议标注「待核」。
5. **仍成立的部分**：MCP 作为「工具注册/发现层」的定位（`:277` 起）、`:298-306` 的工具定义规范建议（JSON Schema、Tool annotations、错误码）、生态安全风险的方向性判断。但 `:285` 的「38.7% 无认证、43% 命令注入、8.5% OAuth」需重测——2026-07-28 规范已强制授权硬化，存量服务器比例与统计口径都会变。

**判定：已过时（规范版本、治理、规模、协议格局）；安全统计与生态细节属需更新。**

### 1.4 IDE/CLI/无头 Agent 形态演进 —— 判定：**需更新（分类仍成立，事实全换）**

报告位置与原文要点：

- `14-…:89-158`（14.1.1）：三路径模型——CLI 原生型（Claude Code、Codex CLI）、IDE 嵌入型（Cursor Agent、Windsurf Cascade）、云端自治型（Devin、Cursor Cloud Agents），并给出对照表（沙盒/并行度/交互模式）。
- `:138`：Cursor 2.0 的 Shadow Workspace + FUSE + Git Worktree，**最多 8 个 Agent 并行**。
- `:140`：Windsurf Wave 13（2026-02）5 路并行 Cascade。
- `:146`：Devin 配 **SWE-1.6** 执行模型（约 950 tok/s）。
- `:148`：Cursor Cloud Agents 每日 5000 万+ Actions，**35% 的合并 PR 由 Cloud Agents 生成**。

2026-12 基准下的实际状态：

1. **形态在收敛，不再严格三分**。Cursor 3（[2026-04-02 发布](https://cursor.com/blog/cursor-3)）已把本地 Agent 与 Cloud Agent 收进同一侧栏、支持多仓、local↔cloud 双向 handoff，并引入插件市场（MCPs/skills/subagents）；定位从「IDE 内嵌 Agent」转向「统一 Agent 工作台」。
2. **主体易主并更名**：SpaceX 于 2026-06-16 签约、**2026-08-14 完成对 Anysphere（Cursor）的收购**（全股票，估值约 $600 亿，见 [Gigazine 报道](https://gigazine.net/gsc_news/en/20260816-spacex-officially-closes-cursor-acquisition)、[36Kr 报道](https://eu.36kr.com/en/p/3855869611856899)）；**2026-11-30 Cursor 更名为 Grok Build**：桌面端即原 Cursor，TUI 为原 Grok Build TUI 叠加 Cursor agent harness，明确「为管理数十至数百个并行 Agent 而设计」，并提供 Agents SDK、Projects（多人共享上下文）、computer use、SSH 长时运行，见 [官方公告：Cursor is now Grok Build](https://grok.com/news/cursor-is-now-grok-build)。报告仍以 Cursor 2.0/8 并行与 Windsurf Wave 13 为最新形态，已落后一个产品代际。
3. **无头/后台 Agent 成为标配**：Claude Code 在 2026-05 起提供 `claude agents`、`claude --bg`、`/workflows`（后台会话无需挂终端，可 attach/detach），见 [Claude Code changelog](https://code.claude.com/docs/en/changelog)；Codex CLI 的 `codex exec`（2026-11 验证版本 codex-cli 0.171.0）是标准 headless 入口，见 [Codex headless 指南](https://devhints.io/codex-headless-tasks)。报告把「CI/CD 无头执行」当作 CLI 型的一个用途，2026 的事实是「后台/多会话/远程接管」已成为独立形态特征。
4. **云侧模型与数据换血**：Cognition 2026-09-10 发布 **SWE-2**（Devin Desktop/CLI 首发，50.0% FrontierCode 1.1、92.8% Terminal-Bench 2.1、较 Fable 5.1 便宜 64%），取代报告中的 SWE-1.6，见 [Cognition SWE-2 报道](https://explainx.ai/blog/cognition-swe-2-devin-frontier-coding-september-2026)。`35% 的合并 PR` 属旧版对外数字（审计基线已列为待核/隔离类残留），2026 的公开叙事已改为「数百个并行 Agent + 多人共享项目」。
5. **仍成立的部分**：三路径的核心变量（沙盒隔离强度、并行度、交互模式）与 `:150-158` 对照表的分析维度；7 级权限谱系与「确定性基础设施占比高」的判断；「headless 是 CI 场景主流」的判断今天更强。

**判定：需更新（三路径分类可保留，全部产品事实/版本/数字要换）。**

### 1.5 主流框架格局 —— 判定：**需更新（且报告缺一个 2026 框架全景小节）**

报告位置与原文要点：

- `16-16-多Agent系统与协作.md:230`：引 Devin 联创 Walden Yan 2025-06 的批评——「多 Agent 框架（OpenAI Swarm、Microsoft AutoGen）推广了错误的 Agent 构建理念，实际上非常脆弱」。
- `:256-262`：拓扑选择表（Claude Code Workflow、GitLab Duo、Devin、MetaGPT、LangGraph）。
- `:95`、`:111`：拓扑图里以 LangGraph Swarm（`create_swarm()`）与 AutoGen 为代表。
- `17-…:117, 127, 920`：可观测性平台的「框架自动插桩」清单仍以 OpenAI Agents SDK、LangChain、LangGraph、CrewAI、AutoGen、Mastra 等混列。
- 全文没有一节系统比较 2026 年主流 Agent 框架的版本、生态位与生产成熟度（这也是 `06-gaps.md` 未列的隐性缺口）。

2026-12 基准下的实际状态：

1. **AutoGen 已不再作为独立框架演进**：它并入 **Microsoft Agent Framework 1.0**（2026-04-03 GA，.NET + Python，Semantic Kernel + AutoGen 合流，稳定 API + 长期支持承诺），见 [Microsoft 官方博客](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/)。报告中「AutoGen」作为活跃框架的表述需替换；Devin 联创 2025 的批评对「新合并的生产框架」不能直接套用。
2. **LangChain/LangGraph 进入 1.0**（2025-10-22，LangGraph 为官方编排运行时），见 [LangChain 官方博客](https://www.langchain.com/blog/langchain-langgraph-1dot0)；报告 `:95` 的 `create_swarm()` 等用法需按 1.0 API 与「LangChain 1.0 核心 + LangGraph 1.0 编排」的新分层重写。
3. **Anthropic/OpenAI/Google 的官方 Agent SDK 成为主线**：Claude Agent SDK 2025 发布、2026 成熟（`claude -p`、Managed Agents；2026-10-07 起 Max/Ultra/Team 计划含月额度，见 [Anthropic 帮助中心](https://support.claude.com/zh-CN/articles/15036540-在您的-claude-计划中使用-claude-agent-sdk)）；OpenAI Agents SDK（Handoffs，已接入 MCP）；Google ADK；Grok Build 亦在 2026-11-30 推出自家 Agents SDK。框架选择已从「社区多 Agent 框架」转向「厂商 Agent SDK + 编排层」。
4. **2026 框架盘点数据可用于替换旧清单**：2026-03 的九框架横评（GitHub stars：AutoGen 55.4K、CrewAI 45.7K、LlamaIndex 47.6K、LangGraph 26.1K、OpenAI Agents SDK 19.7K、Google ADK 18.3K、Pydantic AI 15.4K），并指出「多个团队在 6–12 个月后触顶、迁回 LangGraph 或自研」，见 [AWS Builder Center: Picking an AI Agent Framework in 2026](https://builder.aws.com/content/3AzsgG6TreTO3uLRqpWNxfEyUhe)。
5. **仍成立的部分**：报告的核心判断——「协调拓扑而非框架决定成败」（`:278`）、「多 Agent 框架普遍脆弱，优先单线程主线 + 有界并行」（`:230` 的论点）——在 2026 仍被 Cognition/Grok Build 的产品选择（单 Agent + 多实例 + 显式 handoff）反向印证。需要改的是「格局清单与版本」，不是「框架=脆弱」这个洞察。

**判定：需更新（并建议在 Ch16 增加「2026 Agent 框架全景」小节）。**

---

## 2. 4b：Ch11 法律与合规 —— 判定：**实质性落后**

> 这一章的问题不是「数字旧了」，而是 **3 处会改变工程/法务决策的结论性错误/缺失**：Copilot 案判决状态与法律结论、EU AI Act 高风险时间表、开源许可与 AI 版权司法规则。逐项如下。

### 2.1 EU AI Act 2026-08 阶段性生效进展 —— **需更新（正文与自身甘特图互相矛盾）**

报告位置：`11-11-法律合规与知识产权.md:89`（关键时间节点：2026-08-02 高风险全面适用）、`:91-111`（甘特图，已画 2027-12-02 / 2026-12-02）、`:113-135`（GPAI 义务、Art.9-15、Art.50、罚则）、`:127`（Art.50 透明度）、`:129`（罚则）。

2026-12 基准下的实际状态：

1. **2026-08-02 生效的不是高风险义务，而是第三波（透明度 + 执法）**：Art.50 透明度义务与市场监管/执法机制于 2026-08-02 生效；高风险义务被 **Regulation (EU) 2026/1744**（Digital Omnibus on AI，2026-05-07 达成临时协议、2026-06-16 议会通过、2026-06-29 理事会通过、2026-07 生效）推迟——附件 III 独立高风险系统 **2027-12-02**、附件 I 嵌入式 **2028-08-02**。见 [Debevoise：第三波要求生效](https://www.debevoisedatablog.com/2026/08/03/the-third-wave-of-eu-ai-act-requirements-are-in-force-transparency-requirements-supervisory-powers/)、[EUR-Lex: Regulation (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng)、[Timelex：Omnibus 最终内容](https://www.timelex.eu/en/blog/ai-omnibus-deal-what-survived-trilogue)。
2. **Art.50(2) 机器可读标记有过渡期**：2026-08-02 前已上市的生成式 AI 系统须在 **2026-12-02** 前满足机器可读标记；同日（2026-12-02）新的禁止性实践生效（生成非自愿私密影像/CSAM 的系统）。委员会已发布 Art.50 指引与自愿性《AI 生成内容透明度行为准则》——报告 `:127` 只写「C2PA 标准正被主要提供商采用」，未写过渡期、行为准则与新禁止性实践。
3. **报告内部矛盾**：`:89` 正文仍写「2026-08-02 高风险义务全面适用」，而 `:103-108` 甘特图已画出「Digital Omnibus 延期后 2027.12.2」与「2026.12.2 透明度」——同一章正文与图不一致，读者无法判断哪个是现行法。
4. **仍成立的部分**：`:121-129` 的 Art.9/10/11/12/14/15/50 条款解读、`:129` 罚则（€35M/7%、€15M/3%、€7.5M/1.5%）、域外效力、`:135` 微调后成为下游提供者的判断——这些无需改。
5. **需补**：Digital Omnibus 的其他改动（机械产品不再双重合规、safety component 定义收窄、SME/SMC 比例措施、AI Office 执法集中）对软件工程团队的实际影响。

**判定：需更新（时间表主体改判；条款与罚则仍成立）。**

### 2.2 AI 代码版权司法判例 —— **已过时（核心结论被上诉法院改写）＋缺失新判例**

报告位置：`11-…:11`（TL;DR：DMCA 索赔被驳回但违约/许可索赔仍在审理）、`:26`（Copilot 案，截至 2026-02 第九巡回已口头辩论、判决待出）、`:30`（工程启示：逐字相同是硬门槛）、`:188`（Thomson Reuters v. Ross）、`:317-329`（时间线 + 关键启示「DMCA 索赔需逐字相同代码」）。

2026-12 基准下的实际状态：

1. **Doe v. GitHub 第九巡回已判决（2026-09-16，No. 24-7700）**：维持驳回 DMCA §1202(b) 的输出理论，但理由 **不是**「必须逐字相同」——法院明确 **拒绝把 identicality 当作独立要件**，认为它只是 remove/alter/copies 的解释性 gloss；核心论证是「生成式 AI 输出是**新作品**，不是既有作品的复制/剥离副本」，并以「生成 vs 检索」的架构区分（RAG/检索型系统可能面临不同分析）。输入理论因未在地区法院保留而被认定 forfeited，未触及实体；传统版权侵权与违约/开源许可索赔仍未决。见 [Ropes & Gray 判决解读](https://www.ropesgray.com/en/insights/alerts/2026/09/ninth-circuit-rules-generative-ai-outputs-are-not-stripped-copies-under-the-dmca)、[Legal500/Mondaq 解读](https://www.legal500.com/intelligence/united-kingdom/intellectual-property/ninth-circuit-finds-llm-coding-agent-outputs-did-not-violate-digital-millenium-copyright-act-by-not-including-attribution)、[Haynes Boone 速报](https://www.haynesboone.com/news/alerts/ai-legal-news-ninth-circuit-rejects-dmca-section-1202%28b%29-theory.pdf)。
   - 需要改写的三处：`:26`「判决待出」→ 已判；`:30`「逐字相同（verbatim copying）是诉讼硬门槛」→ 错，identicality 不是独立要件；`:329`「DMCA 索赔需逐字相同代码（实质性相似不够）」→ 需改为「实质性相似+CMI 缺失可作移除推断，但生成架构下 DMCA 输出理论难以成立；检索/RAG 架构风险更高」。
2. **Thomson Reuters v. Ross Intelligence 上诉结果已出**：第三巡回 2026-09 维持地区法院（对 headnotes 的使用不构成 fair use），2026-12-02 驳回 panel/en banc 重审申请；Ross 表示将申请最高法院复审。见 [Courthouse News：第三巡回拒绝重审](https://www.courthousenews.com/third-circuit-skips-redo-of-landmark-ai-copyright-case/)。报告 `:188` 只写到 2025-02 地区法院「美国首例 AI 版权训练实质胜诉」，缺上诉结论与「该案针对非生成式 AI」的边界提示。
3. **Bartz v. Anthropic（$15 亿集体诉讼和解）报告完全未提**：法院 **2026-07-20 终审批准**和解（美国史上最大版权集体诉讼和解）；2026-08-18/24 异议方上诉至第九巡回（USCA No. **26-5455**），赔付与生效取决于上诉。见 [和解官网](https://www.anthropiccopyrightsettlement.com/)、[CourtListener 案卷](https://www.courtlistener.com/docket/69058235/bartz-v-anthropic-pbc/)。这是 2026 年 AI 版权最大的司法事件之一，Ch11 缺失即构成实质落后。
4. **仍成立的部分**：`:31`「许可证合规风险并未消除」——Doe 案中违约/开源许可索赔仍待审理，这个结论在 2026-12 依然成立；`:34` Copilot 1% 逐字匹配的数据点仍可引用（但需标注来源年代）。

**判定：已过时（判决状态与法律结论）＋需新增（Bartz、Ross 上诉）。**

### 2.3 开源许可司法规则 —— **需更新**

报告位置：`:38-58`（GPL/AGPL 污染、SFC 意见、检测工具）、`:42`（SFC v. Vizio「2021 年立案，持续审理中」）、`:74-81`（开源社区 AI 贡献政策）。

2026-12 基准下的实际状态：

1. **中国最高法首次系统确立涉 AI 开源软件规则**：2026-09-07 发布《关于依法审理涉人工智能纠纷案件的意见》（法发〔2026〕10 号），共 20 条（首部由最高审判机构发布的涉 AI 司法裁判规则文件）；其中 **第 13 条**专门规定涉 AI 开源软件责任——综合考量开源许可类型、权利限制、安全合规举措与信息披露，**可给予上游开发者/提供者适当责任豁免**（免费开源提供、公开说明功能与安全风险、他人使用导致侵权等条件）；配套案例包括 Virtual App 案（违反 GPLv3 许可条件构成侵权）与 OfficeTen 案（违反开源协议与著作权归属是相对独立问题）。见 [金杜律所逐条评述](https://www.kingandwood.com/cn/zh/insights/latest-thinking/commentary-on-the-supreme-people-s-court-s-opinions-on-the-trial-of-disputes-involving-artificial-intelligence-in-accordance-with-the-law-iii.html)。报告 `:40-58` 只有 SFC/GPL 一般论述，无 2026 年中国司法规则——这是「AI 代码 + 开源许可」最新且最直接可用的司法规则文件。
2. **美国 GPL 执行有阶段性进展**：SFC v. Vizio 在 2026 已有中间裁决（Vizio 须向 SFC 提供「一台 TV 份量」的源代码；是否覆盖全部 TV 未定；审判继续），见 [LWN 讨论](https://lwn.net/Articles/1052734/) 与 [OpenChain 2026 会议材料](https://github.com/OpenChain-Project/OpenChain-KWG/releases/download/meeting-slides-2026/0_CommunityUpdates_NewIssues_LGE.pdf)。报告 `:42` 的「持续审理中」可更新为「2026 年部分裁决 + 范围待定」。
3. **仍成立的部分**：`:44-58` 的检测工具矩阵（Black Duck/SCANOSS/Codacy/CodeGenLink）、`:51` 传统 SCA 的片段级盲区、`:53-58` 的工程最佳实践、`:64-81` 的内核/Apache/CNCF AI 贡献政策——这些在 2026 仍可引用（AI 贡献政策部分可补 2026 年新项目案例）。

**判定：需更新（新增中国最高法规则与 Vizio 进展；保留工具与实践部分）。**

### 2.4 美国州法/联邦优先与中国立法 —— **需更新（其中 1 条已失效）**

报告位置：`:166-190`（美国框架）、`:139-162`（中国框架）、`:179-182`（州法清单）。

1. **科罗拉多 AI Act（报告 `:179`：2026-02-01 生效）已失效**：2024 年 SB24-205 被 **2026-05-14 签署的 S.B. 26-189** 取代并 repeal，2024 法不再生效，新法 **2027-01-01** 生效；xAI 于 2026-04-09 起诉科州总检察长要求阻止执行，法院已 stay，新法要求 AG 在 2027-01-01 前完成 rulemaking。见 [Ropes & Gray：科罗拉多缩减 AI 法](https://www.ropesgray.com/en/insights/alerts/2026/05/colorado-scales-back-ai-law-with-targeted-implications-for-health-care)、[Chambers 科罗拉多 2026](https://chambers.com/practice-guides/guides/artificial-intelligence-2026/usa-colorado/trends-and-developments)。
2. **联邦优先推进**：报告 `:173` 已写 2025-12-11 EO（Eliminating State-Law Obstruction of National AI Policy），但缺 2026-03 白宫《National Policy Framework for AI》与 DOJ AI Litigation Task Force 的后续（州法诉讼、preemption 主张、Dormant Commerce Clause 等）。见 [Ropes & Gray：联邦优先的边界](https://www.ropesgray.com/en/insights/alerts/2026/03/examining-the-landscape-and-limitations-of-the-federal-push-to-override-state-ai-regulation)、[白宫 EO 原文](https://www.whitehouse.gov/presidential-actions/2025/12/eliminating-state-law-obstruction-of-national-artificial-intelligence-policy/)。→ 需更新。
3. **中国：综合性 AI 立法进入实质推进**：2026-05-11《国务院2026年度立法工作计划》首次写入「加快推进人工智能健康发展综合性立法」；全国人大常委会 2026 年度立法工作计划将其列为预备审议项目（见 [正义网报道](https://www.jcrb.com/livenews/2026/202612/t20261201_1065124.html)）。报告 `:162`「统一《人工智能法》仍处于国务院立法计划中」方向正确，但已落后一个政策节点；另需补 2026-09-07 最高法 20 条意见（第 12 条生成内容侵权、第 13 条开源、第 14 条 AI 发明、第 18 条 AIGC 证据规则），见 [金杜评述](https://www.kingandwood.com/cn/zh/insights/latest-thinking/commentary-on-the-supreme-people-s-court-s-opinions-on-the-trial-of-disputes-involving-artificial-intelligence-in-accordance-with-the-law-iii.html)。
4. **仍成立的部分**：`:180-181` 加州 AB 2013（2026-01-01 生效）、SB 942；`:184-189` 的 NIST AI RMF 实际标准地位、加州效应、联邦优先两种结局的分析框架。

**判定：需更新，其中科罗拉多条目属已过时（法已被替换）。**

---

## 3. 4c：实证基线

### 3.1 SWE-bench 饱和与数据污染争议 —— 判定：**已过时**

报告位置：`15-…:11, 28, 79`（仍把 SWE-bench Verified/Pro 当作主榜与「动态战场」）；`18-…:692`（40-71% 区间）、`:699-712`（2024-2025 榜单：Trae 71%、Warp 71%、人类 67-73%，结论「已接近人类基线」）。

2026-12 基准下的实际状态：

1. **官方弃用**：2026-02-23 OpenAI 发文停止上报 SWE-bench Verified——审计发现至少 **59.4%** 题目有测试设计缺陷（正确提交被判错），且榜单「increasingly contaminated」，建议改用 SWE-bench Pro。见 [OpenAI 官方说明](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)。
2. **独立榜单归档**：2026-09-01 Vals AI 把 SWE-bench Verified 标记为 saturated 并停止跑新模型（500 题，最高 97.00%、第三名 96.20%），见 [Vals AI 归档页](https://www.vals.ai/benchmarks/swebench)。
3. **报告里「71% 已接近人类基线」的结论已无意义**：2026-11 的 SWE-bench Pro V2（Scale AI，642 题/11 仓库，Claude Code/Codex/mini-swe-agent，250 turns）前三为 Claude Opus 5 **99.4%**、Gemini 4 Argon 99.2%、Claude Fable 5.1 99.1%，GPT-6 Astra 96.9%——连「抗污染继任榜」都已接近饱和，见 [Fireworks 汇总榜（2026-11-13）](https://fireworks.ai/specialized-intelligence-index/benchmarks/code-generation/swe-bench-pro-v2) 与 [Scale 官方榜](https://labs.scale.com/leaderboard/swe_bench_pro_public_v2?tab=full)。
4. **仍成立的部分**：「SWE-bench 类任务在 2026 已饱和」这个总判断（报告 `:79` 的预警方向正确），以及「Agent Scaffold 可将通过率提升 2-3 倍」的机制判断——但必须换成当前基准与当前数字。

**判定：已过时（基准已弃用/归档，报告中的榜单与结论全部失效）。**

### 3.2 新一代基准 —— 判定：**需更新（点名的清单不完整，且已再次饱和）**

报告位置：`15-…:79`（点名 LiveCodeBench、SWE-bench Pro、APEX-SWE 为「更受关注」）；`:28`（来源标注「SWE-bench Verified/Pro Leaderboards (2026)」）。

2026-12 基准下的实际状态：

1. **Coding Agent 主榜已换代为三类**：
   - **SWE-bench Pro / Pro V2**（Scale AI，污染抗性设计；V2 为 642 题、11 个专业仓库，2026-11-13 已见 99.4% 顶部，见上）；
   - **Terminal-Bench 2.x / 4.x**（端到端终端任务；Cognition SWE-2 报 92.8% on Terminal-Bench 2.1，见 [SWE-2 报道](https://explainx.ai/blog/cognition-swe-2-devin-frontier-coding-september-2026)；社区榜单已推进到 4.x，见 [Terminal-Bench 4.1 榜单（2026-11）](https://www.morphllm.com/best-ai-coding-agents-2026)）；
   - **DeepSWE**（Datacurve，2026-05-26 发布、2026-07-08 arXiv；用人工撰写的行为验证器替代「原修复携带测试」，针对长时程原创任务），见 [DeepSWE 词条](https://zh.wikipedia.org/wiki/DeepSWE)。
2. **「原修复测试」污染被系统性解决**：ExpertCrowd-SWE（EC-SWE）以 100 个专家撰写、多文件、陌生大仓库任务评估 Agent（[arXiv:2611.13246](https://arxiv.org/html/2611.13246v1)，2026-11）；AgentBeats 进一步指出「同一模型在不同专有 harness 下排名不可复现」，把评估本身 Agent 化（[arXiv:2606.13608](https://ar5iv.labs.arxiv.org/html/2606.13608)）。
3. **2026 新榜矩阵（可选纳入）**：FrontierSWE V2（Proximal）、Senior SWE-Bench（Snorkel）、APEX-SWE（Mercor）、sudo L7（Surge）、Legacy-Bench（Factory）、SWE-Clar（Upwork）、FrontierCode 1.1（Cognition 引用）等，均可在 [Fireworks Specialized Intelligence Index](https://fireworks.ai/specialized-intelligence-index/) 查到当期分数与口径。
4. **报告缺的东西**：①基准的「测什么」对照（修 bug vs 端到端终端任务 vs 长时程原创任务 vs 代码审查/安全）；②harness 依赖性（同一模型换 harness 分数变化）；③饱和状态标注（哪些榜已不能区分前沿）。只列基准名不足以支撑「评估基础设施」章节。
5. **仍成立的部分**：`15-…:79` 关于「HumanEval 饱和、SWE-bench Verified 有污染争议」的早期预警；`18-…:692` 的「Agent scaffold 相比 base model 提升显著」机制结论。

**判定：需更新（清单、分数、口径全部要换；方法论保留）。**

### 3.3 2026 中后期 AI 编程生产率/质量 RCT —— 判定：**已过时**

报告位置：`15-…:117-128`（Adevinta 77 人企业试点：Claude Code ~43%、Cursor ~24%、Copilot ~1%；「工具选择比模型选择更重要」）、`:130-140`（Token 效率对比，非 RCT）；`11-…:333-343`（企业组织转型案例表，非实验证据）。报告没有引用任何 2026 年的 RCT。

2026-12 基准下的实际状态：

1. **企业级三场 RCT（目前最强证据）**：Cui、Demirer、Jaffe、Musolff、Peng、Salz 在 **Microsoft、Accenture、匿名 Fortune 100** 做的三场随机对照试验，合计 **4,867 名开发者**：AI 组完成任务数 **+26.08%**（标准误 10.3%）；经验较少者采纳率与增益更高；单场试验噪声大、跨场合并不完全一致。2026-02-27 在线发表于 *Management Science*，见 [论文页面](https://pubsonline.informs.org/doi/abs/10.1287/mnsc.2025.00535) 与 [SSRC 摘要](https://just-tech.ssrc.org/citation/the-effects-of-generative-ai-on-high-skilled-work-evidence-from-three-field-experiments-with-software-developers/)。→ 报告应以此替换 Adevinta 作为 2026 基线；Adevinta（2025）降级为「早期单厂商案例」。
2. **METR 的 RCT 结论分化**：2025 年原始实验（16 名资深开发者、246 个真实任务）显示允许用 AI 的组 **慢 19%**（CI 2%–39%）；2026-02 公布的后续实验（2025-08 设计，10 名原班 + 47 名新招募）显示原班开发者 **用时 -18%**（CI 38% 改善–9% 变差）、新招募 **-4%**，但 METR 自评因「不愿无 AI 工作的开发者拒入组」的选择效应，数据「只构成很弱的证据」。见 [Safeguard 对 2023–2026 受控研究的汇总](https://safeguard.sh/resources/blog/ai-coding-tools-developer-productivity-studies-2023-2026) 与 [METR 实验设计变更说明（译文）](https://raw.githubusercontent.com/oneRede/harness-engineering/refs/heads/main/works/metr-uplift-update-translation.md)。→ 报告不能再用「~43% 提效」单点叙事，应写「+26% 中位、区间分化、速度与质量/学习效应不同步」。
3. **质量与学习侧的新证据**：DORA《The ROI of AI-Assisted Software Development》（2026-01）提出 **J 曲线**与 **「验证税」**（写代码省下的时间在验证环节重新花掉），并把技能退化、集成困难列为隐性成本，见 [InfoQ 报道](https://www.infoq.com/news/2026/05/dora-roi-ai-assisted-dev-report/)；《Fast and Forgettable》（[arXiv:2604.18538](https://arxiv.org/abs/2604.18538v1)，2026-04）对 22 名新手做受控对照（标题即「快而健忘」），提示即时速度与一周后保持/理解之间存在权衡，需按全文核对效应方向。多语言多模型安全/质量测量（[IEEE 11429547](https://ieeexplore.ieee.org/document/11429547)）与 AI vs 人类 Python 代码静态分析对比（[IEEE 11596372](https://ieeexplore.ieee.org/document/11596372)）继续显示 LLM 代码的缺陷模式。
4. **仍成立的部分**：报告 `:128`「工具选择比模型选择影响更大」的判断与 2026 证据并不冲突（三场 RCT 的效应量级大于多数模型差异）；`:117-128` 的 Adevinta 数据本身可保留为历史案例，但不能再作为 2026-12 的实证基线。

**判定：已过时（基线证据源与结论形态均需替换；Adevinta 降级为案例）。**

---

## 4. 更新优先级（按发布风险）

| 优先级 | 位置 | 动作 |
|:---:|---|---|
| **P0** | `11-…:11, 26, 30, 329` | 改写 Copilot 案判决状态与「逐字相同」结论（Doe v. GitHub，第九巡回 2026-09-16） |
| **P0** | `11-…:89-111` | 统一 EU AI Act 时间表：高风险转 2027-12-02 / 2028-08-02；2026-08-02 第三波 + Art.50(2) 2026-12-02 过渡 + 新禁止性实践 |
| **P0** | `11-…:179` | 科罗拉多 AI Act 已被 S.B. 26-189 取代（2027-01-01 生效，xAI 诉讼 stay） |
| **P0** | `15-…:168-178, 191-200, 450-479, 578-591` | 重建模型矩阵与价目（Opus 5.5 / GPT-6 Astra / Gemini 4 Argon / DeepSeek V4；1M 上下文） |
| **P0** | `15-…:79`；`18-…:699-712` | 弃用 SWE-bench Verified 作为主榜，改 SWE-bench Pro V2 / Terminal-Bench 2.x / DeepSWE |
| **P1** | `14-…:283-294, 312` | MCP 2026-07-28 无状态规范、AAIF 治理、官方 Registry 79,330 条口径 |
| **P1** | `14-…:89-158` | Cursor 3 → SpaceX 收购 → Grok Build；`claude agents`/`codex exec` 无头形态；SWE-2 取代 SWE-1.6 |
| **P1** | `18-…:208-244, 297-362` | 1M 窗口 + compaction/memory/tool clearing 三段式；替换 2024 模型排名 |
| **P1** | `16-…:230, 256-262`；`17-…:920` | 框架格局重写（Microsoft Agent Framework 1.0、LangChain/LangGraph 1.0、厂商 Agent SDK） |
| **P1** | `15-…:117-128` | 2026 RCT 替换 Adevinta 基线（Management Science 4,867 人 + METR 后续 + DORA J 曲线） |
| **P2** | `11-…:188, 317-329` | 补 Ross 第三巡回维持 + 2026-12-02 驳回重审；补 Bartz 和解终审与上诉 |
| **P2** | `11-…:40-58, 42` | 补中国最高法 2026-09-07 意见第 13 条；Vizio 2026 部分裁决 |
| **P2** | `11-…:162, 173` | 中国综合性 AI 立法节点（2026-05-11 立法计划）；联邦优先 2026-03 框架 |
| **P2** | `15-…:204-248` | 80/15/5 路由模板按新价目重算 |

---

## 5. 方法学与未决项（供复核）

1. **判定边界**：本表只做「时效」判定。报告中被 2026 证据推翻的**事实性错误**（虚构 arXiv、模型名幻觉等）不在本文范围，见 task-2/3/4 的断言核查与附录 C 复核。
2. **来源等级**：P0/P1 条目均以官方文档、EUR-Lex、法院文书解读或一手榜单为准；少数 2026 行业数据（如 Terminal-Bench 4.x、Gemini 3.5 Pro 取消）来自厂商/媒体二次转述，已在行内注明，发布前建议再核一次一手公告。
3. **未核到一手源、仅作「待核」处理**：ACP/ANP 在 2026 的实际状态；`16-…:324-333` ProtocolBench 的具体数字（可能为 2025 研究口径）；`15-…:28` 的 LiveCodeBench 2026.4 来源；`15-…:317, 340` Promptfoo 被 OpenAI 收购（报告自标内容警告，仍未独立核实）。
4. **日期口径**：本文所有「2026-12」均指 2026-12-03 检索时点；判决/监管文本以官方发布日为准，API 价格以各厂商官方定价页 2026-12 抓取为准。
5. **与站点/旧版的关系**：线上站点仍是 2026-06-18 旧版（`01-baseline.md` 已判 P0），本文的时效结论对站点同样适用；但站点修复不在本任务范围。

---

## 附录：关键来源一览（便于复核）

**模型与价格**

- [Anthropic 定价（Opus 5.5 $4/$20、Sonnet 5.5 $2/$10、Fable 5.2 $8/$40）](https://platform.claude.com/docs/en/about-claude/pricing)
- [Claude Opus 5.5（2026-09-22，1M/128K，$4/$20）](https://platform.claude.com/docs/en/models/opus-5-5/overview)
- [OpenAI GPT-6 Astra（2026-09 上线，1.05M，$10/$50，>272K 加价）](https://developers.openai.com/api/docs/models/gpt-6-astra)；[Bedrock 模型卡](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-openai-gpt-6-astra.html)
- [Gemini 4 Argon（2026-10-14，1M，$2/$10）](https://blog.google/intl/zh-tw/products/explore-get-answers/introducing-gemini-4-argon/)
- [DeepSeek 官方定价（V4-Pro-0813 / V4.1-Flash-1017，峰谷计价）](https://api-docs.deepseek.com/quick_start/pricing)
- [Gemini 3.5 Pro 不再发布](https://ai-revolution.co.jp/media/what-is-gemini-3-5-pro/)

**基准**

- [OpenAI 停止上报 SWE-bench Verified（2026-02-23，59.4% 题目缺陷）](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)
- [Vals AI 归档 SWE-bench Verified（2026-09-01，97.00%）](https://www.vals.ai/benchmarks/swebench)
- [SWE-bench Pro V2 榜单（2026-11-13，642 题，Opus 5 99.4%）](https://fireworks.ai/specialized-intelligence-index/benchmarks/code-generation/swe-bench-pro-v2)
- [Scale 官方 Pro V2 榜](https://labs.scale.com/leaderboard/swe_bench_pro_public_v2?tab=full)
- [Terminal-Bench 4.1 榜单（2026-11）](https://www.morphllm.com/best-ai-coding-agents-2026)
- [DeepSWE（Datacurve，2026-05-26）](https://zh.wikipedia.org/wiki/DeepSWE)
- [EC-SWE（100 专家任务，2026-11）](https://arxiv.org/html/2611.13246v1)
- [AgentBeats（harness 可复现性，2026-06）](https://ar5iv.labs.arxiv.org/html/2606.13608)

**RCT / 实证**

- [Management Science 三场 RCT（4,867 人，+26.08%，2026-02-27 在线）](https://pubsonline.informs.org/doi/abs/10.1287/mnsc.2025.00535)
- [METR 后续实验（2026-02，选择效应使证据弱）](https://safeguard.sh/resources/blog/ai-coding-tools-developer-productivity-studies-2023-2026)；[实验设计说明（译文）](https://raw.githubusercontent.com/oneRede/harness-engineering/refs/heads/main/works/metr-uplift-update-translation.md)
- [DORA《The ROI of AI-Assisted Software Development》（2026-01，J 曲线/验证税）](https://www.infoq.com/news/2026/05/dora-roi-ai-assisted-dev-report/)
- [Fast and Forgettable（新手对照，2026-04）](https://arxiv.org/abs/2604.18538v1)

**MCP / 互操作**

- [MCP 2026-07-28 规范](https://blog.modelcontextprotocol.io/posts/2026-07-28/)
- [MCP 2026-07-28 接入 Claude](https://claude.com/resources/articles/bringing-mcp-2026-07-28-to-claude)
- [官方 MCP Registry 79,330 条（2026-12-01 快照）](https://dev.to/fast_data_asap/who-actually-publishes-the-official-mcp-registry-79330-servers-and-one-namespace-accounts-for-19356)（2026-12 复核：链接已失效）
- [AAIF 治理（2025-12-09 成立，TC 2026-03-03）](https://safeguard.sh/resources/blog/agentic-ai-foundation-explained-linux-foundation-governance-for-mcp-and-agent-standards)
- [LF《Open Source and the Future of AI》2026（AAIF 创始项目 MCP/goose/AGENTS.md）](https://www.linuxfoundation.org/hubfs/Research%20Reports/Open%20Source%20and%20the%20Future%20of%20AI_Report_2026.pdf)
- [A2A 150+ 组织（2026-04）](https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year)
- [AGENTS.md 60,000+ 项目（2026-01）](https://itbrief.co.uk/story/linux-foundation-launches-agentic-ai-open-standards-hub)

**IDE/CLI/框架**

- [Cursor 3（2026-04-02）](https://cursor.com/blog/cursor-3)
- [Grok Build 更名（2026-11-30）](https://grok.com/news/cursor-is-now-grok-build)
- [SpaceX 完成收购 Cursor（2026-08-14）](https://gigazine.net/gsc_news/en/20260816-spacex-officially-closes-cursor-acquisition)
- [Claude Code changelog（`claude agents`/`--bg`，2026-05）](https://code.claude.com/docs/en/changelog)
- [Codex headless（`codex exec`，2026-11）](https://devhints.io/codex-headless-tasks)
- [Cognition SWE-2（2026-09-10）](https://explainx.ai/blog/cognition-swe-2-devin-frontier-coding-september-2026)
- [Microsoft Agent Framework 1.0（2026-04-03）](https://devblogs.microsoft.com/agent-framework/microsoft-agent-framework-version-1-0/)
- [LangChain/LangGraph 1.0（2025-10-22）](https://www.langchain.com/blog/langchain-langgraph-1dot0)
- [九框架横评（2026-03）](https://builder.aws.com/content/3AzsgG6TreTO3uLRqpWNxfEyUhe)
- [Claude Agent SDK 额度（2026-10-07）](https://support.claude.com/zh-CN/articles/15036540-在您的-claude-计划中使用-claude-agent-sdk)

**上下文工程**

- [Claude Cookbook: context engineering（2026-03-20）](https://platform.claude.com/cookbook/tool-use-context-engineering-context-engineering-tools)
- [AutoCompact（2026-10）](https://browse-export.arxiv.org/abs/2610.02163)
- [Chroma context rot（2025）](https://research.trychroma.com/context-rot)

**法律与合规**

- [Doe v. GitHub 第九巡回 2026-09-16（No. 24-7700）](https://www.ropesgray.com/en/insights/alerts/2026/09/ninth-circuit-rules-generative-ai-outputs-are-not-stripped-copies-under-the-dmca)
- [第九巡回判决 Mondaq 解读（2026-10-30）](https://www.legal500.com/intelligence/united-kingdom/intellectual-property/ninth-circuit-finds-llm-coding-agent-outputs-did-not-violate-digital-millenium-copyright-act-by-not-including-attribution)
- [Thomson Reuters v. Ross 重审被拒（2026-12-02）](https://www.courthousenews.com/third-circuit-skips-redo-of-landmark-ai-copyright-case/)
- [Bartz v. Anthropic 和解终审（2026-07-20）与上诉](https://www.anthropiccopyrightsettlement.com/)；[案卷](https://www.courtlistener.com/docket/69058235/bartz-v-anthropic-pbc/)
- [EU AI Act 第三波生效（2026-08-03 解读）](https://www.debevoisedatablog.com/2026/08/03/the-third-wave-of-eu-ai-act-requirements-are-in-force-transparency-requirements-supervisory-powers/)
- [Regulation (EU) 2026/1744](https://eur-lex.europa.eu/eli/reg/2026/1744/oj/eng)
- [Timelex：Omnibus 最终内容（2026-05-07）](https://www.timelex.eu/en/blog/ai-omnibus-deal-what-survived-trilogue)
- [科罗拉多 S.B. 26-189（2026-05-14）](https://www.ropesgray.com/en/insights/alerts/2026/05/colorado-scales-back-ai-law-with-targeted-implications-for-health-care)
- [Chambers 科罗拉多 2026](https://chambers.com/practice-guides/guides/artificial-intelligence-2026/usa-colorado/trends-and-developments)
- [联邦优先 2026-03 框架](https://www.ropesgray.com/en/insights/alerts/2026/03/examining-the-landscape-and-limitations-of-the-federal-push-to-override-state-ai-regulation)
- [白宫 EO（2025-12-11）](https://www.whitehouse.gov/presidential-actions/2025/12/eliminating-state-law-obstruction-of-national-artificial-intelligence-policy/)
- [中国最高法涉 AI 意见（2026-09-07，法发〔2026〕10 号）](https://www.kingandwood.com/cn/zh/insights/latest-thinking/commentary-on-the-supreme-people-s-court-s-opinions-on-the-trial-of-disputes-involving-artificial-intelligence-in-accordance-with-the-law-iii.html)
- [中国 2026 年度立法计划（综合性 AI 立法）](https://www.jcrb.com/livenews/2026/202612/t20261201_1065124.html)
- [SFC v. Vizio（2026 中间裁决讨论）](https://lwn.net/Articles/1052734/)
