# 构建与门禁：现状与实测报告

> 日期：2026-12-04  
> 用途：供外部模型复核。文中数字均为本机实测；设计意图与实测结果已分开标注。  
> 复现方式见文末。

---

## 0. 一句话

一套把长文档当软件构建的流水线：**源 Markdown → 门禁 → manifest → 7 类产物**；其中结构类缺陷可被门禁拦截（实测 10/10），语义类缺陷无法拦截（实测 0/6），构建可复现性在 HTML/ePub 成立、PDF 不成立。

---

## 1. 系统概览

分两层，以配置与 manifest 为界：

```text
项目层 ai-research-lab/                 工具链层 mdtool（独立包）
├─ mdtool.toml     配置                 ├─ checks/  四类检查
├─ assemble.py     大纲适配 + 站点/导图   ├─ render   mermaid → PNG/SVG
├─ topics/ reports/ 正文与产物           └─ build    pdf-ready/split/epub/html/pdf/markmap/publish
└─ check.sh        门禁薄壳
```

边界判据：**工具链里不出现任何项目专有名词**。项目差异全部声明在 `mdtool.toml`。

### 构建输入契约（manifest）

项目侧执行 `python3 assemble.py manifest` 输出 JSON：

| 字段 | 内容 | 消费方 |
|---|---|---|
| `sections` | 全书装配顺序（51 项） | pdf-ready / ePub / HTML / PDF |
| `parts` | 按章分卷（18 项，含 id/name/files） | split |
| `tree` | 层级树（18 个顶层节点） | 思维导图 |
| `title` / `author` / `lang` | 元数据 | 全部产物 |

工具链不认识大纲编号，只消费这份 JSON。

---

## 2. 编译能力清单

| # | 产物 | 引擎 | 关键处理 | 实测规模 |
|---|---|---|---|---|
| 1 | mdBook 站点 | mdbook 0.5.4 | SUMMARY + 主题 + 搜索 | 55 个 HTML 页 |
| 2 | 单文件 HTML | pandoc 3.9 | mermaid → SVG 内联（data URI） | 5.5 MB / 26 个内联 SVG |
| 3 | PDF | Chrome 158 无头 | 由 HTML 打印 | 313 页 / 9.3 MB / 5,133 个矢量绘图对象 |
| 4 | ePub | pandoc | mermaid → PNG(2×)；固定 identifier | 3.0 MB / 25 张图 |
| 5 | 分卷 Markdown | mdtool | 按 `parts` 切分 + 相对链接改写 | 18 个文件 |
| 6 | PDF 转换源 | mdtool | 剥 HTML 注释 + YAML + 分页符 | 9,118 行 |
| 7 | 思维导图 | d3 + markmap（内联） | 离线单文件 | 1.1 MB / 633 节点 |
| — | manifest JSON | 项目适配器 | 机器可读目录 | 51 sections / 18 parts |
| — | 全量装配 markdown | 项目适配器 | 单文件 + 锚点目录 | 9,007 行 |

**质量属性**：

| 属性 | 站点 | HTML | PDF | ePub |
|---|---|---|---|---|
| 中文字体 | 系统字体 | 系统字体 | 系统字体（无需 TeX） | 阅读器字体（未嵌入） |
| 图表 | mermaid.js 运行时渲染 | 矢量 SVG | 矢量 | **位图 PNG** |
| 目录 | 侧栏 + 搜索 | 锚点 TOC | 可点目录 | nav.xhtml |
| 可复现 | 未测 | ✅ 逐字节 | ❌ | ✅（修复后） |

---

## 3. 实测数据

### 3.1 规模

- 源：164 个 Markdown；成书源 9,118 行（pdf-ready）、9,007 行（full 装配）
- 结构：18 章 / 25 张 mermaid 图 / 106 条参考文献 / 23 条主张台账
- 产物：见上表

### 3.2 性能

| 环节 | 耗时 |
|---|---|
| 六层门禁（全部） | **2.1 s**（含装配验证约 1.2 s） |
| 单层检查 | 0.07–0.18 s |
| 全量发布（7 类产物） | 约 3–5 分钟（受图表渲染与 Chrome 打印影响） |

### 3.3 可复现性

同一 commit，连续构建两次，比较产物哈希：

| 产物 | 结果 | 差异来源 / 处置 |
|---|---|---|
| HTML | ✅ 哈希一致 | 无时间戳 |
| ePub | ✅ 一致（修复后） | 原本差在随机 `dc:identifier` 与 `dcterms:modified`；改为固定 identifier + `SOURCE_DATE_EPOCH`（取 git commit 时间） |
| PDF | ❌ 不一致 | Chrome/Skia 写入 `creationDate`/`modDate`；用 PyMuPDF 归一化 metadata 后**仍不一致**，未解决 |

---

## 4. 质量门禁

### 4.1 六层

| 层 | 检查 | 实现 |
|---|---|---|
| 1 | 结构 lint | markdownlint-cli2（默认规则全开，配置关闭 13 条） |
| 2 | 标题层级 | 首标题 H1/H2、≤1 个 H1、不跳级 |
| 3 | 链接与图片 | 内部链接；`--external` 追加外链抽查 |
| 4 | 跨文档锚点 | `文件.md#标题` 是否存在 |
| 5 | 主张台账 | 字段/状态/标记一致/隔离回流/复核逾期（逾期即阻断） |
| 6 | 装配验证 | 项目命令（`assemble.py full`）可跑通 |

