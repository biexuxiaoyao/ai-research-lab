---
title: "Markdown 规约与发布管线检查（2026-12）"
date: "2026-12-03"
lang: zh-CN
---

# Markdown 规约与发布管线检查

> 检查对象不是正文内容，而是"内容之外的约束"：死链、lint、ePub / PDF / 站点 / 思维导图转换。
> 方法：逐项实际运行，不依赖文档描述。结论分「已修」与「未修（附建议）」两类。

## 一、结论速览

| 环节 | 结论 |
|---|---|
| 死链 | **内部链接有检查、外链原本完全没有** —— 已补 `--external`；复核后 291 个唯一外链，**正文 0 死链**，4 条失效全在 audit 记录（已标注） |
| Lint | **第 1 层门禁实际不执行**：工具未安装 + npm 代理不通 + 15 条规则关了 13 条 |
| ePub | 标题与日期元数据是错的（已修）；图表已预渲染成 PNG 嵌入（25 张，ePub 3.0 MB） |
| PDF | 已补 Chrome 无头兜底；mermaid 改渲染 SVG 后图也是矢量，实测 321 页 / 5109 个矢量对象 |
| 站点 | 编辑链接曾全 404（已修）；HTML 内部锚点 412 条全部有效 |
| 思维导图 | 节点数口径与 stats 对齐；**已内联为离线单文件**（1.1 MB，断网可渲染 650 节点） |

## 二、死链检查

### 现状与问题

1. `check_links.py` 的 `extract_links()` 里有这一行：`if target.startswith(("http://", "https://", "mailto:", "#")): … continue` —— **外部 URL 被直接跳过**。也就是说，此前所有"链接检查通过"只代表内部链接通过，外链从未被验证。
2. CI 里跑的是 `check_links.py --strict`，同样不含外链。

### 已修

- 新增 `--external` 模式：收集全部外链（去重），用 `curl` 8 并发探测，超时 10s；`401/403/418/429/999` 视为"被反爬拦截"**不算死链**，`404/410/5xx/连接失败` 算死链；`--strict` 下发现死链退出码非零。
- `check.sh` 增加第 7 个可选层：`bash check.sh external`（默认不在 `all` 里跑，避免 CI 依赖外网）。

### 实测结果（2026-12-03 复核后）

初测报 12 条失效，逐条复核后发现**大部分是探测器自身的误报**，真死链只有 4 条，且**全部在 `audit/` 记录里，正文为零**：

| 状态 | URL | 位置 | 处置 |
|---|---|---|---|
| 410 | `claudemarketplaces.com/mcp/goklab/guardvibe` | `audit/2026Q4/03` | 就地标注失效 |
| 404 | `dev.to/...79330-servers...` | `audit/2026Q4/05` | 就地标注失效 |
| 567 | `m.hexun.com/bank/2026-04-14/223984944.html` | `audit/2026Q4/03` | 就地标注失效 |
| 404 | `it-cisq.org/the-cost-of-poor-quality-software-in-the-us-a-2020-report/` | `audit/2026Q4/03` | 就地标注失效 |

### 探测器本身的三个缺陷（已修）

1. **UA 太"机器人"**：原先用 `Mozilla/5.0 (link-check)`，cursor.com、linuxfoundation.org 等站点直接返回 000/空响应，被误判为死链。改用完整 Chrome UA + Accept 头后即 200。
2. **URL 里的括号被截断**：提取正则 `\(([^)]+)\)` 遇到 `…1202(b)-theory.pdf` 会在第一个 `)` 处截断，产生一个不存在的 URL。已改为允许一层嵌套括号；同时把该 PDF 的 Markdown 写法改成百分号编码 `%28b%29`，避免其他工具踩同一坑。这一条对应"误报的 6 条"。
3. **并发下的瞬时失败**：8 并发时慢站偶尔返回 0。已加重试一次，并把 402（付费墙）并入"不算死链"的状态码集合。

### 正文侧的修复

| 文件 | 处置 |
|---|---|
| `references/markdown-engineering-tools.md` | Zenzic 旧仓库 404 → 改用 PyPI 页；`sem` 由 `tom-doerr/sem_cli` → `Ataraxy-Labs/sem`（均实测 200） |
| `topics/15-…/153-评估基础设施.md` | 删除失效的 youngju.dev 引用（同句另有 2 个来源） |
| `topics/15-…/154-成本管理与优化.md` | 删除失效的 usagebox 引用（同句另有 4 个来源） |

## 三、Lint（markdownlint）

### 根因：npm 代理指向一个不存在的端口

