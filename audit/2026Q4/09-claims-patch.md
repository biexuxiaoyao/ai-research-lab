---
title: "claims.json 修订建议（patch，不改原文件）"
date: "2026-12-02"
lang: zh-CN
owner: "lead"
---

# `evidence/claims.json` 修订建议

> 本文件只给建议，不修改 `evidence/claims.json`。修订应在同一次变更中同步正文标记与台账，然后跑 `python3 check_claims.py`。

## 1. 状态改判（2 条）

### CLM-META-001 — `verified` → `partial`

```jsonc
{
  "claim_id": "CLM-META-001",
  "claim_type": "fact",
  "status": "partial",              // was: verified
  "statement": "研究大纲的可枚举节点数在 586–632 之间，取决于枚举规则；文件内统计表自报 591（18/118/357/98），与逐级实测（L2 115 / L3 435 / L4 64）不一致。",
  "as_of": "2026-12-02",
  "scope": "节点定义尚未文档化，任何单一数字都不可复现，不宜对外引用完成率。",
  "evidence": {
    "reproduce": "python3 - <<'PY' …（见 audit/2026Q4/01-baseline.md §1c 的三口径脚本）",
    "counts": { "table_claimed": 591, "node_lines": 632, "symbol_occurrences": 644 }
  }
}
```

### CLM-META-002 — `verified` → `partial`

```jsonc
{
  "claim_id": "CLM-META-002",
  "claim_type": "fact",
  "status": "partial",              // was: verified
  "statement": "附录 B 索引登记 37 张图表，但源文件 topics/** 只有 26 个 mermaid 代码块（reports/** 为 27 个），索引比源码多 11 张。",
  "as_of": "2026-12-02",
  "evidence": { "reproduce": "grep -rc '^```mermaid' topics/ --include='*.md' | awk -F: '{s+=$2} END{print s}'" }
}
```

## 2. 新增 claim（建议隔离，`quarantined`）

| claim_id | 类型 | statement | 依据 |
|---|---|---|---|
| `CLM-REF-001` | fact | 附录 D 的 R1 记为「GitHub Octoverse (2025)：AI 生成项目同比增长 206%」；Octoverse 原文的 +206% 指 Shell 脚本使用量。 | `audit/2026Q4/04-references.md` |
| `CLM-NUM-001` | fact | 第 15 章 Pyramid MoA 的 61% / 93.0% 与论文原文 42.9% / 68.1% 不符。 | 同上 |
| `CLM-NUM-002` | fact | Cursor「35% 的合并 PR 由 Cloud Agents 生成」源自 Cursor 自家 monorepo，正文未保留该限定（`topics/14-…/141-Harness架构模型.md:74`）。 | `audit/2026Q4/08-e-group.md` E15 |
| `CLM-NUM-003` | fact | 「PR 产出 5 倍 / 审查时间 +400%」与 Faros 报告实测（PR +98%、评审 +91%）不符。 | 同上 E20 |
| `CLM-LAW-001` | fact | EU AI Act 第三档罚则为 750 万欧元或 **1%**，正文写 1.5%。 | `08-e-group.md` E08 |

## 3. 字段补齐

- 全部 23 条补 `source_level`（`S/A/B/Q`）：README 已定义该维度，但记录中一条都没有。
- 补 `next_review`（当前 17 条已逾期至 2026-10-26），并把逾期判定接入 `check_claims.py` 的退出码。
- 每条 `verified` 增加 `evidence.reproduce` 字段（可直接运行的命令或可点开 URL），否则 `verified` 只表示"审校者相信"。

## 4. 检查器改造建议

| 现状 | 建议 |
|---|---|
| 只扫 53 个 md，字面匹配 | 改为扫 `reports/` 装配稿、`site/src/`、`reports/*.html`、`*-pdf-ready.md` |
| 24 个隔离变体中 11 个可绕过 | 改为按 claim 标记 + 语义近似双匹配 |
| 逾期只 `WARN`，exit=0 | 逾期 ≥1 条即 `exit 1`（CI 阻断） |
| 台账与检查脚本未提交 | 与正文同一次 commit 提交 |


---

## 实施状态（2026-12-03）

上述建议已落地，与原建议的差异如下：

| 建议 | 实际处置 |
|---|---|
| CLM-META-001/002 改 partial | ✅ 已改 partial，并补 `reproduce`（`python3 assemble.py stats` / `python3 gen_appendices.py --check`） |
| 新增 5 条隔离 claim | 未按「新增」处理：核查发现这些实体与数字**均有出处**，问题在口径与年份。已改判原 Q-002…Q-006，Q-001 保留隔离（缺限定语） |
| 全量补 `source_level` | 实际字段名是 `source_class`（schema 早已定义），23 条本已齐全，只是早期误读为缺失 |
| 逾期接入退出码 | ✅ `check_claims.py` 逾期默认 exit 1；`--allow-overdue` 可临时降级 |
| 扫描范围纳入 site/src 与装配稿 | 待做（附录 C 不进入装配产物，优先级下调） |

当前台账：`partial=16 / quarantined=1 / verified=6`，0 逾期，`check_claims.py` exit 0。
