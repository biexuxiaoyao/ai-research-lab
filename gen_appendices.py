#!/usr/bin/env python3
"""
附录生成器 — 从源文件重新生成附录 B（图表索引）与附录 D（参考文献章节交叉索引）。
零依赖，仅需 Python 3 标准库。

附录 B：扫描 topics/**/*.md 中的 mermaid 代码块，提取文件、行号、图表类型与就近标题。
附录 D：解析 reports/11-结论与参考文献.md 的分类文献表，按分类建立文献交叉索引。

用法:
  python3 gen_appendices.py            # 重新生成并写入两个附录
  python3 gen_appendices.py --check    # 只报告差异，不写文件
  python3 gen_appendices.py --verbose  # 写入/检查时输出逐条明细
"""

import difflib
import re
import sys
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).parent
TOPICS_DIR = ROOT / "topics"
REFERENCES_FILE = ROOT / "reports" / "11-结论与参考文献.md"
APPENDIX_B = ROOT / "reports" / "附录B-图表索引.md"
APPENDIX_D = ROOT / "reports" / "附录D-参考文献章节交叉索引.md"

GENERATED_DATE = "2026-12-03"
GENERATED_NOTE = "本文件由 gen_appendices.py 生成，勿手工编辑"

FENCE_OPEN_RE = re.compile(r"^\s*(`{3,}|~{3,})\s*mermaid\s*$")
HEADING_RE = re.compile(r"^(#{2,3})\s+(.+?)\s*#*\s*$")
REF_ID_RE = re.compile(r"^([RAPMELOTD])(\d{1,2})$")
FLOW_DIRECTIONS = {"LR", "RL", "TB", "BT", "TD"}

# 图表类型在统计图中的展示名；未登记的类型按原始关键字输出。
TYPE_LABELS = {
    "flowchart": "flowchart (流程/架构)",
    "graph": "graph (关系图)",
    "sequenceDiagram": "sequenceDiagram (时序)",
    "timeline": "timeline (时间线)",
    "block-beta": "block-beta (块图)",
    "pie": "pie (饼图)",
    "gantt": "gantt (甘特图)",
    "quadrantChart": "quadrantChart (象限图)",
    "xychart-beta": "xychart-beta (统计图)",
    "mindmap": "mindmap (思维导图)",
}
TYPE_ORDER = list(TYPE_LABELS)

# 章节展示名；目录名变化时回退为「ChNN 目录名」。
CHAPTER_LABELS = {
    "01": "Ch01 需求工程",
    "02": "Ch02 原型设计",
    "03": "Ch03 前端开发",
    "04": "Ch04 后端与 API",
    "05": "Ch05 数据库",
    "06": "Ch06 测试与 QA",
    "07": "Ch07 CI/CD",
    "08": "Ch08 生产运维",
    "09": "Ch09 角色重塑",
    "10": "Ch10 安全工程",
    "11": "Ch11 法律合规",
    "12": "Ch12 横切主题",
    "13": "Ch13 Markdown 工程化",
    "14": "Ch14 Agent-Harness",
    "15": "Ch15 模型选型",
    "16": "Ch16 多 Agent",
    "17": "Ch17 可观测性",
    "18": "Ch18 提示工程",
}

# 附录 D 的分类顺序以正文的分类段为准；「开源项目」与「数据平台」合并为一段。
SECTION_ORDER = [
    "行业报告与白皮书",
    "学术论文与预印本",
    "产品与平台",
    "技术媒体与工程博客",
    "企业实践与案例",
    "思想领袖与行业观点",
    "法规、标准与框架",
    "开源项目与数据平台",
]
SECTION_PREFIXES = [
    ("行业报告与白皮书", "行业报告与白皮书"),
    ("学术论文与预印本", "学术论文与预印本"),
    ("产品与平台", "产品与平台"),
    ("技术媒体与工程博客", "技术媒体与工程博客"),
    ("企业实践与案例", "企业实践与案例"),
    ("思想领袖与行业观点", "思想领袖与行业观点"),
    ("法规、标准与框架", "法规、标准与框架"),
    ("开源项目", "开源项目与数据平台"),
    ("数据平台与基准测试", "开源项目与数据平台"),
]
PREFIX_SECTION = {
    "R": "行业报告与白皮书",
    "A": "学术论文与预印本",
    "P": "产品与平台",
    "M": "技术媒体与工程博客",
    "E": "企业实践与案例",
    "T": "思想领袖与行业观点",
    "L": "法规、标准与框架",
    "O": "开源项目与数据平台",
    "D": "开源项目与数据平台",
}


@dataclass
class Chart:
    rel: str
    chapter: str
    line: int
    chart_type: str
    title: str