`~/.npmrc` 里有 `proxy=http://127.0.0.1:6696` 与同值的 `https-proxy`，但 **6696 端口没有服务**；真实代理在本机 7890（macOS 系统代理也是它）。这导致所有 npm/npx 操作 `ECONNREFUSED`，进而 markdownlint、markmap-cli 都装不上。

处置（2026-12-03）：
1. 备份后删除 `~/.npmrc` 的 `proxy` / `https-proxy` 两行（直连 npmmirror 实测 0.17s，npmjs 2.8s，均可用）；
2. 全局安装 `markdownlint-cli2@0.18.1`；
3. 项目内新增 `.npmrc`（`cache=.npm-cache`）让 npx 不写 `~/.npm`（沙箱只允许写工作区），`.npm-cache/` 已加入 `.gitignore`。

### 一处需要更正我上一版的说法

上一版写「15 条配置里 13 条 `false`，只有 MD046/MD048/MD028 生效」——**这是错的**。markdownlint 默认启用全部规则，`.markdownlint.yaml` 只是关掉了 13 条，所以实际生效的是「全部默认规则 − 13 条」。装上工具后立刻暴露了 **703 处违规**，其中 642 处在生成产物里。

### 处置结果

| 违规 | 数量 | 处置 |
|---|---|---|
| MD003 标题风格 | 642（pdf-ready）+ 32（split） | 生成产物，lint 范围排除 |
| MD012 连续空行 | 22 | 生成器改为结尾单换行；手写文件直接修 |
| MD040 围栏无语言 | 4 | 补 `text` |
| MD058 表格空行 / MD056 列数 / MD047 末尾换行 | 4 | 逐处修 |

同时修了 `check.sh` 的排除语法：原来写 `#reports/研究报告-pdf-ready.md`（cli2 在命令行不认），改为 `!reports/研究报告-pdf-ready.md`，并补排 `研究报告-epub.md`。

现在 `bash check.sh lint` → **PASS**；`bash check.sh` 六层全绿。

## 四、ePub 转换

### 已修（真 bug）

| 问题 | 现象 | 修复 |
|---|---|---|
| 书名错误 | `EPUB/content.opf` 的 `<dc:title>` = **「结论与展望」** | `assemble_epub()` 逐文件拼接时把每章的 YAML front matter 也写进去了，pandoc 取最后一块 → 拼接时剥离各章 front matter |
| 日期写死 | `dc:date` = `2026-06-18` | 改为构建当日 |

复验：`dc:title` = 「AI 驱动软件工程范式变革」，`dc:date` = `2026-12-03`。

### 已修：图表在 ePub 里不再是源码

原状：26 张 mermaid 图在 ePub 里是 `<pre class="mermaid"><code>flowchart LR …` 源码文本，图片资源 0 个。

新增图表预渲染（原 `render_mermaid.py`，现为 `mdtool render`）：提取 ```mermaid 块 → 用 mermaid-cli（mmdc）+ 系统 Chrome 渲染 2 倍 PNG → 替换成图片引用。集成进 `assemble_epub()`，pandoc 加 `--resource-path` 使相对图片路径可解析。

渲染过程中发现 3 类"能在 mdBook 里显示、但 mermaid-cli 拒绝"的写法，脚本按最小改动顺序自动清洗：

| 写法 | 报错 | 清洗 |
|---|---|---|
| 节点文本里的裸双引号 `…成为"活文档"` | Parse error，`"` 被当成字符串边界 | 换成单引号 |
| mindmap 里的 `[[双向链接]]` | `[[` 被当成节点形状语法 | 换成全角 `［…］` |
| mindmap 里的 `<br/>` | mindmap 不支持 HTML 换行 | 换成空格 |

结果：**25 张唯一图全部渲染成功**（2 张需语法清洗），ePub 从 566 KB 增至 **3.0 MB**，`unzip -l` 可见 25 个 PNG。
未渲染的图会保留源码块并在结尾报告行号，不静默丢弃。

### 仍未修

1. **无嵌入字体**：CJK 依赖阅读器自带字体，Kindle 上可能字形不一致。可接受，但应在 README 说明。
2. 结构本身健康：258 个 xhtml，`nav.xhtml` 的 553 条链接目标全部存在，`mimetype` 为首项。

## 五、PDF 转换

