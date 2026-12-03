---
title: "14.1 Harness 架构模型"
date: "2026-12-03"
lang: zh-CN
---

## 14.1 Harness 架构模型

> Harness 是 AI 编程 Agent 的"操作系统"——位于大模型 API 和开发者之间，负责工具调用拦截、权限检查、上下文组装和状态持久化。2025-2026 年分化出三条清晰的演进路径。

> **2026-12-03 复核说明**：本章正文定稿于 2026-07-26。本页已按 2026Q4 时效核查（`audit/2026Q4/05-currency.md`、`08-e-group.md`）更新产品事实与数字：更正处给出可点开链接；「事实」与「推断」分开标注；未能取得一手源的写「待复核」。

---

## 14.1.1 三条演进路径

2025-2026 年，AI 编程 Agent 的运行时架构分化出三条路径：**CLI 原生型**、**IDE 嵌入型**和**云端自治型**。三条路径共享同一核心逻辑（Agent Loop），但在沙盒隔离、上下文管理和用户交互模式上存在根本性分歧。

> **2026-12 复核（推断）**：三条路径作为分析框架仍成立，但产品层正在收敛——本地 Agent 与云端 Agent 已收进同一侧栏并支持双向 handoff（Cursor 3），云端侧的管理单位也从"单个会话"变为"数十至数百个并行 Agent + 多人共享项目"（Grok Build）。因此下图与下表应读作**能力理想型**，而非互斥的产品分类。

```mermaid
flowchart TB
    subgraph CLI["🖥️ CLI 原生型"]
        C1[Claude Code] --- C2[Codex CLI]
        C3["while-loop 架构<br/>98.4% 确定性基础设施<br/>仅 1.6% AI 决策逻辑<br/>（Claude Code 单库样本）"]
    end
    subgraph IDE["💻 IDE 嵌入型"]
        I1["Cursor 3 / Grok Build 桌面端"] --- I2[Windsurf Cascade]
        I3["统一 Agents 工作台<br/>多仓 + local↔cloud handoff<br/>插件市场（MCP/skills/subagents）"]
    end
    subgraph Cloud["☁️ 云端自治型"]
        D1[Devin] --- D2["Cursor Cloud / Grok Build Cloud"]
        D3["Hypervisor 级 VM 隔离<br/>Temporal 工作流引擎<br/>工单→PR 全生命周期"]
    end
    CLI -->|"终端优先<br/>CI/CD 无头执行"| USE1[开发者在本地终端操作]
    IDE -->|"IDE 内无缝体验<br/>日常全栈开发"| USE2[开发者在 IDE 内操作]
    Cloud -->|"异步长时间运行<br/>无需本地资源"| USE3[开发者离线等待结果]
    style CLI fill:#e8f0fe
    style IDE fill:#e8f5e9
    style Cloud fill:#fff3e0
```

### CLI 原生型：while-loop + 确定性基础设施

**Claude Code** 的核心架构是经典的 Agent Loop：

```javascript
queryLoop() {
  while (running) {
    response = callModel(assembledContext)
    for (toolUse in response) {
      checkPermissions(toolUse)       // 权限门控
      executeHook("PreToolUse")        // Hook 拦截
      result = dispatchTool(toolUse)   // 工具路由
      executeHook("PostToolUse")       // Hook 后处理
      appendToContext(result)          // 上下文累积
    }
  }
}
```