@dataclass
class Reference:
    prefix: str
    number: int
    section: str
    source: str
    line: int

    @property
    def ref_id(self):
        return f"{self.prefix}{self.number}"


def chapter_label(rel_path):
    """目录名 01-需求工程 → Ch01 需求工程。"""
    top = rel_path.parts[0]
    match = re.match(r"^(\d{2})-(.+)$", top)
    if match:
        return CHAPTER_LABELS.get(match.group(1), f"Ch{match.group(1)} {match.group(2)}")
    return top


def clean_heading(text):
    return text.strip().strip("*").strip()


def nearest_heading(lines, index):
    """取代码块前方最近的 ##/### 标题；前方没有时取后方最近的。"""
    for pos in range(index - 1, -1, -1):
        match = HEADING_RE.match(lines[pos])
        if match:
            return clean_heading(match.group(2))
    for pos in range(index + 1, len(lines)):
        match = HEADING_RE.match(lines[pos])
        if match:
            return clean_heading(match.group(2))
    return "（未命名）"


def chart_type(first_line):
    tokens = first_line.split()
    if not tokens:
        return "unknown"
    head = tokens[0]
    if head in {"flowchart", "graph"} and len(tokens) > 1 and tokens[1] in FLOW_DIRECTIONS:
        return f"{head} {tokens[1]}"
    return head


def scan_charts(errors):
    """扫描 topics/**/*.md 中的 mermaid 代码块。"""
    charts = []
    for path in sorted(TOPICS_DIR.rglob("*.md")):
        rel_path = path.relative_to(TOPICS_DIR)
        rel = rel_path.as_posix()
        try:
            lines = path.read_text(encoding="utf-8").splitlines()
        except OSError as exc:
            errors.append(f"{rel}: 无法读取（{exc}）")
            continue

        index = 0
        while index < len(lines):
            open_match = FENCE_OPEN_RE.match(lines[index])
            if not open_match:
                index += 1
                continue

            fence = open_match.group(1)
            close_re = re.compile(
                r"^\s*" + re.escape(fence[0]) + "{" + str(len(fence)) + r",}\s*$"
            )
            end = index + 1
            while end < len(lines) and not close_re.match(lines[end]):
                end += 1
            if end >= len(lines):
                errors.append(f"{rel}:{index + 1}: mermaid 代码块未闭合")
                break

            body = [line.strip() for line in lines[index + 1:end] if line.strip()]
            first_line = body[0] if body else ""
            if not first_line:
                errors.append(f"{rel}:{index + 1}: mermaid 代码块为空")
            charts.append(
                Chart(
                    rel=rel,
                    chapter=chapter_label(rel_path),
                    line=index + 1,
                    chart_type=chart_type(first_line),
                    title=nearest_heading(lines, index),
                )
            )
            index = end + 1

    charts.sort(key=lambda chart: (
        int(re.match(r"Ch(\d{2})", chart.chapter).group(1))
        if re.match(r"Ch(\d{2})", chart.chapter) else 99,
        chart.rel,
        chart.line,
    ))
    return charts


def split_table_row(line):
    stripped = line.strip()
    if not (stripped.startswith("|") and stripped.endswith("|")):
        return None
    cells = re.split(r"(?<!\\)\|", stripped[1:-1])
    return [cell.strip().replace("\\|", "|") for cell in cells]


def canonical_section(heading):
    base = re.sub(r"[（(].*?[)）]", "", heading).strip()
    for prefix, canonical in SECTION_PREFIXES:
        if base.startswith(prefix):
            return canonical
    return None


def parse_references(errors):
    """解析正文参考文献表的分类段与条目。"""
    if not REFERENCES_FILE.is_file():
        errors.append(f"找不到参考文献文件：{REFERENCES_FILE}")
        return []

    lines = REFERENCES_FILE.read_text(encoding="utf-8").splitlines()
    start = None
    for index, line in enumerate(lines):
        if re.match(r"^##\s+参考文献", line):
            start = index
            break
    if start is None:
        errors.append(f"{REFERENCES_FILE.name}: 找不到「## 参考文献」章节")
        return []

    section = None
    references = []
    for line_number, line in enumerate(lines[start:], start + 1):
        heading_match = re.match(r"^###\s+(.+?)\s*$", line)
        if heading_match:
            section = canonical_section(heading_match.group(1))
            if section is None:
                errors.append(
                    f"{REFERENCES_FILE.name}:{line_number}: 未登记的分类段 "
                    f"{heading_match.group(1)!r}（请更新 SECTION_PREFIXES）"
                )
            continue

        cells = split_table_row(line)
        if not cells or len(cells) < 2:
            continue
        id_match = REF_ID_RE.match(cells[0])
        if not id_match:
            continue

        prefix = id_match.group(1)
        number = int(id_match.group(2))
        if section is None:
            errors.append(
                f"{REFERENCES_FILE.name}:{line_number}: 文献 {cells[0]} 不在任何分类段内"
            )
            continue
        references.append(
            Reference(
                prefix=prefix,
                number=number,
                section=section,
                source=cells[1],
                line=line_number,
            )
        )

    validate_references(references, errors)
    return references