| 发现 | 证据 |
|---|---|
| **链路原本是断的** | `env-check` 显示 `xelatex ❌ 未安装`；`assemble.py` 也没有 `pdf` 子命令，只有 `pdf-ready` 与一段手工 pandoc 命令 |
| 新增兜底 | `mdtool build pdf`：有 xelatex 走 pandoc，没有则用 Chrome/Chromium 无头打印 HTML |
| 新增 `html` 模式 | `mdtool build html`：先把 mermaid 渲染成 **SVG**，再 pandoc 内联为 data URI，产出单文件 HTML |
| 矢量校验 | PDF 321 页 / 10.6 MB：全文 `flowchart` 出现 **0** 次（图不再以源码形式出现），含 **5109 个矢量绘图对象**；文本本身一直是矢量（Chrome 打印不是位图） |

> 更正上一版说法：Chrome 打印的 PDF **文字一直是矢量**，之前的问题不是"位图化"，而是**图没有渲染**——HTML/PDF 链路里 mermaid 仍是源码块。现在改走 SVG 后，图也是矢量的。

顺带修了两处表格损坏（缺表头分隔行会被 Markdown 当普通段落）：
- `topics/07-CICD与DevOps/README.md`：表格分隔行被一段来源引用从中间截断，引文已移到表后；
- `topics/13-Markdown工程化/README.md`：「核心发现」的 10 行表缺表头与分隔行，已补。

## 六、站点与思维导图

| 项 | 状态 |
|---|---|
| 编辑链接 404 | 已修：站点生成原本写死 `/edit/main/`，改为读取当前分支（现由 `mdtool build site` 承担） |
| HTML 内部锚点 | 412 条 `href="#…"` 全部命中 1067 个 id，**0 失效** |
| markmap 节点数 | 原先显示 624（按标题去重），与 `stats` 的 632 不一致 → 现在同时显示「632（去重标题 624）」 |
| markmap 离线可用性 | **已修**：d3 / markmap-view / markmap-lib 三个 bundle 落地到 `assets/markmap/` 并由生成器内联，产物单文件自包含（1.1 MB，0 个外链 `<script src>`） |

离线验证（puppeteer，`setOfflineMode(true)`，页面加载后 2.5s）：

```text
{"nodes":650,"links":649,"countText":"632 个研究节点（去重标题 624）","svgChildren":2}
errors: []
```

即：断网状态下仍能渲染 650 个节点、649 条连线，零 JS 错误、零失败请求。若 `assets/markmap/` 缺失，生成器回退到 CDN 并在页面里保留原行为。

## 七、本轮改动清单

| 文件 | 改动 |
|---|---|
| `check_links.py` | 新增 `--external` 外链抽查（curl 并发 + 反爬白名单） |
| `check.sh` | 新增 `external` 层（可选） |
| `assemble.py` | `epub` 修标题/日期；新增 `pdf` 模式（xelatex → Chrome 兜底）；`site` 按实际分支生成编辑链接；markmap 节点数口径对齐 `stats` |
| `.gitignore` | 忽略生成的 `*.pdf` 与 `.npm-cache/` |
| `.npmrc`（新增） | 项目内 npm 缓存放 `.npm-cache`，避免沙箱拦 `~/.npm` |
| `gen_appendices.py` | 输出结尾统一为单个换行（消除 MD012） |
| `CLAUDE.md` / `README.md` | 补 `pdf`、`external` 命令与 PDF 产物说明 |

## 八、仍然开着的口子

1. ~~外链死链 12 条未修~~ → 已处理：正文 0 条，audit 4 条就地标注。
2. markdownlint 规则仍是大面积关闭，且本机装不上。
3. ePub 已渲染图表；仍未内嵌 CJK 字体。
4. PDF 走 Chrome 打印 + SVG 图，已是矢量；TeX 只在需要 LaTeX 级排版（交叉引用、公式、脚注）时才必要。
5. 思维导图已离线化（`assets/markmap/` 约 1 MB 随仓库分发）。

## 九、发布流水线与推送门禁（2026-12-03 补）

| 项 | 状态 |
|---|---|
| `mdtool build publish` | 由 5 步扩到 **7 步**：site / ePub / pdf-ready / split / markmap / **自包含 HTML** / **PDF**；实测 7 个产出 |
| 推送门禁 | 新增版本化钩子 `hooks/pre-push` + `hooks/install.sh`（`core.hooksPath=hooks`），推送前跑 `bash check.sh`，失败阻断 |
| 耗时 | 六层门禁 **1.7s**，对 push 无感 |
| 实测 | 故意引入一条死链 → 钩子 exit 1 并打印失败项；修复后 exit 0；`SKIP_CHECKS=1` 与 `git push --no-verify` 均可绕过 |

> 未做：GitHub Actions 侧的质量门禁。需要 `workflow` scope 的 token，而当前 gh token 只有 `repo`/`gist`/`read:org`，`.github/workflows/deploy.yml` 的改动仍无法推送。
