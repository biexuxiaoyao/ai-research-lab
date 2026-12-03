---
title: "断言核验 E01–E22（task-8 / 组 E）"
date: "2026-12-03"
lang: zh-CN
owner: "verifier-e"
---

# 组 E 核验：22 条高危断言逐条判定

> **对象**：`ai/ai-research-lab` v2 工作树（报告定稿 2026-07-26）；线上站点为旧版，不作基线。
> **输入**：`audit/2026Q4/02-assertion-pool.md` 表 A（E01–E22）；表 B 的 M01/M02 不在本次范围。
> **方法**：每条 3 个独立核验（A 一手源直查 / B 独立二手交叉 / C 反向与边界检索），三票对抗、2/3 否决即降级；证据冲突以一手材料为准。E20–E22 已先回 Ch07 / Ch05 / Ch10 原文定位出处，再核速览层转述，不把速览当出处。
> **结论**：**成立 4 / 成立但口径需限定 11 / 数字失真 5 / 已过时 2 / 无法溯源 0**（合计 22）。
> **口径混淆专项**（指令 2b）：① 基准/采纳率被当成生产占比 → E04、E05、E21、E16、E01；② 局部试点被外推 → E12、E14、E15、E19。详见文末专节。

## 判定表（22 行）

| ID | 断言（摘） | 判定 | 三票（支持:否决） | 一手证据（可点开） | 关键差异 |
|---|---|---|---|---|---|
| E01 | ISE 2025：AI 用于需求工程 58.2%、正面 69.1%、HAIC 54.4%、全自动 5.4%（n=55） | 成立 | 3:0 | [arXiv:2511.01324](https://arxiv.org/abs/2511.01324) | 四项数字逐字命中；n=55 已在报告披露，未外推 |
| E02 | Bolt.new $40M ARR；2024 年 $0→$20M（4 个月） | 数字失真 | 1:2 | [PostHog](https://posthog.com/newsletter/inside-bolt-dot-new) / [World of DaaS](https://www.worldofdaas.com/newsletter/bolt-new-eric-simons) | $40M 成立；$20M 实际约第 2 个月（CEO 自述），4 个月时已 $30M+；"2024 年"不成立 |
| E03 | Georgia Tech SSLab 累计 74 个 AI 归因 CVE（1 月 6、2 月 15、3 月 35） | 成立 | 3:0 | [InfoSecurity 2026-03-26](https://www.infosecurity-magazine.com/news/ai-generated-code-vulnerabilities/) | 74 与月度分布命中；但 Ch10 分工具 49+15+2×3=70≠74，正文自相矛盾 |
| E04 | Veracode：55% 安全通过、45% 引入缺陷；Java 71.5% | 成立但口径需限定 | 2:1 | [Veracode 报告 PDF](https://www.veracode.com/wp-content/uploads/2025_GenAI_Code_Security_Report_Final.pdf) | 原口径是"45% 的**任务**"（45% of tasks），报告写成"45% 的代码"；Java 71.5%＝100−28.5（Veracode Java 通过率 28.5%）准确 |
| E05 | CodeRabbit：AI 代码问题约 1.7 倍（10.83 vs 6.45），漏洞密度 1.5–2 倍 | 成立但口径需限定 | 2:1 | [CodeRabbit 报告](https://www.coderabbit.ai/blog/state-of-ai-vs-human-code-generation-report) | 1.7 倍命中；但样本为 470 个 OSS PR、AI 作者靠 co-author 标记推断；安全项原文"最高 2.74×"，与"1.5–2×"及自身子项冲突 |
| E06 | SKILLJECT 95.1%；AIShellJack 84% | 已过时 | 1:2 | [arXiv:2602.14211](https://arxiv.org/abs/2602.14211) | 95.1% 是 v1（2026-02）四模型均值；v3（2026-06-16）改为 97.2/94.7/83.8/47.0；84% 为"高达" |
| E07 | Copilot 在 1% 情况可生成 150 字符以上训练数据逐字匹配 | 成立但口径需限定 | 2:1 | [GitHub 官方博客](https://github.blog/news-insights/product-news/introducing-code-referencing-for-github-copilot/) | 原口径：启用过滤器时、约 150 字符上下文的建议中约 1% 命中公开代码；非"全部建议的 1%" |
| E08 | AI Act 罚则：3500 万/7%；1500 万/3%；750 万/**1.5%** | 数字失真 | 1:2 | [Article 99 合并文本](https://paymentslaw.eu/ai-act/art-99/) | 第三档官方为 **1%**（750 万欧），非 1.5%；前两档正确 |
| E09 | 2025-04 清朗：下架 3500 余产品、清理 96 万余条、封禁 3700 余账号 | 成立但口径需限定 | 2:1 | [中国消费者报 2025-06-25](https://zxb.ccn.com.cn/html/zxb/20250625/133056.html) | 原文为"处置…3500 余款""处置账号 3700 余个"；"下架/封禁"是子集；系 4 月启动、6 月公布的首阶段战果 |
| E10 | NBER WP 35275 追踪 10 万+ GitHub 开发者 | 已过时 | 1:2 | [NBER w35275](https://www.nber.org/papers/w35275) | 2026-05 版为 10 万+，2026-09 修订版为 **50 万+**；报告卡在 7-26 定稿，需更新 |
| E11 | AI PR 尺寸 2.5 倍（P75 ~400 vs 157 行），评审者"更快浏览" | 成立但口径需限定 | 2:1 | [LinearB 2026 基准](https://linearb.io/library/engineering-benchmarks-and-research/ai-coding-adoption-statistics) | 2.5×/400 行有据（Faros +154% 互证）；"更快浏览"与 Faros"评审时间 +91%""未审合并 +76.3%"矛盾且无一手 |
| E12 | Meta ACH：10,795 个 Kotlin 类，73% 工程师接受率 | 成立但口径需限定 | 2:1 | [ACM FSE 论文](https://dl.acm.org/doi/10.1145/3696630.3728544) | 10,795 类/7 平台命中；73% 是 Messenger/WhatsApp test-a-thon 的**测试接受率**，非工具采纳率；Meta 内部试点 |
| E13 | CircleCI 主分支成功率 70.8%（基准 >90%，2800 万工作流） | 成立 | 3:0 | [CircleCI 2026 报告解读](https://circleci.com/blog/five-takeaways-2026-software-delivery-report/) | 28,738,317 工作流、70.8%、五年最低、基准 90% 全部命中；"AI 导致"仅为相关性 |
| E14 | VILA-Lab：51.2 万行 TS，仅 1.6% AI 决策逻辑，98.4% 确定性基础设施 | 成立但口径需限定 | 2:1 | [VILA-Lab 仓库](https://github.com/VILA-Lab/Dive-into-Claude-Code) / [arXiv:2604.14228](https://arxiv.org/abs/2604.14228) | 数字命中；但这是 Claude Code 单一代码库的行占比，推不出"所有 Harness 可靠性取决于 98.4%" |
| E15 | Cursor Cloud Agents：每日 5000 万+ Actions，35% 合并 PR 由其生成 | 成立但口径需限定 | 2:1 | [ZenML LLMOps](https://www.zenml.io/llmops-database/building-and-operating-agentic-ai-coding-products-at-scale-with-temporal) | 50M Temporal actions、7M workflows 命中；35% 仅限 **Cursor 自家 monorepo**，正文删掉了限定语；且与附录 C 已隔离主张冲突 |
| E16 | MCP：SDK 月下载 10 万→800 万→9700 万（970×/18 个月）；公共服务器 21,000+ | 成立但口径需限定 | 2:1 | [97M 下载](https://api.news.bitcoin.com/mcp-in-2026-97-million-downloads-and-growing-crypto-infrastructure-from-bitgo-to-coingecko/) / [21K+ 服务器](https://nordicapis.com/10-interesting-mcp-statistics/) | 97M（2026-03，厂商自报、Python+TS 合计）与 21,000+（MCP.so 目录收录）有据；2024.11→2026.3 实为 **16 个月**；"800 万"无一手 |
| E17 | HumanEval 已饱和（前沿 >90%）；SWE-bench Verified 面临污染（任务 ID 可复现补丁） | 成立 | 3:0 | [OpenAI 声明](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/) | OpenAI 2026-02 停止评估并给出"仅凭任务 ID 即可复现补丁"实例；HumanEval 90%+ 饱和有据 |
| E18 | Gemini 3 Flash 76.2%；DeepSeek-V4 76.2%，开源第一（MIT） | 数字失真 | 1:2 | [DeepSeek 官方](https://api-docs.deepseek.com/news/news260424/) / [Gemini 3 Flash 78%](https://zhuanlan.zhihu.com/p/1984822804827378905) | 76.2% 是 **Gemini 3 Pro** 的 SWE-bench Verified；Gemini 3 Flash 实为 78%；DeepSeek-V4-Pro 官方 80.6% |
| E19 | Adevinta：生产力 +43%/+24%/+1%；完成率 74%/59%/44% | 成立但口径需限定 | 2:1 | [Adevinta 官方](https://adevinta.com/techblog/a-pragmatic-evaluation-of-software-engineering-ai-tooling/) / [作者博客](https://manuelsh.github.io/blog/2026/pragmatic-evaluation-ai-tooling/) | 数字逐项命中；但原文非"盲评"，且结论归因是"默认模型选择/60× token"，与报告"计划-执行架构、而非 LLM 差异"不符 |
| E20 | PR 产出 5 倍、审查时间 400%+、28M+、70.8% | 数字失真 | 1:2 | [Faros 2025 报告](https://storage.pardot.com/1045823/1752512825oEfps6iq/AI_Engineering_Impact_Report_July_2025_Faros_AI.pdf) / [Faros 2026](https://www.faros.ai/blog/ai-speed-trap-takeaways) | Faros 2025 实测：PR +98%、评审 +91%、PR 尺寸 +154%；"5 倍""400%+"无一手；28M+/70.8% 成立 |
| E21 | Text-to-SQL 离线 90%+ vs 生产 60–70%，差 20–30pp | 数字失真 | 1:2 | [Dremio（BIRD 60–70%）](https://www.dremio.com/blog/text-to-sql-vs-agentic-analytics-what-the-upgrade-requires/) | 60–70% 是 BIRD 基准成绩，不是生产；Ch05 自述生产 20–40%（:196）；"差 20–30pp"无源 |
| E22 | 提示注入：56 个 CVE、95.1%、5–10 倍漏报 | 成立但口径需限定 | 2:1 | [InfoSecurity](https://www.infosecurity-magazine.com/news/ai-generated-code-vulnerabilities/) / [arXiv v3](https://arxiv.org/abs/2602.14211) | 56=2026 Q1 小计（6+15+35），累计 74 在 E03；5–10× 是研究者估计（400–700）非实测；95.1% 同 E06 已过时 |

## 逐条备注

### E01 · 成立
- **位置**：`topics/01-需求工程/README.md:69-72`（摘要 `:12` 复用）。
- **三票**：A ✅ [arXiv:2511.01324](https://arxiv.org/abs/2511.01324) 摘要逐字给出 58.2%/69.1%/54.4%/5.4%，并注明 ISE 2025（ASE 2025 workshop）、n=55；B ✅ [IEEE 论文页](https://doi.org/10.1109/ASEW67777.2025.00053) 同摘要；C ✅ 反向检索无冲突——限制仅在样本量。
- **口径差**：原口径=55 名从业者**自报**"已在需求工程中使用 AI"；报告口径一致，且表头已写"55 名软件从业者"，未把它当成生产需求文档中 AI 产出占比，也未外推全行业。
- **改法**：数字保留；建议表头"企业实践数据"改为"55 人从业者调查（自选样本，非行业代表）"，避免读者把它当行业基准。

### E02 · 数字失真
- **位置**：`topics/01-需求工程/README.md:82`。原文："2024 年 $0→$20M ARR（4 个月），2025 年达 $40M ARR"。
- **三票**：A ✅ [PostHog 2025-09-16](https://posthog.com/newsletter/inside-bolt-dot-new) 证实 $40M ARR 与"30 天 $0→$4M、其后 10×"；B ❌ [World of DaaS](https://www.worldofdaas.com/newsletter/bolt-new-eric-simons) 与 [CEO 的 AMA](https://www.producthunt.com/p/bolt-new/ama-w-ceo-of-bolt-from-0-to-20m-and-how-we-almost-didn-t-make-it) 均为"第一个月 $4M、第二个月 $20M"；C ❌ 创始人访谈转述：约 4–4.5 个月时已越过 $30M、逼近 $40M（[transcript](https://realalpha.app/v/L22DtAHLmzs/)）。
- **口径差**：报告把"$20M 里程碑"写成 4 个月且落在 2024 年；一手表述是约 2 个月（2024 年末前后，CEO 于 2025-02 自述）。$40M 数字本身成立。
- **改法**：改为"2024-10 上线，约 2 个月 $0→$20M，2025 年达 $40M ARR"；或只保留 $40M 与"数月内"，去掉"4 个月/2024 年"。

### E03 · 成立
- **位置**：`topics/10-安全工程/README.md:24`。
- **三票**：A ✅ [InfoSecurity 2026-03-26](https://www.infosecurity-magazine.com/news/ai-generated-code-vulnerabilities/) 明确"74 confirmed cases"、1 月 6、2 月 15、3 月 35；B ✅ [The Register 2026-03-26](https://www.theregister.com/software/2026/03/26/using-ai-to-code-does-not-mean-your-code-is-more-secure/5219716) 独立报道同一 dashboard；C ✅ 6+15+35=56（Q1），与累计 74 的差额 18 个落在 2025-05 至 2025-12（dashboard 长期追踪，自洽）。
- **口径差**：成立；但同段"按工具分布：49+15+2+2+2=70"与总数 74 差 4，属章内加总不一致（非本断言数字本身）。
- **改法**：保留 74；补"其余 4 个来自其他工具"或列出完整工具分布。

### E04 · 成立但口径需限定
- **位置**：`topics/10-安全工程/README.md:26`。
- **三票**：A ✅ [Veracode 报告 PDF](https://www.veracode.com/wp-content/uploads/2025_GenAI_Code_Security_Report_Final.pdf)："45% of the tasks the model introduces a known security flaw"、平均安全表现约 55%；B ✅ Java 通过率 28.5% → 失败率 71.5%（[Waratek 引 Veracode](https://waratek.com/news/waratek-redefines-secure-development-with-launch-of-waratek-iast-at-javaone-2026/)；新闻稿口径"over 70%"）；C ❌ "45% 的代码"改变了原口径——原文是任务级失败率，且受控任务集≠生产代码。
- **口径差**：45% 是"80 个编码任务 × 100+ 模型的**受控测试失败率**"，不是"45% 的 AI 生成代码（生产口径）"；Java 71.5% 本身准确（28.5% 通过率）。
- **改法**：改为"在 80 个受控任务中 45% 出现已知缺陷（安全通过率 55%）"。

### E05 · 成立但口径需限定
- **位置**：`topics/10-安全工程/README.md:28`。
- **三票**：A ✅ [CodeRabbit 报告](https://www.coderabbit.ai/blog/state-of-ai-vs-human-code-generation-report)：470 PR（320 AI + 150 人类）、10.83 vs 6.45、~1.7×；B ✅ [白皮书页](https://www.coderabbit.ai/whitepapers/state-of-AI-vs-human-code-generation-report)；C ❌ "安全漏洞密度 1.5–2 倍"原文为"security issues were **up to 2.74×**"，且同段自己写 XSS 2.74×——上下限自相矛盾。
- **口径差**：原口径是"每 PR 问题数"（review findings），不是"漏洞密度/生产缺陷率"；AI 作者身份靠 co-author 标记推断，非严格对照实验。
- **改法**：改为"CodeRabbit 对 470 个开源 PR 的审查发现数：AI 协作 PR 约为人类 PR 的 1.7 倍；其中安全类问题最高 2.74 倍"；删除"1.5–2 倍"。

### E06 · 已过时
- **位置**：`topics/10-安全工程/README.md:92-93`（另见 `:12`、`:71`、`:102`）。
- **三票**：A ✅ v1（2026-02-15）口径确为"平均 95.1%"（[arXiv v1](https://arxiv.org/abs/2602.14211v1) 摘要 + [Lacuna 摘要](https://lacuna.tiptreesystems.com/work/skillject-automating-stealthy-skill-based-prompt-injection-for-coding-agents/wrk_efd5ba26b8dd944d051245f11df8f773)）；B ❌ v3（2026-06-16）已改为分模型 ASR：GLM-4.7 97.2%、MiniMax 94.7%、GPT-5-mini 83.8%、Claude-Sonnet-4.6 仅 47.0%（[arXiv v3](https://arxiv.org/abs/2602.14211)）；C ❌ 报告定稿 7-26 晚于 v3，仍用 2 月旧值。
- **口径差**：v1 的"95.1% 平均"建立在早期模型组合上；v3 的均值约 80.7%，且报告引用的 Claude-4.5-Sonnet 已被 v3 换成 Claude-4.6-Sonnet（ASR 47%）。AIShellJack 的 84% 原文为"up to 84%"，属上限值。
- **改法**：删除"95.1%"或改为"分模型 47.0%–97.2%（v3）"；AIShellJack 改为"最高 84%"，并注明为预印本/上限。

### E07 · 成立但口径需限定
- **位置**：`topics/11-法律合规与知识产权/README.md:34`。
- **三票**：A ✅ [GitHub 官方博客](https://github.blog/news-insights/product-news/introducing-code-referencing-for-github-copilot/)：开启过滤器时，将约 150 字符上下文的建议与公开代码比对，约 1% 命中；B ✅ [第九巡回法院判例解读](https://www.haynesboone.com/news/alerts/ai-legal-news-ninth-circuit-rejects-dmca-section-1202%28b%29-theory.pdf) 引 GitHub 150 字符去重过滤器；C ❌ "1% 的训练数据逐字匹配"简化过度：官方是"约 1% 的建议匹配**公开代码**"，且限定在启用过滤器、带上下文的条件。
- **口径差**：原口径 1% ≈ 长建议中匹配公开代码的比例（可被过滤器拦下的那部分）；报告写成"1% 情况下可能生成训练数据逐字匹配"，易被读成全部补全输出的 1%。
- **改法**：改为"GitHub 披露：启用重复检测时，约 1% 的长建议（≥150 字符）匹配公开代码；该比例不能外推为全部输出"。

### E08 · 数字失真
- **位置**：`topics/11-法律合规与知识产权/README.md:129`。
- **三票**：A ✅ [Article 99 官方合并文本](https://paymentslaw.eu/ai-act/art-99/)：Art.5 违规 3500 万/7%、其他运营者义务 1500 万/3%；B ❌ 同条 Art.99(5)：向监管机构提供不实信息为 **750 万欧或 1%**（[EUR-Lex 合并文本](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:02024R1689-20260727)）；C ❌ 报告写 1.5%，与官文 1% 冲突，无任何一手支持。
- **口径差**：前两档正确，第三档比例放大约 50%（1.5% vs 1%）。
- **改法**：改为"750 万欧元或全球年营业额 **1%**"；同时建议补"罚款档位适用于不同义务类型"。

### E09 · 成立但口径需限定
- **位置**：`topics/11-法律合规与知识产权/README.md:155`。
- **三票**：A ✅ [中国消费者报 2025-06-25](https://zxb.ccn.com.cn/html/zxb/20250625/133056.html)：中央网信办"清朗·整治 AI 技术滥用"第一阶段，累计**处置**违规小程序、应用程序、智能体等 AI 产品 3500 余款、清理违法违规信息 96 万余条、处置账号 3700 余个；B ✅ 同文确认行动 2025 年 4 月启动；C ❌ "下架""封禁"是处置的子集，原文未逐项拆分。
- **口径差**：① "处置"≠"下架"；② 数据是 4 月启动、6 月公布的第一阶段累计值，不是"2025 年 4 月"单月结果；③ 3500 余款包含小程序/应用/智能体三类。
- **改法**：改为"截至 2025-06 第一阶段：处置 AI 产品 3500 余款、清理信息 96 万余条、处置账号 3700 余个（行动 2025-04 启动）"。

### E10 · 已过时
- **位置**：`topics/12-横切主题/README.md:57`（关联数字见 `:82`、`:94`）。
- **三票**：A ❌ [NBER 官网摘要](https://www.nber.org/papers/w35275)（2026-09 修订）已写"more than **500,000** GitHub developers"；B ✅ [NBER 工作论文 PDF](https://www.nber.org/system/files/working_papers/w35275/w35275.pdf)（2026-05 版）与 [CEPR/VoxEU](https://cepr.org/voxeu/columns/writing-code-versus-shipping-code-productivity-effects-across-generations-ai-coding) 仍为 10 万+；C ❌ 报告 7-26 定稿用 5 月版，当前应更新。
- **口径差**：样本从 10 万+ 改为 50 万+；同时摘要口径为 autocomplete +30%、interactive agents +180%、autonomous agents +240%，发布仅 +30%——报告 `:82` 的"发布仅 +20%"也需一并改。
- **改法**：改为"50 万+ GitHub 开发者（NBER WP 35275，2026-09 修订）"；同步修正 +180%/+20% 的归属与数值。

### E11 · 成立但口径需限定
- **位置**：`topics/12-横切主题/README.md:89`。
- **三票**：A ✅ [LinearB 2026 基准](https://linearb.io/library/engineering-benchmarks-and-research/ai-coding-adoption-statistics)：AI 辅助 PR 的 P75 为 400+ 行、约为非 AI PR 的 2.5 倍；B ✅ [Faros 2025 报告](https://storage.pardot.com/1045823/1752512825oEfps6iq/AI_Engineering_Impact_Report_July_2025_Faros_AI.pdf)：高采纳团队 PR 尺寸 +154%（≈2.54×）；C ❌ "评审者更快浏览"无一手支持，且与 Faros"+91% 评审时间"、[Faros 2026](https://www.faros.ai/blog/ai-speed-trap-takeaways)"未审合并率上升 76.3%"相反。
- **口径差**：尺寸/倍数成立（P75 400 vs 157 与 2.5× 自洽）；"评审更快"是推断，不能与"评审时间 +91%"并存。
- **改法**：保留 2.5×/400 行并标注 LinearB 2026；删除"更快浏览"，改写为"评审时间整体上升（Faros +91%），但单 reviewer 阅读深度下降"需另找证据。

### E12 · 成立但口径需限定
- **位置**：`topics/12-横切主题/README.md:102`。
- **三票**：A ✅ [ACM FSE 论文](https://dl.acm.org/doi/10.1145/3696630.3728544)：ACH 覆盖 Meta 7 个平台的 10,795 个 Android Kotlin 类，生成 9,095 个 mutant、571 个隐私加固测试；B ✅ [UCL 论文页](https://discovery.ucl.ac.uk/id/eprint/10218052/)：73% 是"engineers accepted 73% of its **tests**"（Messenger/WhatsApp test-a-thons）；C ❌ "73% 工程师接受率"易被读成工程师采纳工具/流程的比例，原文是**测试接受率**。
- **口径差**：局部（Meta 内部 7 平台、两场 test-a-thon）→ 报告写成通用"工具应用"；测试接受率 → "工程师接受率"。
- **改法**：改为"Meta 在 7 个平台 10,795 个 Kotlin 类上试点 ACH，Messenger/WhatsApp test-a-thon 中工程师接受了 73% 的生成测试"。

### E13 · 成立
- **位置**：`topics/12-横切主题/README.md:114`（另见 `:254`、Ch07 `:236`）。
- **三票**：A ✅ [CircleCI 2026 报告解读](https://circleci.com/blog/five-takeaways-2026-software-delivery-report/)：28,738,317 个工作流、主分支成功率 70.8%、五年最低、推荐基准 90%、恢复时间 72 分钟；B ✅ [Thoughtworks 独立解读](https://www.thoughtworks.com/insights/blog/generative-ai/a-thoughtworks-perspective-on-circleci-s-2026-state-of-software-) 数字一致；C ✅ 无数字反证。
- **口径差**：数字成立；但"AI 生成代码导致 CI 失败率上升"是相关性论述（CircleCI 自身也只说平均吞吐 +59%、主分支下降），正文不得写成因果。
- **改法**：保留 70.8%/2800 万；正文因果句改为"与 AI 采纳同期的相关性"。

### E14 · 成立但口径需限定
- **位置**：`topics/14-Agent-Harness与运行时/141-Harness架构模型.md:58`（复用于 `:179`、`:21`）。
- **三票**：A ✅ [VILA-Lab 仓库 README](https://github.com/VILA-Lab/Dive-into-Claude-Code)：~512K 行、1,884 个 TS 文件，仅 1.6% 为 AI 决策逻辑；B ✅ [arXiv:2604.14228](https://arxiv.org/abs/2604.14228) 同一结论；C ❌ 单一产品（Claude Code v2.1.88）的**代码行占比**，不能推出"所有 Harness 的可靠性取决于 98.4% 的工程质量"这一普遍命题。
- **口径差**：原口径=一款产品的源码行占比；报告口径=Harness 普遍设计规律（"这意味着……不取决于模型"）。
- **改法**：改为"对 Claude Code 单一代码库的分析显示……（样本=1 个产品，不能代表全行业）"。

### E15 · 成立但口径需限定
- **位置**：`topics/14-Agent-Harness与运行时/141-Harness架构模型.md:74`。
- **三票**：A ✅ [ZenML LLMOps](https://www.zenml.io/llmops-database/building-and-operating-agentic-ai-coding-products-at-scale-with-temporal)：~50M Temporal actions/日、7M+ workflows/日，合并 PR 约 1/3 来自 Cloud Agents；B ✅ [byteiota 引 CEO](https://byteiota.com/cursor-35-cloud-agents-isolated-vms/)：35% 指 Cursor **自家 monorepo**；C ❌ 报告正文删去"Cursor 内部"限定，且附录 C 的 D27 已把"Cursor 35%"列为 ⛔ 已隔离，本章未同步处置。
- **口径差**：原口径=Cursor 内部仓库的合并 PR 占比（单公司自报）；报告口径=行业通用的"Cloud Agents 生成 35% 合并 PR"。这是本次最典型的"局部试点→全行业"口径混淆，且与 §1.1 的隔离决定冲突（隔离未贯通到章节层）。
- **改法**：改为"Cursor 自述：其内部 monorepo 约 35% 的合并 PR 由 Cloud Agents 产生（单公司数据）"；或按附录 C 隔离处置，从正文删除。

### E16 · 成立但口径需限定
- **位置**：`topics/14-Agent-Harness与运行时/141-Harness架构模型.md:131`、`142-工具注册与MCP协议.md:15`。
- **三票**：A ✅ [97M 下载报道](https://api.news.bitcoin.com/mcp-in-2026-97-million-downloads-and-growing-crypto-infrastructure-from-bitgo-to-coingecko/)：~97M/月、Python+TypeScript 合计、厂商自报，2024 年底约 10 万起算；B ✅ [Nordic APIs](https://nordicapis.com/10-interesting-mcp-statistics/)：MCP.so 收录 21,000+ 服务器、Glama 23,000+；C ❌ 2024.11→2026.3 为 **16 个月**（非 18）；"800 万（2025.4）"无一手来源；21,000+ 是目录收录数而非活跃服务器数。
- **口径差**：下载量=厂商自报的 SDK 安装次数（非采用率/部署数）；服务器数=目录条目（含未验证）；时间跨度算错 2 个月。
- **改法**：改为"月下载约 9,700 万次（厂商自报，Py+TS 合计，16 个月增长约 970×）；公共目录收录 21,000+ 个服务器（MCP.so，非活跃数）"。

### E17 · 成立
- **位置**：`topics/15-模型选型与评估/151-编码模型能力对比.md:19`。
- **三票**：A ✅ [OpenAI 官方声明](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)（2026-02-23）：SWE-bench Verified 污染严重、建议改用 SWE-bench Pro；[中文版](https://openai.com/zh-Hans-CN/index/why-we-no-longer-evaluate-swe-bench-verified/) 给出 Gemini 3 Flash 仅凭任务 ID 即逐字输出任务描述与参考补丁的实例；B ✅ [BenchGecko](https://benchgecko.ai/learn/glossary/humaneval)：前沿模型 HumanEval pass@1 普遍 90%+，基准已饱和；C ✅ 未发现反证。
- **口径差**：无。仅"部分模型"应写明是 OpenAI 的污染探测结果（Gemini 3 Flash 等），不是所有模型。
- **改法**：保留；建议补"OpenAI 2026-02 停止评估 SWE-bench Verified"这一时点。

### E18 · 数字失真
- **位置**：`topics/15-模型选型与评估/151-编码模型能力对比.md:32-33`。
- **三票**：A ❌ 76.2% 是 **Gemini 3 Pro** 的 SWE-bench Verified 成绩（[腾讯云引 Google 官方数据](https://cloud.tencent.com.cn/developer/article/2617768)）；B ✅ Gemini 3 Flash 为 78%（[报道](https://zhuanlan.zhihu.com/p/1984822804827378905)）；C ❌ DeepSeek-V4-Pro 官方为 80.6%，"76.2%"无一手（[DeepSeek 官方](https://api-docs.deepseek.com/news/news260424/)）。
- **口径差**：模型名错位（把 Pro 的分数贴在 Flash 行上）+ DeepSeek 数字过时；"开源第一（MIT）"在 2026-04 Preview 时点尚可，但 7 月后已被自家 V4-Flash/GA 版本覆盖，需注版本。
- **改法**：表中改为 Gemini 3 Pro 76.2%、Gemini 3 Flash 78%、DeepSeek-V4-Pro 80.6%，并统一标注基准名（SWE-bench Verified）与版本日期。

### E19 · 成立但口径需限定
- **位置**：`topics/15-模型选型与评估/151-编码模型能力对比.md:63-64`（含 `:60-70` 的结论段）。
- **三票**：A ✅ [Adevinta 官方博客](https://adevinta.com/techblog/a-pragmatic-evaluation-of-software-engineering-ai-tooling/)：77 名工程师、165 个真实任务、4 周（2025-05/06），Claude Code ~43%/74%、Cursor ~24%/59%、Copilot ~1%/44%；B ✅ [作者博客](https://manuelsh.github.io/blog/2026/pragmatic-evaluation-ai-tooling/) 逐项一致（含 95% CI 42.5–44.5 等）；C ❌ 原文明确"非随机试验、工具按团队分配、以工程师估计工时为分母"，报告却称"3 款工具盲评"；原文把差距归因于"默认模型选择（Claude Code 自动选强模型、token 消耗 60×）与计价方式"，报告写成"计划-执行架构、而非 LLM 本身差异"。
- **口径差**：数字成立，但① 单公司 4 周试点；② 非盲评；③ 归因与原文相反（原文认为模型/默认配置影响大）。
- **改法**：删"盲评"；结论改为"Adevinta 试点中 Claude Code 表现最好，作者归因于其默认自动选择更强模型与计价方式（单公司 4 周试点，不可外推）"。

### E20 · 数字失真（先回 Ch07 原文）
- **原始出处**：`topics/07-CICD与DevOps/README.md:11-13`、`:32-33`（来源表）、`:78`、`:164`、`:236`；速览 `reports/15-章节要点速览.md:85` 只是转述。
- **三票**：A ✅ 28M+ 工作流与 70.8% 来自 [CircleCI 2026 报告](https://circleci.com/blog/five-takeaways-2026-software-delivery-report/)（28,738,317）；B ❌ "审查中位时间 +400%+"署名为 Faros 2025，但 [Faros 2025 报告](https://storage.pardot.com/1045823/1752512825oEfps6iq/AI_Engineering_Impact_Report_July_2025_Faros_AI.pdf) 实测是 PR +98%、review 时间 +91%、PR 尺寸 +154%，[Faros 2026](https://www.faros.ai/blog/ai-speed-trap-takeaways) 为 PR 尺寸 +71.8%、QA 时间 +300.6%，均无 400%；C ❌ "每开发者 PR 产出 5 倍"来源仅写"行业报告"，反向检索所有主流遥测（Faros +98%、GitClear/Heilman +40.5%）均不支持 5×。
- **口径差**：400%+ 与所引报告差 4 倍以上（+91% vs +400%）；5× 无一手；28M+/70.8% 成立。
- **改法**：删除"5 倍""400%+"，改为"高 AI 采纳团队 PR 数 +98%、评审时间 +91%、PR 尺寸 +154%（Faros 2025）；2026 年 PR 尺寸 +71.8%、QA 时间 +300.6%"。速览同步改。

### E21 · 数字失真（先回 Ch05 原文）
- **原始出处**：`topics/05-数据库与数据层/README.md:20`（"90% 准确率"误导）、`:188`（Spider 85–90%、BIRD 65–72%）、`:196`（真实企业 Schema 20–40%）；速览 `reports/15-章节要点速览.md:67` 转述为"90%+、约 60–70%、20–30% 差值"。
- **三票**：A ✅ [Dremio](https://www.dremio.com/blog/text-to-sql-vs-agentic-analytics-what-the-upgrade-requires/)：BIRD 复杂查询最好模型 60–70%、简单单表接近 90%；B ✅ [行业分析](https://www.lumevalley.com/article-5867.html)：Spider 85–90%，基准与生产存在"性能悬崖"；C ❌ 60–70% 是 BIRD **基准**成绩，不是生产企业准确率；Ch05 自己写生产企业 20–40%，速览与之直接矛盾；"差 20–30pp"无任何来源。
- **口径差**：基准（BIRD 60–70%）被当生产（报告 60–70%）；本仓正文（20–40%）与速览（60–70%）互斥，属自相矛盾的最高风险形态。
- **改法**：统一为"基准：Spider ~87%、BIRD ~65–72%；真实企业 Schema 上生产准确率约 20–40%（dbt 语义层可提升）；两者不可直接类比"。

### E22 · 成立但口径需限定（先回 Ch10 原文）
- **原始出处**：`topics/10-安全工程/README.md:11`（56 个/5–10 倍）、`:24`（74 个）、`:92-93`（95.1%/84%）；速览 `reports/15-章节要点速览.md:115` 只是转述。
- **三票**：A ✅ [InfoSecurity](https://www.infosecurity-magazine.com/news/ai-generated-code-vulnerabilities/)：Q1 月度 6/15/35=56、累计 74；"five to 10 times…roughly 400 to 700"为研究者**估计**；B ❌ [arXiv v3](https://arxiv.org/abs/2602.14211) 的 SkillJect 不是 95.1%（见 E06）；C ❌ "56 个 CVE"未标"Q1 小计"，在速览里易被读成累计，与 E03 的 74 冲突。
- **口径差**：① 56 是 Q1 小计而非总量；② 5–10× 是估计区间，不是观测值；③ 95.1% 沿用旧版论文，应更新。
- **改法**：改为"2026 Q1 新增 56 个 AI 归因 CVE（累计 74）；研究者估计真实规模为 5–10 倍（约 400–700，未经观测证实）；提示注入方向 SkillJect 分模型 ASR 47.0%–97.2%"。

## 口径混淆专项（指令 2b）

### ① 基准通过率 / 采纳率 → 被写成生产代码占比
| 断言 | 原始口径 | 报告口径 | 风险 |
|---|---|---|---|
| E04 | 80 任务 × 100+ 模型的**受控测试失败率** 45% | "45% 的 AI 生成代码引入已知缺陷" | 读者会当作生产缺陷率 |
| E05 | 470 个开源 PR 的**每 PR 审查发现数** 1.7× | "AI 代码问题 1.7 倍、漏洞密度 1.5–2 倍" | 审查发现≠生产漏洞密度 |
| E21 | BIRD **基准** 60–70%、Spider 85–90% | "离线 90%+ vs 生产 60–70%，差 20–30pp" | 基准当生产，且与 Ch05 自述 20–40% 矛盾 |
| E16 | SDK 月**下载量** 9,700 万（厂商自报） | "MCP 生态 9,700 万" | 下载≠部署/采纳率 |
| E01 | 55 人自报"已在 RE 中用 AI" | 已标 n=55，未外推 | 通过（仅需防"行业"误读） |

### ② 局部试点 → 被外推为全公司 / 全行业
| 断言 | 原始范围 | 报告写法 | 风险 |
|---|---|---|---|
| E15 | **Cursor 自家 monorepo** 约 35% 合并 PR | "35% 的合并 PR 由 Cloud Agents 生成" | 最强口径混淆；且附录 C 已隔离，本章未同步 |
| E12 | Meta 内部 7 平台、Messenger/WhatsApp test-a-thon | "已应用于 10,795 个类，73% 工程师接受率" | 测试接受率被读成工具采纳率 |
| E14 | Claude Code **单一产品** v2.1.88 的代码行占比 | "Harness 的可靠性不取决于模型，而取决于 98.4%" | 单产品→全行业规律 |
| E19 | Adevinta 单公司 4 周试点、非随机非盲评 | "L4 企业实证""工具选择比模型选择影响更大" | 单公司试点→方法论结论 |

## 与其他任务的去重
- **task-3 / 附录 C 已覆盖但本组给出新证据**：D17（Copilot 1%）→ E07（补 GitHub 一手口径）；D23（ISE 2025 存在性）→ E01（已可逐项核对）；D27（Cursor 35%/Google 75% 已隔离）→ E15（**新发现**：隔离决定未传导到 `141:74`，附录 C 的隔离只管住了附录，章正文仍在裸奔）。
- **M01/M02**（表 B）不在本组范围，未重复核。
- 本地基线（`01-baseline.md`）的节点数/日期问题未在本组重复。

## 交 task-9 的收口建议（按危险度排序）
1. **P0 / E15**：给 `141:74` 补"Cursor 内部 monorepo"限定，或按附录 C 隔离处置同步删除——当前"隔离已生效"的结论在章节层不成立。
2. **P0 / E20**：删除"5 倍""400%+"（速览与 Ch07 两处），换成 Faros 实测 +98%/+91%/+154%（2025）或 +71.8%/+300.6%（2026）。
3. **P0 / E21**：统一速览与 Ch05：BIRD 60–70% 是基准；生产 20–40%；删除"差 20–30pp"。
4. **P0 / E08**：欧盟 AI Act 第三档 1.5% → **1%**（法律事实错误）。
5. **P1 / E18**：模型-分数错位重排（Gemini 3 Pro 76.2、Gemini 3 Flash 78、DeepSeek-V4-Pro 80.6）。
6. **P1 / E06、E22**：SkillJect 95.1% → v3 分模型值（47.0%–97.2%）；AIShellJack 84% 加"最高"。
7. **P1 / E02、E10、E16**：时间/样本/跨度校正（Bolt 2 个月、NBER 50 万+、MCP 16 个月）。
8. **P2 / E04、E05、E09、E11、E12、E14、E19**：按上文"改法"补限定语，数字本身可保留。
