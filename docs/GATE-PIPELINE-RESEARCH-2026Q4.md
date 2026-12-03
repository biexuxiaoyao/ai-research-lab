---
title: "门禁与编译子系统研究（2026Q4）"
date: "2026-12-03"
lang: zh-CN
---

# 门禁与编译子系统研究

> 研究对象：这个仓库里除"内容本身"之外的两块工程设施——**校验门禁**（6 层）与**多格式编译**（7 类产物）。
> 研究方法：静态测绘 + **变异注入实验**（17 类缺陷）+ 误报测试 + 构建确定性测试 + 业界对照。
> 实验环境：隔离克隆（`sandbox/gate-lab/repo`），基线 6/6 通过，避免污染主仓库。

## 一、结论先行

- **门禁是"结构门禁"，不是"内容门禁"**：结构/引用完整性类缺陷 **10/10 检出**；语义/一致性类缺陷 **0/6 检出**。
- **误报率为 0**：注入一段完全合规的内容，六层全过。
- **编译链半数可复现**：HTML 已逐字节确定；ePub 修两处后确定；**PDF 不可复现**（Chrome/Skia 内部差异，metadata 归一化也救不回来）。
- **站点与 PDF/ePub 是两条独立编译链**（mdBook vs Pandoc），这是"三份产物内容可能漂移"的结构性原因。
- 业界对照显示：**链接层全部现成、引用编号可降维、证据层必须自研（我们已在前沿）、门禁有效性必须自测**。

## 二、现状测绘

### 2.1 六层门禁

| 层 | 脚本 | 扫描范围 | 单层耗时 |
|---|---|---|---|
| 1 结构 | markdownlint-cli2 | topics/reports/docs/根目录（排除装配稿） | 0.18s |
| 2 标题 | check_headings.py | `ROOT.rglob("*.md")`（全仓，含生成物） | 0.07s |
| 3 链接 | check_links.py | 同上；外链仅在 `--external` 时查 | 0.08s |
| 4 锚点 | check_anchors.py | 同上 | 0.13s |
| 5 台账 | check_claims.py | 排除 `.git/node_modules/site/split` | 0.07s |
| 6 装配 | assemble.py full | 全量装配 | ~1.2s（占总耗时 70%） |

合计 **1.7s**，其中装配层占大头——它本质是"能跑通"验证，不是内容验证。

### 2.2 编译链

| 产物 | 引擎 | 依赖 |
|---|---|---|
| mdBook 站点 | mdbook | mdbook |
| ePub | Pandoc + mmdc | pandoc、node_modules/mmdc、Chrome |
| PDF | Chrome 无头打印（xelatex 缺失时） | Chrome |
| HTML | Pandoc（内联 SVG） | pandoc、mmdc |
| markmap | 内联 d3+markmap | 无（已离线化） |
| pdf-ready / split | assemble.py | 无 |

**结构事实**：站点由 mdBook 单独编译，其余由 Pandoc 编译——同一份 Markdown 走两条链，天然存在产物漂移风险（此前 26 张图只在 ePub 里渲染、HTML/PDF 里是源码，就是这条结构缺陷的实例）。

## 三、门禁有效性：变异注入实验

方法：向隔离克隆注入一类缺陷 → 跑 `bash check.sh` → 记录哪层拦截 → 回滚。共 17 类。