def validate_references(references, errors):
    """编号唯一、分类归属正确、同一前缀编号连续。"""
    seen = {}
    for ref in references:
        if ref.ref_id in seen:
            errors.append(
                f"文献编号重复：{ref.ref_id}（正文第 {seen[ref.ref_id]} 行与第 {ref.line} 行）"
            )
        seen[ref.ref_id] = ref.line

        expected = PREFIX_SECTION.get(ref.prefix)
        if expected and ref.section != expected:
            errors.append(
                f"文献 {ref.ref_id} 位于「{ref.section}」，按编号前缀应在「{expected}」"
            )

    prefixes = sorted({ref.prefix for ref in references})
    for prefix in prefixes:
        numbers = sorted(ref.number for ref in references if ref.prefix == prefix)
        if not numbers:
            continue
        present = set(numbers)
        missing = [n for n in range(numbers[0], numbers[-1] + 1) if n not in present]
        if missing:
            errors.append(
                f"{prefix} 编号不连续，缺："
                + "、".join(f"{prefix}{n}" for n in missing)
            )


def escape_cell(text):
    return text.replace("|", "\\|").replace("\n", " ").strip()


def render_appendix_b(charts):
    total = len(charts)
    type_counts = Counter(chart.chart_type.split()[0] for chart in charts)
    ordered_types = [name for name in TYPE_ORDER if name in type_counts]
    ordered_types += sorted(name for name in type_counts if name not in TYPE_ORDER)
    chapter_count = len({chart.chapter for chart in charts})

    out = [
        "---",
        'title: "图表索引 (Chart Index)"',
        f'date: "{GENERATED_DATE}"',
        "lang: zh-CN",
        f'generated: "{GENERATED_NOTE}"',
        "---",
        "",
        "## 图表索引 (Chart Index)",
        "",
        "> 收录 `topics/**/*.md` 中全部 Mermaid 图表的索引，按章节与源文件行号排序。",
        ">",
        "> 生成口径：只统计围栏语言标记为 mermaid 的代码块；图表类型取代码块首行关键字；"
        "标题取代码块前方最近的 `##` / `###` 标题（前方没有标题时取后方最近标题）。",
        "",
        "| # | 章节 | 图表类型 | 标题 | 行号（源文件） |",
        "|---|------|---------|------|---------------|",
    ]

    for number, chart in enumerate(charts, 1):
        location = f"[{chart.rel}:{chart.line}](../topics/{chart.rel})"
        out.append(
            f"| {number} | {chart.chapter} | `{chart.chart_type}` | "
            f"{escape_cell(chart.title)} | {location} |"
        )

    out += [
        "",
        "### 图表类型分布",
        "",
        "```mermaid",
        f"pie title Mermaid 图表类型分布（{total} 张）",
    ]
    for name in ordered_types:
        label = TYPE_LABELS.get(name, name).replace('"', "'")
        out.append(f'    "{label}" : {type_counts[name]}')
    out += [
        "```",
        "",
        "---",
        "",
        "<!-- claim:CLM-META-002 -->",
        f"> **总计**：{total} 张 Mermaid 图表，覆盖 {len(type_counts)} 种图表类型，"
        f"{chapter_count} 个章节 | **生成日期**：{GENERATED_DATE}",
        ">",
        "> 口径说明：以上数字为 `topics/**/*.md` 的实测结果；"
        "`README.md` 与 `evidence/claims.json` 中的历史登记值不在本脚本写入范围，需另行同步。",
        "",
    ]
    return "\n".join(out) + "\n"