VILA-Lab 对 Claude Code v2.1.88 约 51.2 万行 TypeScript 源码的逆向分析显示：**仅 1.6% 的代码是 AI 决策逻辑，其余 98.4% 是确定性基础设施**——权限门控、上下文管理、工具路由、崩溃恢复和 Compaction 逻辑（[VILA-Lab 仓库](https://github.com/VILA-Lab/Dive-into-Claude-Code)、[arXiv:2604.14228](https://arxiv.org/abs/2604.14228)）。

> **口径限定（2026-12 复核）**：这是**单一产品、单一代码库**的代码行占比，不能推出"所有 Harness 的可靠性都取决于 98.4% 的工程质量"这一普遍命题（2026Q4 核查 E14 已将此列为"局部数据被外推"）。可以支持的推断是：在该产品中，可靠性投入主要落在确定性基础设施，而不是模型决策代码。

**Codex CLI**（Apache 2.0，2025 年 4 月发布）同样采用 Agent Loop，但基于 OpenAI Responses API（非 Chat Completions）；发布时默认模型为 o4-mini，2026 年默认模型已多次更迭（**当前默认模型待复核**）。其关键差异化在于：(1) 多提供商支持（OpenAI/Azure/Gemini/Ollama/DeepSeek 等），(2) 开源可审计的沙盒实现，(3) macOS Seatbelt + Linux Docker 的双平台沙盒策略。

2026 年 CLI 形态的增量主要在**后台化**：Claude Code 于 2026-05 起提供 `claude agents`、`claude --bg` 与 `/workflows`——会话可在后台运行，无需挂着终端，并支持 attach/detach（[Claude Code changelog](https://code.claude.com/docs/en/changelog)）；Codex CLI 的 `codex exec` 是标准 headless 入口（[Codex headless 指南](https://devhints.io/codex-headless-tasks)）。"CI/CD 无头执行"已从 CLI 型的一个用途，变成独立的形态特征（后台/多会话/远程接管）。

### IDE 嵌入型：工作区隔离 + 并行 Agent

**Cursor 2.0**（2025）引入了 **Shadow Workspace** 机制——通过 FUSE（用户态文件系统）实现写时复制（Copy-on-Write）代理文件夹。每个后台 Agent 获得独立的文件系统视图，Agent 写入操作先进入 Shadow 层，人类审查通过后才合并回实际文件系统。配合 Git Worktree，最多支持 **8 个 Agent 并行执行**——每个在独立的分支和工作树中运行，互不干扰。这是 2.0 时期的架构。

**Cursor 3**（[2026-04-02 发布](https://cursor.com/blog/cursor-3)）把交互层重建为以 Agent 为中心的**统一工作台**：多仓工作区、本地与云端 Agent 同列一个侧栏、支持 local↔cloud 双向 handoff，并提供插件市场（MCPs/skills/subagents）。此后主体易主并更名：SpaceX 于 2026-06-16 签约、**2026-08-14 完成对 Anysphere（Cursor）的收购**（[Gigazine 报道](https://gigazine.net/gsc_news/en/20260816-spacex-officially-closes-cursor-acquisition)）；**2026-11-30 Cursor 更名为 Grok Build**（[官方公告](https://grok.com/news/cursor-is-now-grok-build)）：桌面端即原 Cursor，TUI 为原 Grok Build TUI 叠加 Cursor agent harness，官方定位是"为管理数十至数百个并行 Agent 而设计"，并提供 Agents SDK、Projects（多人共享上下文）、computer use 与 SSH 长时运行。**"最多 8 个 Agent"是 Cursor 2.0 的对外数字，Grok Build 未给硬上限。**

**Windsurf Wave 13**（2026 年 2 月）推出 **5 路并行 Cascade Agent**，采用同样的 Git Worktree 隔离策略，但增加了专用终端面板——每个 Agent 拥有独立的终端会话，开发者可以实时观察每个 Agent 的命令执行（该数字截至 2026-02；2026 下半年版本是否有更新，**待复核**）。

IDE 嵌入型的核心优势是 **免配置体验**：开发者无需离开 IDE 即可从"代码补全"平滑过渡到"Agent 自主执行"，上下文自动从当前文件、项目结构和 Git 历史中组装。

### 云端自治型：完全隔离 + 异步执行

**Devin** 运行于云端 VM 沙盒中，采用**计划→执行→验证**三段式架构。报告期引用的执行模型 **SWE-1.6**（约 950 tokens/sec）已被 **SWE-2** 取代（Cognition，[2026-09-10](https://explainx.ai/blog/cognition-swe-2-devin-frontier-coding-september-2026)）：据二手报道，SWE-2 在 FrontierCode 1.1 上 50.0%、Terminal-Bench 2.1 上 92.8%，且较 Fable 5.1 便宜 64%（Cognition 未在公开模型页给出全部数字，**待一手确认**）。从工单（Issue/Ticket）解析需求、规划实施方案、执行代码变更、运行测试验证、提交 PR——全流程无需人类实时参与。关键安全设计是 **Hypervisor 级 VM 隔离**，支持跨异步间隙的状态快照和恢复。

**Cursor Cloud Agents**（2026-11-30 起随 Cursor 并入 Grok Build 品牌）基于 Temporal 工作流引擎：每日 **5000 万+ Temporal actions**、**700 万+ workflows**，从自研编排（约 90% 可靠性）迁移到 Temporal 后 activity 成功率超过 99%（[ZenML 案例](https://www.zenml.io/llmops-database/building-and-operating-agentic-ai-coding-products-at-scale-with-temporal)）。

> **口径更正（事实，2026-12）**：原文"35% 的合并 PR 由 Cloud Agents 生成"删去了限定语。Cursor 披露的原始口径是——**其内部合并 PR 中约三分之一（约 35%）由 Cloud Agents 产生**，这是**单公司内部仓库**数据（同上来源；另见 [byteiota 引 CEO](https://byteiota.com/cursor-35-cloud-agents-isolated-vms/)），不能外推为行业占比。该断言在 2026Q4 核查中被列为"局部数据被外推"的典型（`audit/2026Q4/08-e-group.md` E15），本页已补回限定。

| 维度 | CLI 原生型 | IDE 嵌入型 | 云端自治型 |
|------|-----------|-----------|-----------|
| **代表** | Claude Code, Codex CLI | Cursor 3（Grok Build 桌面端）, Windsurf | Devin, Cursor Cloud（Grok Build Cloud） |
| **沙盒** | 进程级 / OS 级 (Seatbelt) | Git Worktree + FUSE | Hypervisor VM |
| **并行度** | 1 Agent（本地）；可后台/远程会话 | 多 Agent 并行（Cursor 2.0 为 8；Grok Build 称数十至数百） | 无限制（云端弹性） |
| **交互模式** | 终端 REPL + 后台会话 | 统一 Agents 侧栏 + local↔cloud handoff | 异步（PR 回调）+ 多人共享项目 |
| **最佳场景** | CI/CD 无头执行（`claude -p`/`codex exec`/`--bg`）、脚本化 | 日常全栈开发、跨仓任务 | 大规模重构、跨仓库变更、长时运行 |
| **上下文** | 显式文件 Read 触发 | 自动从 IDE/工作区收集 | 从 Issue/PR 描述组装 |
| **安全模型** | 7 级信任谱系 + ML 分类器 | Shadow Workspace（2.0）+ 审查合并 | VM 全隔离 + 网络策略 |

---

## 14.1.2 五层架构模型

三条演进路径在实现上存在差异，但主流 Harness 实现共享一个**五层参考架构**：

```mermaid
flowchart LR
    subgraph L1["① 工具层 Tool Layer"]
        T1["Read / Edit / Bash"]
        T2["Glob / Grep / WebSearch"]
        T3["MCP 外部工具"]
    end
    subgraph L2["② 权限层 Permission Layer"]
        P1["7 级信任谱系"]
        P2["ML 分类器 (yoloClassifier)"]
        P3["PreToolUse / PostToolUse Hook"]
    end
    subgraph L3["③ 沙盒层 Sandbox Layer"]
        S1["进程级 (Seatbelt)"]
        S2["容器级 (Docker)"]
        S3["VM 级 (Hypervisor)"]
    end
    subgraph L4["④ 编排层 Orchestration Layer"]
        O1["Agent Loop 主循环"]
        O2["多 Agent 并行调度"]
        O3["工作流引擎 (Temporal)"]
    end
    subgraph L5["⑤ 观测层 Observability Layer"]
        V1["Trace / Log / Metrics"]
        V2["Token 成本归因"]
        V3["幻觉工具调用检测"]
    end
    L1 --> L2 --> L3 --> L4 --> L5
    style L1 fill:#e3f2fd
    style L2 fill:#fff8e1
    style L3 fill:#fce4ec
    style L4 fill:#e8f5e9
    style L5 fill:#f3e5f5
```

### ① 工具层 — Agent 的"手"

Claude Code 内置 6 种工具类型（Read/Edit/Bash/Glob/Grep/WebSearch），每种工具有独立的输入 Schema 和输出格式。Cursor 通过 Composer Agent 模式提供多文件编辑能力——一个 Agent 调用可同时修改多个文件。Devin 拥有完整 Shell + 编辑器 + 浏览器工具链，使其能执行"打开浏览器查看前端渲染效果 → 修改代码 → 刷新验证"的完整闭环。

**MCP（Model Context Protocol）** 将工具层从"内置"扩展为"开放生态"——Tier-1 SDK 月下载已接近 5 亿次（2026-07，TS/Python 累计破 10 亿），官方 Registry 的 latest 条目在 2026-12-01 为 79,330 条（详见 [14.2 工具注册与 MCP 协议](142-工具注册与MCP协议.md)）。

### ② 权限层 — Agent 的"门禁"

Claude Code 的 7 级渐进信任谱系代表了当前最细粒度的权限控制：

| 级别 | 模式 | 行为 |
|:---:|------|------|
| 1 | `plan` | 仅读取和分析，不执行任何变更 |
| 2 | `default` | 每次工具调用前询问用户 |
| 3 | `acceptEdits` | 自动批准文件编辑，Bash 仍需确认 |
| 4 | `auto` | ML 分类器两阶段评估，安全的自动执行 |
| 5 | `dontAsk` | 跳过确认，仅记录日志 |
| 6 | `bypassPermissions` | 绕过所有权限检查（极度危险） |
| 7 | `bubble` | 将权限决策向上传递给父 Agent |

`auto` 模式使用独立 ML 分类器（`yoloClassifier.ts`）进行两阶段工具安全评估——第一阶段判断操作是否"显然安全"（如读取已知文件），第二阶段对边界案例进行概率评估。这确保了权限决策**独立于大模型**——即使模型产生幻觉或被注入恶意指令，权限层仍有独立的判定能力。

### ③ 沙盒层 — Agent 的"隔离舱"

三种沙盒方案在安全性和性能之间取不同平衡点：

| 方案 | 代表 | 隔离强度 | 性能开销 | 适用场景 |
|------|------|:---:|:---:|------|
| **进程级** | Apple Seatbelt (`sandbox-exec`) | ⭐⭐ | 极低 | macOS 本地开发 |
| **容器级** | Docker + iptables | ⭐⭐⭐ | 低 | Linux CI/CD、Codex CLI |
| **VM 级** | Hypervisor (Devin) | ⭐⭐⭐⭐⭐ | 中 | 云端自治 Agent、不可信代码 |

Codex CLI 在 macOS 上使用 Apple Seatbelt（`sandbox-exec`）实现进程级沙盒——限制文件系统访问范围、网络出站连接和系统调用。Linux 上降级为 Docker + iptables。Devin 从容器级升级到 Hypervisor 级 VM 隔离，支持跨异步间隙的状态快照——Agent 可以暂停、保存完整 VM 状态、数小时后恢复执行。

### ④ 编排层

多 Agent 的并行调度、工作流定义和 Agent 间通信。详见 [14.6 多 Agent 编排引擎](146-多Agent编排引擎.md)。

### ⑤ 观测层

Agent 行为的 Trace/Log/Metrics 三支柱、Token 成本归因和幻觉工具调用检测。详见 [14.7 Harness 可观测性](147-Harness可观测性.md)。

---

## 14.1.3 Harness 设计原则：从模型依赖到工程确定性

五层架构的共同设计哲学可概括为三条原则：

1. **独立性原则**：每一层的决策逻辑独立于大模型。权限判定不依赖模型"自觉"，沙盒隔离不依赖模型"自律"，观测审计不依赖模型"自报"。

2. **纵深防御原则**：安全边界不在 Prompt 层（本质是建议性的），而在工具层→权限层→沙盒层的逐层强制执行。即使模型被注入恶意指令，仍需要穿透三层防御才能造成实际损害。

3. **确定性优先原则**：在 Claude Code 这一样本中，98.4% 的代码是确定性基础设施（非 AI 逻辑），意味着其行为可审计、可复现、可验证（单产品样本，不外推）。当 Agent 行为异常时，问题可以定位到具体的 Harness 层而非"AI 的幻觉"。

> **核心推论（推断）**：对这类 Harness 而言，可靠性更多取决于权限门控的细粒度、沙盒隔离的强度和观测审计的完整性，而不是模型本身的稳健性。这是从"信任模型"到"信任工程"的范式转移——但"98.4%"是单产品代码行占比，不是行业常数。

---

> **来源**：VILA-Lab《Dive into Claude Code》（[arXiv:2604.14228](https://arxiv.org/abs/2604.14228)，v2.1.88 约 51.2 万行 TS 逆向分析，单产品）；[Cursor 3 发布](https://cursor.com/blog/cursor-3)（2026-04-02）；[Cursor is now Grok Build](https://grok.com/news/cursor-is-now-grok-build)（2026-11-30）；[SpaceX 完成收购 Cursor](https://gigazine.net/gsc_news/en/20260816-spacex-officially-closes-cursor-acquisition)（2026-08-14）；[ZenML：Cursor × Temporal](https://www.zenml.io/llmops-database/building-and-operating-agentic-ai-coding-products-at-scale-with-temporal)（5000 万 actions/日、内部约 1/3 合并 PR）；[Cognition SWE-2 报道](https://explainx.ai/blog/cognition-swe-2-devin-frontier-coding-september-2026)（2026-09-10）；[Claude Code changelog](https://code.claude.com/docs/en/changelog)；[Codex headless 指南](https://devhints.io/codex-headless-tasks)；Claude Code 官方文档（权限谱系 + Hook 系统）；Windsurf Wave 13 公告（2026-02）。

---

## 📎 被以下章节引用

- [14.6 多 Agent 编排引擎](146-多Agent编排引擎.md)
- [14.7 Harness 可观测性](147-Harness可观测性.md)
- [141-Harness 架构模型](README.md)