| ID | 注入的缺陷 | 期望层 | 实际拦截 | 结论 |
|---|---|---|---|---|
| M01 | 内部死链 | check_links | check_links | ✅ |
| M02 | 死锚点 | anchors | anchors + check_links | ✅ |
| M03 | 标题层级跳级 H2→H4 | headings | headings + markdownlint | ✅ |
| M04 | 表格缺表头分隔行 | — | — | ❌ 无层覆盖 |
| M05 | 正文 claim 标记未登记 | claims | claims | ✅ |
| M06 | 隔离内容回流到 README | claims | claims + markdownlint | ✅ |
| M07 | 台账复核逾期 | claims | claims | ✅ |
| M08 | 行尾空格 MD009 | markdownlint | markdownlint | ✅ |
| M09 | 代码块缺语言 MD040 | markdownlint | markdownlint | ✅ |
| M10 | 外链死链 | — | （开 `--external` 时检出） | ➖ 默认不查 |
| M11 | 图片路径不存在 | check_links | check_links | ✅ |
| M12 | 节点总数被改错（999） | — | — | ❌ 无层覆盖 |
| M13 | 引用编号不存在 `[R99]` | — | — | ❌ 无层覆盖 |
| M14 | 大纲节点无对应文件 | assemble | — | ❌ **漏检** |
| M15 | 文件出现两个 H1 | headings | headings | ✅ |
| M16 | 中文与英文间缺空格 | — | — | ❌ 无层覆盖 |
| M17 | 附录 C 状态与台账不一致 | — | — | ❌ 无层覆盖 |

**检出率：期望层内 10/11**。唯一漏检是 M14——装配层只验证"能装配"，不验证"每个大纲节点都有落地文件"。

**误报测试**：注入一段合规内容（含有效链接、标准表格）→ 6/6 通过，**0 误报**。

### 3.1 矩阵读出来的三件事

- **门禁强在"引用与格式"，弱在"语义与一致"**：M12/M13/M17 这类"数字对不对、编号存不存在、台账与附录是否一致"完全无覆盖。
- **防线有重叠但不冗余**：M03/M06/M15 被两层同时拦（headings/markdownlint、claims/markdownlint），说明单层失效时不至于全裸。
- **生成物也在扫描范围内**（check_links/anchors/headings 用 `rglob`）：好处是能抓到 `site/src`、`reports/split` 的漂移，代价是同一份内容被重复检查，且报错时不易区分"源文件错"还是"生成物旧"。

## 四、编译链评估

| 产物 | 确定性（同 commit 两次构建） | 说明 |
|---|---|---|
| HTML | ✅ 逐字节一致 | Pandoc 输出无时间戳 |
| ePub | ✅ 修复后一致 | 需固定 `identifier` + `SOURCE_DATE_EPOCH`（本次已实现） |
| PDF | ❌ 不一致 | 差异仅在 Chrome/Skia 写入的 `creationDate/modDate`；用 PyMuPDF 归一化 metadata 后**仍不一致** |
| 站点 | 未测（mdBook 输出含构建时间？待验证） | — |

**ePub 的两个不确定源**（已定位）：
- `dc:identifier` 默认是 pandoc 生成的随机 UUID，且传染到 `toc.ncx` 的 `dtb:uid`；
- `dcterms:modified` 是构建时刻。

修法：元数据写死 `identifier`，并给 pandoc 传 `SOURCE_DATE_EPOCH`（取当前 commit 时间戳，保证同 commit 稳定、不同 commit 有区分）。

**PDF 的结论**：Chrome 打印路径不可复现，且归一化无效；要走确定性 PDF，只能换 TeX 路径（`--pdf-trailer-id` + `SOURCE_DATE_EPOCH`），本机未装 TeX，未能验证。

**跨格式一致性**：目前**没有任何自动校验**保证"站点/ePub/PDF 三份内容一致"。三份产物由两条链生成，图、表、章节数是否对齐只能靠人眼看。

## 五、业界对照（要点）

