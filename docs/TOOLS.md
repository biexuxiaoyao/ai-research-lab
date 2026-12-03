---
title: "工具说明（Toolchain）"
date: "2026-12-03"
lang: zh-CN
---

# 工具说明

本仓库的工程设施分两类：**校验门禁**（检查内容是否合规）与**编译输出**（把同一份 Markdown 变成站点 / ePub / HTML / PDF / 思维导图）。
下面按工具逐个介绍：它解决什么问题、怎么用、边界在哪。

## 总览

| 工具 | 一句话 | 谁在用 |
|---|---|---|
| `assemble.py` | **项目适配器**：大纲装配、统计、站点、思维导图；发布已委托 mdtool | 人、`check.sh` 第 6 层、mdtool `publish` |
| `check.sh` | 门禁薄壳，转调 `mdtool` | 人、`hooks/pre-push` |
| `mdtool.checks.headings` | 标题层级与编号体检 | mdtool / `check.sh` 第 2 层 |
| `mdtool.checks.links` | 内部链接 / 图片 /（可选）外链体检 | mdtool / `check.sh` 第 3 层 |
| `mdtool.checks.anchors` | 跨文档 `#锚点` 体检 | mdtool / `check.sh` 第 4 层 |
| `mdtool.checks.claims` | **主张证据台账**校验（含隔离与逾期） | mdtool / `check.sh` 第 5 层 |
| `gen_appendices.py` | 附录 B/D 从源文件**自动生成** | 人、`publish` 前置 |
| `render_mermaid.py` | mermaid → PNG/SVG 预渲染 | 已被 mdtool `render` 取代（保留兼容） |
| `hooks/pre-push` + `install.sh` | 推送前自动跑门禁 | git |

---

## 1. `assemble.py` — 装配与发布引擎

零第三方依赖（仅标准库），以 `RESEARCH-OUTLINE.md` 的知识树为索引，把 `topics/` 下的正文按需拼装。

### 装配类（把散文件拼成整书）

| 命令 | 作用 |
|---|---|
| `topic 01` | 只装配第 01 个方向 |
| `depth 2` / `depth 3` | 按深度装配（L1–L2 概要 / L1–L3 标准分析） |
| `path 1.1.1` | 装配单个节点（**支持 L3/L4**，此前有解析缺陷，已修） |
| `full <out.md>` | 全量装配为单文件（带锚点目录） |
| `pdf-ready <out.md>` | 去 HTML 注释、加 YAML 元数据的 PDF 转换源 |
| `split [dir]` | 按 L1 拆成 18 个分卷文件 |

### 发布类（一份源 → 多格式）

| 命令 | 产物 | 关键实现 |
|---|---|---|
| `site [dir]` | mdBook 站点 | 按**实际分支**生成「编辑此页」链接（原写死 `/main/`，全站 404） |
| `markmap [html]` | 交互式思维导图 | d3/markmap-view/markmap-lib **内联**，断网可用 |
| `epub [epub]` | 电子书 | mermaid 预渲染 PNG；固定 `identifier` + `SOURCE_DATE_EPOCH` 保证可复现 |
| `html [html]` | 自包含单文件 | mermaid 渲染 **SVG** 并内联为 data URI（矢量） |
| `pdf [pdf]` | PDF | 有 xelatex 走 Pandoc，否则 Chrome 无头打印 HTML |
| `publish` | 上面 7 类一次跑完 | site → epub → pdf-ready → split → markmap → html → pdf |

### 体检类

| 命令 | 作用 | 注意 |
|---|---|---|
| `stats` | 节点总数 / 层级 / 状态 / 完成率 | **文档里所有节点数的唯一口径**，勿手写 |
| `status` | 文件行数与拆分健康度 | 超 1000 行建议拆 |
| `suggest-splits` | 给出拆分建议 | — |
| `index` / `backlinks` | 文件索引 / 反向链接 | — |
| `env-check` | 发布环境自检 | 用当前解释器检测 Python（原误报未安装） |

---

## 2. `check.sh` — 六层门禁调度器

```bash
bash check.sh            # 全部六层
bash check.sh lint       # 只跑第 1 层
bash check.sh links      # 只跑第 3 层
bash check.sh claims     # 只跑第 5 层
bash check.sh assemble   # 只跑第 6 层
bash check.sh external   # 第 7 层（可选）：外链抽查，需联网
bash check.sh fix        # 自动修复可修复项
```

| 层 | 脚本 | 查什么 |
|---|---|---|
| 1 | markdownlint-cli2 | 结构规范（40+ 规则，默认全开，配置文件关掉 13 条） |
| 2 | `check_headings.py` | 标题层级 |
| 3 | `check_links.py --strict` | 内部链接与图片 |
| 4 | `check_anchors.py` | 跨文档锚点 |
| 5 | `check_claims.py` | 台账、claim 标记、隔离内容、复核逾期 |
| 6 | `assemble.py` | 全量装配是否成功 |

失败即非零退出；`hooks/pre-push` 依赖这个退出码阻断推送。

---

## 3. `check_headings.py` — 标题结构

规则（按文件）：

- 首标题必须是 H1 或 H2（H3+ 开头报错）；
- **最多一个 H1**；
- **不得跳级**（H2 直接到 H4 报错）；
- 无任何标题则告警。

输出含全局统计（H1/H2/H3/H4+ 数量）与「topic README 用 H1 还是 H2」的一致性检查。

---

## 4. `check_links.py` — 链接体检

```bash
python3 check_links.py           # 内部链接
python3 check_links.py --strict  # 有断链即非零退出
python3 check_links.py --json    # 机器可读
python3 check_links.py --external # 追加外链抽查（联网）
```