接口约定：**退出码是唯一接口**；`pre-push` 钩子据此阻断推送。

### 4.2 注入实验（门禁有效性）

在隔离克隆中逐条注入缺陷 → 跑门禁 → 记录拦截层 → 回滚，共 17 类。

| ID | 注入缺陷 | 拦截层 | 结论 |
|---|---|---|---|
| M01 | 内部死链 | check_links | ✅ |
| M02 | 死锚点 | anchors + links | ✅ |
| M03 | 标题跳级 H2→H4 | headings + lint | ✅ |
| M04 | 表格缺分隔行 | — | ❌ 无覆盖 |
| M05 | claim 标记未登记 | claims | ✅ |
| M06 | 隔离内容回流 | claims + lint | ✅ |
| M07 | 台账复核逾期 | claims | ✅ |
| M08 | 行尾空格 | lint | ✅ |
| M09 | 代码块缺语言 | lint | ✅ |
| M10 | 外链死链 | 仅 `--external` | ➖ 默认不查 |
| M11 | 图片路径不存在 | check_links | ✅ |
| M12 | 节点总数写错 | — | ❌ 无覆盖 |
| M13 | 引用编号不存在 | — | ❌ 无覆盖 |
| M14 | 大纲节点无落地文件 | — | ❌ **漏检** |
| M15 | 两个 H1 | headings | ✅ |
| M16 | 中英文间缺空格 | — | ❌ 无覆盖 |
| M17 | 附录状态与台账不一致 | — | ❌ 无覆盖 |

- 期望层内检出：**10/11**
- 结构/引用类：**10/10**；语义/一致性类：**0/6**
- 误报测试：注入合规内容 → 六层全过，**0 误报**

### 4.3 实验中发现的工具缺陷（已修）

| 缺陷 | 表现 | 根因 |
|---|---|---|
| 外链误报 | cursor.com 等返回 000 被判死链 | 探测器 UA 为 `link-check`，被站点拒绝 |
| URL 截断 | `…1202(b)-theory.pdf` 被截成不存在的地址 | 提取正则遇到 `)` 提前结束 |
| 并发误报 | 慢站在 8 并发下偶发 0 | 无重试 |
| 生成器写死分支 | 站点「Suggest an edit」全 404 | `edit-url-template` 写死 `/main/`，实际分支 master |

---

## 5. 研究结论

1. **门禁是"结构门禁"，不是"内容门禁"**：能证明"引用存在"，不能证明"数字正确"。
2. **两条独立编译链是产物漂移的结构性原因**：站点走 mdBook、其余走 Pandoc，同一份源有两条实现路径。此前 25 张图只在 ePub 渲染、HTML/PDF 里是源码，即此结构的必然结果。
3. **可复现性可以逐格式达成，但 PDF 是例外**：HTML/ePub 靠固定元数据与时间戳即可；PDF 受打印引擎内部状态影响。
4. **门禁的有效性必须被测量**：17 类注入暴露出 6 类语义缺口与 1 类装配缺口，这些在"有门禁"的自我感觉里不可见。
5. **图表必须在构建期渲染**：e-reader 与打印引擎不执行 JS，mermaid 源码对读者等于乱码。

---

## 6. 已知缺陷（据实列出）

1. 语义层零覆盖（数字/编号/状态一致性）。
2. 装配层只验证"能跑"，不验证"覆盖"（M14）。
3. 生成物与源文件在同一扫描范围（`rglob`），报错难定位源头。
4. 中文写作规范零覆盖（未接 textlint/Vale）。
5. PDF 不可复现，且已放弃归一化修复。
6. ePub 未嵌入 CJK 字体，图表为位图。
7. 工具链仅在本项目验证过，**可复用性未经第二项目检验**。
8. `assemble.py` 中仍留有旧构建函数（已不被 publish 调用），存在实现分叉风险。
9. 外链巡检需手动触发（`--external`），未纳入常规门禁。
10. 验证样本小：17 个 mutant、单机、单作者。

---

## 7. 请复核者回答的问题

1. 17 类注入的 mutant 集是否足以支撑"结构强、语义弱"的结论？合理的文档 mutant 集应如何构造？
2. "两条编译链"是否必须合并（如换 Quarto）？还是用 canonical 清单做产物比对更划算？
3. 语义一致性（数字/编号/状态）是否有比"结构化台账 + 回扫"更轻的方案？
4. PDF 不可复现是否值得投入（换 TeX/typst）？在文档场景，可复现的实际价值有多大？
5. 门禁层次划分（lint/标题/链接/锚点/台账/装配）是否合理？有无更优切法？
6. 把生成物纳入扫描范围，是收益更大还是噪音更大？
7. 主张台账的维护成本是否会随规模失控？有无自动化摊销手段？
8. 若只能保留三层门禁，应保留哪三层？

---

## 8. 复现

```bash
# 门禁（2.1s）
bash check.sh

# 注入实验（隔离克隆，17 类缺陷）
git clone <repo> /tmp/gate-lab && python3 mutation_test.py /tmp/gate-lab

# 构建
PYTHONPATH=~/Projects/active/python/md-toolkit \
  python3 -m mdtool --root . build publish

# 可复现性校验
python3 -m mdtool --root . build html --output /tmp/a.html   # 跑两次比对 sha256
python3 -m mdtool --root . build epub --output /tmp/a.epub   # 同上
```

> 注：PDF 两次构建哈希不同属预期结果（见 §3.3）。