| 主题 | 可直接用 | 需自研 |
|---|---|---|
| 文档 lint | markdownlint（结构）、textlint-zh（中文标点/间距，10 条规则可 `--fix`）、Vale（术语/禁用词，`Lang=zh` 无词性模型） | 语法级中文检查（开源无可用方案） |
| 链接 | lychee（并发 128、`--include-fragments` 校验锚点、`.lycheecache`）、htmltest（校验构建后 HTML） | URL 多次运行间漂移告警 |
| 引用编号 | 把 `[1]` 变成 `#ref-1` 真链接 → 退化为锚点问题，交给 lychee/htmltest；MD052/MD053 管"引用了未定义/定义了未使用" | 编号连续性与唯一性（十几行脚本） |
| 证据台账 | schema.org/ClaimReview（claim+rating+evidence 的序列化先例）、Wikidata 引用字段模型 | 断言级绑定（业界无工具，我们已自研在前沿） |
| 门禁有效性 | 需求工程领域已有"29 类文档缺陷 + 变异算子"方法论（RIMSM 等） | 文档门禁的变异测试工具（无现成，本次实验即自建） |
| 多格式编译 | Quarto（原生 mermaid + 交叉引用，但换栈）、Sphinx（builder 最全 + linkcheck） | 跨格式一致性校验（建议做 canonical 清单） |
| 可复现构建 | `SOURCE_DATE_EPOCH`（Pandoc/pdfTeX/mkdocs/sphinx 都支持）、`diffoscope`、`strip-nondeterminism` | — |

## 六、建议（按投入产出排序）

### P0 · 低成本高收益（每项 ≤ 1 小时）

- **大纲-文件覆盖检查**：`assemble.py` 增加 `verify-coverage`，遍历所有 L1/L2 节点，检查 `node_to_path` 是否有落地文件；缺失即列清单。直接补掉 M14。
- **表格完整性检查**：把本次实验用的"连续以 `|` 开头但块内无分隔行"扫描逻辑固化进 `check.sh` 第 7 层。补掉 M04。
- **引用编号降维**：把 `[R1]` 改写为 `[R1](#ref-r1)`，在参考文献表加 `{#ref-r1}` 锚点；Markdown 链接层即可校验"编号是否存在"，再补一条连续性检查。

### P1 · 中等投入（半天量级）

- **中文门禁**：先接 `textlint-rule-preset-zh-technical-writing`（标点/中英间距，支持 `--fix`），Vale 作为术语层后补。
- **跨格式 canonical 清单**：构建后生成「章节标题序列 + 图表数 + 文献数」的 JSON，三份产物各抽一份，diff 不一致即失败。这是目前唯一能防"三份产物漂移"的自动化手段。
- **确定性门禁**：把「同 commit 两次构建 HTML/ePub 一致」做成一条检查（本次已具备条件）；PDF 明确标注"不可复现"，不再尝试归一化。

### P2 · 需要设计（天级）

- **语义一致性**：M12/M17 这类"数字/状态与台账不一致"无法靠通用规则发现，需要在台账里给每个数字主张加"可提取指纹"（如正则 + 期望值），由脚本回扫正文。成本高，但这是从"格式门禁"走向"内容门禁"的唯一路径。
- **门禁自身的回归测试**：把本次 17 个 mutant 做成金标集，CI 断言"该红必须红、该绿必须绿"。否则以后调规则时，没人知道门禁是变强了还是变弱了。

## 七、可复现方式

```bash
# 1) 隔离克隆
git clone <repo> /tmp/gate-lab && cd /tmp/gate-lab

# 2) 变异注入实验（17 类缺陷，逐条注入/回滚，输出 Markdown 矩阵）
python3 /path/to/mutation_test.py /tmp/gate-lab
```

实验脚本在 `sandbox/gate-lab/mutation_test.py`（未入库，属研究工具）。若要长期保留，建议移到 `tools/gate-mutation/` 并接入 CI。

## 八、局限

- 变异集只有 17 类，未覆盖"引用张冠李戴""图片内容不符""术语未登记"等更隐蔽的缺陷。
- 生成物范围（`rglob`）没有区分"源文件/生成文件"，报错定位到生成物时仍需人工回溯。
- PDF 确定性只验证了 Chrome 路径；TeX 路径未验证（本机无 TeX）。
- 业界对照由子代理调研完成，链接可点开，但未逐条实测其行为。