def render_appendix_d(references):
    total = len(references)
    out = [
        "---",
        'title: "参考文献-章节来源交叉索引"',
        f'date: "{GENERATED_DATE}"',
        "lang: zh-CN",
        f'generated: "{GENERATED_NOTE}"',
        "---",
        "",
        "## 参考文献-章节来源交叉索引",
        "",
        "> 本索引建立每条参考文献与引用它的章节之间的双向追溯关系。"
        "引用编号对应 `reports/11-结论与参考文献.md` 中的文献编号，"
        "条目与分类由 `gen_appendices.py` 解析该文件生成。",
        ">",
        "> ⚠️ **章节映射需人工补充**：正文未使用可机器解析的引用标记（如 `[R1]`）标注来源，"
        "无法自动推导「引用章节」，该列统一记为「—」。补全时需先规范正文的引用标注，"
        "再扩展本脚本的映射逻辑。",
        "",
    ]

    for section in SECTION_ORDER:
        rows = [ref for ref in references if ref.section == section]
        if not rows:
            continue
        rows.sort(key=lambda ref: ref.line)
        out += [
            f"### {section}",
            "",
            "| 编号 | 来源 | 引用章节 |",
            "|------|------|----------|",
        ]
        for ref in rows:
            out.append(f"| {ref.ref_id} | {escape_cell(ref.source)} | — |")
        out.append("")

    out += [
        "### 统计",
        "",
        "| 来源类别 | 编号 | 条目数 |",
        "|----------|------|--------|",
    ]
    for section in SECTION_ORDER:
        rows = [ref for ref in references if ref.section == section]
        if not rows:
            continue
        prefixes = []
        for ref in sorted(rows, key=lambda item: item.line):
            if ref.prefix not in prefixes:
                prefixes.append(ref.prefix)
        ranges = []
        for prefix in prefixes:
            numbers = sorted(ref.number for ref in rows if ref.prefix == prefix)
            ranges.append(f"{prefix}{numbers[0]}–{prefix}{numbers[-1]}")
        out.append(f"| {section} | {'、'.join(ranges)} | {len(rows)} |")
    out += [
        f"| **合计** | — | **{total}** |",
        "",
        "---",
        "",
        "> **使用说明**：按参考文献编号查找来源；章节映射补全前，「引用章节」列不作检索依据。"
        "与 `reports/11-结论与参考文献.md` 配套使用。",
        ">",
        f"> **生成日期**：{GENERATED_DATE}",
        "",
    ]
    return "\n".join(out) + "\n"


def print_diff(path, old_content, new_content, limit=160):
    diff = list(
        difflib.unified_diff(
            old_content.splitlines(),
            new_content.splitlines(),
            fromfile=f"当前 {path.name}",
            tofile=f"生成 {path.name}",
            lineterm="",
            n=2,
        )
    )
    if not diff:
        return
    for line in diff[:limit]:
        print(line)
    if len(diff) > limit:
        print(f"... 省略 {len(diff) - limit} 行差异（共 {len(diff)} 行）")


def print_summary(charts, references):
    type_count = len(Counter(chart.chart_type.split()[0] for chart in charts))
    chapter_count = len({chart.chapter for chart in charts})
    section_count = len({ref.section for ref in references})
    print(
        f"附录 B：{len(charts)} 个 Mermaid 代码块，"
        f"覆盖 {chapter_count} 章 / {type_count} 种图表类型"
    )
    print(f"附录 D：{len(references)} 条文献，覆盖 {section_count} 个分类段")


def main():
    check = "--check" in sys.argv
    verbose = "--verbose" in sys.argv

    errors = []
    charts = scan_charts(errors)
    references = parse_references(errors)

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        print(f"生成中止：发现 {len(errors)} 个源文件问题")
        return 2

    content_b = render_appendix_b(charts).rstrip("\n") + "\n"
    content_d = render_appendix_d(references).rstrip("\n") + "\n"

    if verbose:
        for chart in charts:
            print(f"  B {chart.rel}:{chart.line} [{chart.chart_type}] {chart.title}")
        for ref in references:
            print(f"  D {ref.ref_id} [{ref.section}] {ref.source}")

    print_summary(charts, references)

    if check:
        has_diff = False
        for path, content in ((APPENDIX_B, content_b), (APPENDIX_D, content_d)):
            old_content = path.read_text(encoding="utf-8") if path.is_file() else ""
            if old_content == content:
                print(f"✅ {path.relative_to(ROOT)}：无差异")
                continue
            has_diff = True
            print(f"❌ {path.relative_to(ROOT)}：与源文件不一致")
            print_diff(path, old_content, content)
        if has_diff:
            print("\n运行 python3 gen_appendices.py 写入生成结果。")
            return 1
        return 0

    for path, content in ((APPENDIX_B, content_b), (APPENDIX_D, content_d)):
        old_content = path.read_text(encoding="utf-8") if path.is_file() else None
        if old_content == content:
            print(f"未变更：{path.relative_to(ROOT)}")
            continue
        with path.open("w", encoding="utf-8", newline="\n") as handle:
            handle.write(content)
        action = "已更新" if old_content is not None else "已创建"
        print(f"{action}：{path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