- 识别 `[文字](路径.md)`、`[文字](路径.md#锚点)`、`![图](img.png)`、`[[wiki-link]]`；
- 代码块与行内代码会被 mask，不误报；
- **外链模式**：curl 8 并发、10s 超时、浏览器 UA；`401/402/403/418/429/999` 视为「被拦截/付费墙」不算死链；连接失败重试一次；
- URL 内允许一层括号（`…1202(b)-theory.pdf` 曾被截断成假死链，已修）。

---

## 5. `check_anchors.py` — 跨文档锚点

扫描全仓 `[文字](文件.md#标题)`，解析目标文件是否存在同名标题，输出断链清单。只管锚点，不管文件本身是否存在（那是第 3 层的事）。

---

## 6. `check_claims.py` — 主张证据台账

校验 `evidence/claims.json`：

- **字段合法性**：必填项、日期格式、ID 唯一、来源非空；
- **状态一致性**：`quarantined` 必须配 `source_class=Q`，`verified` 必须配 `S/A`；
- **标记双向一致**：正文 `<!-- claim:CLM-XXX -->` 与台账登记的 `locations` 必须对应；
- **隔离回流**：`quarantined` 主张不得出现在受保护面（README、引言、速览等）；
- **复核逾期**：`review_due` 过期即 **exit 1**（`--allow-overdue` 可临时降级为告警）。

---

## 7. `gen_appendices.py` — 附录自动生成

```bash
python3 gen_appendices.py           # 写入附录 B/D
python3 gen_appendices.py --check   # 只比对，不写文件（CI/门禁用）
python3 gen_appendices.py --verbose # 列出每一条
```

- 附录 B：扫描 `topics/**` 的 ```mermaid 块，生成「章节 / 类型 / 标题 / 行号」索引；
- 附录 D：解析 `reports/11-结论与参考文献.md` 的编号文献，生成分类交叉索引；
- 目的：消灭手工维护导致的两类漂移（原手工表 37 条 vs 实际 25 条、附录 D 99 条 vs 正文 106 条）。

---

## 8. `render_mermaid.py` — 图表预渲染

```bash
python3 render_mermaid.py in.md [out.md] --format png|svg --assets DIR --scale 2 --limit N
```

- `png`：ePub 用（兼容性优先）；`svg`：HTML/PDF 用（矢量）；
- 相同内容按哈希去重，只渲染一次；
- **语法清洗**：节点内裸双引号 → 单引号；mindmap 的 `[[x]]` → 全角；`<br/>` → 空格。这三类在 mdBook 里能显示，但 mermaid-cli 会拒绝；
- 失败**保留原代码块**并报告行号，不静默丢弃。

---

## 9. `hooks/` — 推送前门禁

```bash
bash hooks/install.sh     # 一次性：git config core.hooksPath hooks
git push                  # 自动跑 check.sh，失败阻断
git push --no-verify      # 临时绕过
```

钩子跑完整六层约 **1.7 秒**，失败时直接打印失败层，不用翻日志。

---

## 10. 数据契约（不是脚本，但工具依赖）

| 文件 | 作用 |
|---|---|
| `RESEARCH-OUTLINE.md` | 节点树；`assemble.py stats` 解析它得出所有口径数字 |
| `evidence/claims.json` | 主张台账（23 条）；`check_claims.py` 的输入 |
| `evidence/claims.schema.json` | 台账字段契约（含 `reproduce` 扩展） |
| `.markdownlint.yaml` | 第 1 层的规则集（15 条配置，关闭 13 条） |
| `.npmrc` | 项目内 npm 缓存放 `.npm-cache`，绕开沙箱对 `~/.npm` 的限制 |

---

## 11. 工具之间的调用关系

```text
hooks/pre-push ──> check.sh ──┬─> markdownlint-cli2
                              ├─> check_headings.py
                              ├─> check_links.py [--strict]
                              ├─> check_anchors.py
                              ├─> check_claims.py ──> evidence/claims.json
                              └─> assemble.py full

assemble.py epub/html/pdf ──> render_mermaid.py ──> node_modules/.bin/mmdc
                                                      └─> 系统 Chrome

assemble.py publish ──> site / epub / pdf-ready / split / markmap / html / pdf
gen_appendices.py ──> 附录 B / 附录 D
```

---

## 12. 典型工作流

```bash
# 改一章内容
vim topics/11-法律合规与知识产权/README.md

# 1. 门禁（1.7s）
bash check.sh

# 2. 重新装配受影响产物
python3 assemble.py split
python3 assemble.py pdf-ready reports/研究报告-pdf-ready.md
python3 gen_appendices.py --check     # 附录是否需要重生成

# 3. 发布前全量构建（7 类产物）
python3 assemble.py publish

# 4. 提交（pre-push 会再跑一次门禁）
git add -A && git commit -m "..." && git push
```

## 13. 依赖

| 依赖 | 用途 | 缺失时 |
|---|---|---|
| Python 3.9+ | 全部脚本 | 无法运行 |
| pandoc | ePub / HTML / pdf-ready | 跳过或报错 |
| mermaid-cli（`node_modules/.bin/mmdc`） | 图表渲染 | 图保留为源码块并告警 |
| Chrome / Chromium | PDF（无 TeX 时） | PDF 不可生成 |
| xelatex（可选） | 矢量 PDF 排版 | 回退 Chrome |
| mdbook | 站点 | 站点源码生成但不构建 |
| markdownlint-cli2 | 第 1 层 | 该层 FAIL（明确提示安装） |
