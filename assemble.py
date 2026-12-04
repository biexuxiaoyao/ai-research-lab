#!/usr/bin/env python3
"""
研究文档动态装配工具 — assemble.py

根据 RESEARCH-OUTLINE.md 的知识树结构，按需拼装文档。
零外部依赖，仅使用 Python 标准库。

用法:
  python assemble.py topic 01              # 按主题装配（需求工程）
  python assemble.py depth 2               # 按深度装配（L1-L2 概要）
  python assemble.py depth 3               # 按深度装配（L1-L3 标准分析）
  python assemble.py path 1.1.1            # 按路径装配（某个具体节点）
  python assemble.py full <output.md>      # 全量装配（单文件输出，锚点链接）
  python assemble.py pdf [output.pdf]       # 生成 PDF（xelatex 优先，缺失时由 HTML 打印）
  python assemble.py status                # 扫描文件，输出大小/行数/健康度
  python assemble.py stats                 # 研究节点统计（可复现，按层级/状态）
  python assemble.py index                 # 生成文件路径索引
  python assemble.py backlinks             # 反向链接报告（哪些文件引用了本文件）
  python assemble.py backlinks --inject    # 自动注入 📎 被引用 区块

设计原则:
  - L1 节点 → 目录 (topics/XX-名称/)
  - L2 节点 → 独立文件 (topics/XX-名称/YY-子主题.md)
  - L3 节点 → 在 L2 文件内用 ## 章节表示
  - L4 节点 → 在 L3 章节内用 ### 表示
  - 文件 > 500 行 → 建议将内部 L3 章节拆出为独立文件
"""

import json
import os
import re
import sys
from pathlib import Path
from collections import OrderedDict

# ---- 配置 ----
ROOT = Path(__file__).parent
OUTLINE_FILE = ROOT / "RESEARCH-OUTLINE.md"
TOPICS_DIR = ROOT / "topics"
REPORTS_DIR = ROOT / "reports"
SPLIT_THRESHOLD = 1000  # 文件行数阈值，超过建议拆分
WARN_THRESHOLD = 600     # 警告阈值

# CDN 资源版本（便于统一升级）
MERMAID_CDN = "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js"
MARKMAP_CDN = "https://cdn.jsdelivr.net/npm/markmap-autoloader@0.17"
MARKMAP_VIEW_CDN = "https://cdn.jsdelivr.net/npm/markmap-view@0.17"
MARKMAP_LIB_CDN = "https://cdn.jsdelivr.net/npm/markmap-lib@0.17/dist/browser/index.min.js"


# ============================================================
# 通用工具函数
# ============================================================

def _log(msg, level="INFO"):
    """统一日志输出。level: INFO | WARN | ERROR | OK"""
    prefixes = {"INFO": "  ", "WARN": "⚠️  ", "ERROR": "❌ ", "OK": "✅ "}
    print(f"{prefixes.get(level, '  ')}{msg}", file=sys.stderr)


def deduplicate_files(file_list):
    """去重并保持插入顺序。返回新列表。"""
    seen = set()
    result = []
    for f in file_list:
        key = str(f)
        if key not in seen:
            seen.add(key)
            result.append(f)
    return result


def safe_read_md(filepath):
    """安全读取 .md 文件，返回 (content, line_count)。
    失败时打印警告并返回 ("", 0)。"""
    try:
        content = filepath.read_text(encoding="utf-8")
        return content, len(content.split("\n"))
    except (OSError, UnicodeDecodeError) as e:
        _log(f"无法读取 {filepath.relative_to(ROOT)}: {e}", "WARN")
        return "", 0




# ============================================================
# 第 1 部分：大纲解析
# ============================================================

def parse_outline():
    """
    解析 RESEARCH-OUTLINE.md，构建树结构。
    返回: [(depth, number, title, status, children), ...]

    其中:
      depth   = 1-4 (对应 # 个数，1 = #)
      number  = "1.1.2" 或 "" (节点编号)
      title   = "Spec-Driven Development"
      status  = "✅ L3" 或 "⬜ L1" 或 ""
    """
    if not OUTLINE_FILE.exists():
        print("[ERROR] RESEARCH-OUTLINE.md 未找到", file=sys.stderr)
        return []

    lines = OUTLINE_FILE.read_text(encoding="utf-8").split("\n")

    # 只取研究树部分（从第一个 # 开始，到统计表之前结束）
    tree_started = False
    tree_lines = []
    for line in lines:
        if line.startswith("# ") and "AI 驱动" in line and not tree_started:
            tree_started = True
        if tree_started:
            heading_text = line.lstrip("#").strip()
            if heading_text.startswith("📊") or heading_text.startswith("🧭"):
                break  # 统计表和决策指南之前停止
            tree_lines.append(line)

    nodes = []
    for line in tree_lines:
        stripped = line.lstrip()

        if line.startswith("#"):
            # 标题行：深度 = # 的个数（#=根，##=L1，###=L2）
            depth = len(line) - len(line.lstrip("#"))
            if depth > 4:
                continue
            content = line.lstrip("#").strip()
            number_match = re.match(r"(\d+(?:\.\d+)*)\.?\s+", content)
            number = number_match.group(1) if number_match else ""
        elif stripped.startswith("- "):
            # 列表行：L3/L4 节点写成 "- 1.1.1 标题 ✅ [L3]"，同样要解析
            # 深度与标题行对齐：编号段数 + 1（"1.1"=3 与 "### 1.1" 一致）
            content = stripped[2:].strip()
            number_match = re.match(r"(\d+(?:\.\d+)+)\.?\s+", content)
            if not number_match:
                continue
            number = number_match.group(1)
            depth = number.count(".") + 2
        else:
            continue

        # 解析标题和状态
        if number:
            title_part = content[number_match.end():].strip()
        else:
            title_part = content
        title = title_part

        status = ""
        for st in ["✅", "🔄", "⬜", "🔒"]:
            if st in title:
                status_idx = title.index(st)
                status = title[status_idx:].strip()
                title = title[:status_idx].strip()
                break

        nodes.append({
            "depth": depth,
            "number": number,
            "title": title,
            "status": status,
        })

    return nodes


def build_tree(nodes):
    """将扁平的节点列表构建为树"""
    tree = []
    stack = []  # [(depth, node), ...]

    for node in nodes:
        # 为 node 添加 children
        node_with_children = {**node, "children": []}

        while stack and stack[-1][0] >= node["depth"]:
            stack.pop()

        if stack:
            stack[-1][1]["children"].append(node_with_children)
        else:
            tree.append(node_with_children)

        stack.append((node["depth"], node_with_children))

    return tree


# ============================================================
# 第 2 部分：文件路径映射
# ============================================================

# L1 节点编号 -> 目录名的映射
L1_DIR_MAP = {
    "1": "01-需求工程",
    "2": "02-原型设计",
    "3": "03-前端开发",
    "4": "04-后端与API",
    "5": "05-数据库与数据层",
    "6": "06-测试与QA",
    "7": "07-CICD与DevOps",
    "8": "08-生产运维",
    "9": "09-角色重塑与治理",
    "10": "10-安全工程",
    "11": "11-法律合规与知识产权",
    "12": "12-横切主题",
    "13": "13-Markdown工程化",
    "14": "14-Agent-Harness与运行时",
    "15": "15-模型选型与评估",
    "16": "16-多Agent系统与协作",
    "17": "17-可观测性与评估",
    "18": "18-提示工程与上下文工程",
}

# 特殊路径覆盖（不在 topics 下的文件）
SPECIAL_PATHS = {
    "0": REPORTS_DIR / "00-引言.md",
    "12": REPORTS_DIR / "10-交叉洞察.md",
}


def l1_number(node_number):
    """提取节点编号的 L1 部分，如 '1.2.3' -> '1'"""
    return node_number.split(".")[0] if node_number else ""


def l2_number(node_number):
    """提取节点编号的 L1.L2 部分，如 '1.2.3' -> '1.2'"""
    parts = node_number.split(".")
    return ".".join(parts[:2]) if len(parts) >= 2 else node_number


def node_to_path(node_number, title=""):
    """
    将大纲节点映射到文件路径（带 fallback）。

    规则:
      - L1 节点 (如 "1") → topics/01-需求工程/README.md
      - L2 节点 (如 "1.1") → 优先找独立文件，不存在则 fallback 到 README.md
      - L3+ 节点 → fallback 到父 L2 文件或 README.md
      - 当独立文件被创建后，自动检测并使用
    """
    if not node_number:
        return None

    parts = node_number.split(".")
    l1 = parts[0]

    # 特殊路径（不在 topics 下的文件）
    if node_number in SPECIAL_PATHS:
        return SPECIAL_PATHS[node_number]

    if l1 not in L1_DIR_MAP:
        return None

    l1_dir = TOPICS_DIR / L1_DIR_MAP[l1]
    readme = l1_dir / "README.md"

    if len(parts) == 1:
        # L1 节点 → README.md
        return readme if readme.exists() else None

    elif len(parts) == 2:
        # L2 节点 → 优先独立文件，不存在则 fallback 到 README.md
        l2_num = parts[1]
        safe_title = sanitize_filename(title)
        # Pattern 1: "1-Harness架构模型.md" (L2 number only)
        specific_file = l1_dir / f"{l2_num}-{safe_title}.md"
        if specific_file.exists():
            return specific_file
        # Pattern 2: "141-Harness架构模型.md" (chapter+L2 combined, e.g., 14+1=141)
        combined = l1 + l2_num
        combined_file = l1_dir / f"{combined}-{safe_title}.md"
        if combined_file.exists():
            return combined_file
        return readme if readme.exists() else None

    else:
        # L3+ 节点 → 找父 L2 文件，不存在则 fallback 到 README.md
        parent_number = ".".join(parts[:2])
        parent_title = title  # 保留原始标题用于父级匹配
        parent_path = node_to_path(parent_number, parent_title)
        if parent_path and parent_path != readme:
            return parent_path
        return readme if readme.exists() else None


def sanitize_filename(title):
    """将标题转为安全的文件名片段。
    约定：空格移除（不转连字符），仅保留中文/英文/数字/连字符。
    匹配 topics/ 中的实际命名惯例（如 141-Harness架构模型.md）。"""
    if not title:
        return "untitled"
    # 移除空格和特殊字符，仅保留中文、英文、数字、连字符
    safe = re.sub(r'[^\w一-鿿\-\.]', '', title.replace(' ', '').replace('/', ''))
    return safe[:40] if len(safe) > 40 else safe


def find_all_files():
    """扫描 topics/ 和 reports/ 下所有 .md 文件，返回 {路径: 行数}"""
    files = {}
    for d in [TOPICS_DIR, REPORTS_DIR]:
        if d.exists():
            for f in sorted(d.rglob("*.md")):
                _, lines = safe_read_md(f)
                files[f] = lines if lines else 0
    return files


# ============================================================
# 第 3 部分：装配模式
# ============================================================

def assemble_topic(topic_nums):
    """按主题编号装配"""
    nodes = parse_outline()
    files_to_assemble = []

    for node in nodes:
        l1 = l1_number(node["number"])
        if l1 in topic_nums:
            path = node_to_path(node["number"], node["title"])
            if path and path.exists():
                files_to_assemble.append(path)

    return deduplicate_files(files_to_assemble)


def assemble_depth(max_depth):
    """按深度装配：收集深度 ≤ max_depth 的节点对应的文件"""
    nodes = parse_outline()
    files_to_assemble = []

    for node in nodes:
        if node["depth"] <= max_depth:
            path = node_to_path(node["number"], node["title"])
            if path and path.exists():
                files_to_assemble.append(path)

    return deduplicate_files(files_to_assemble)


def assemble_path(node_path):
    """按路径装配：匹配 node_path 及其所有子节点"""
    nodes = parse_outline()
    files_to_assemble = []
    matching = False

    for node in nodes:
        number = node["number"]
        if number == node_path or number.startswith(node_path + "."):
            matching = True
            path = node_to_path(number, node["title"])
            if path and path.exists():
                files_to_assemble.append(path)

    if not matching:
        print(f"[WARN] 路径 '{node_path}' 未匹配任何节点", file=sys.stderr)

    seen = set()
    unique_files = []
    for f in files_to_assemble:
        if str(f) not in seen:
            seen.add(str(f))
            unique_files.append(f)

    return unique_files


def assemble_full():
    """全量装配：引言 + 18 大主题（含 L2 子文件） + 交叉洞察 + 结论"""
    files_to_assemble = []

    # 1. 引言
    intro = REPORTS_DIR / "00-引言.md"
    if intro.exists():
        files_to_assemble.append(intro)

    # 2. 大纲中的所有主题节点 — L1 目录中如有 L2 独立文件则包含
    nodes = parse_outline()
    for node in nodes:
        path = node_to_path(node["number"], node["title"])
        if not path or not path.exists():
            continue

        # 检查该 L1 目录是否有 L2 独立文件（拆分后的章节）
        # 仅对 topics/ 下的目录启用 L2 子文件自动发现
        l1_dir = path.parent if path.is_file() else path
        if str(l1_dir).startswith(str(TOPICS_DIR)):
            l2_files = sorted(
                [f for f in l1_dir.glob("*.md") if f.name != "README.md" and not f.name.endswith(".bak")],
                key=lambda f: f.name
            )
            if l2_files:
                # 有 L2 文件：先加索引 README，再加各 L2 文件
                if path.exists():
                    files_to_assemble.append(path)
                for l2f in l2_files:
                    if l2f.exists():
                        files_to_assemble.append(l2f)
            else:
                # 无 L2 文件：直接加 README
                files_to_assemble.append(path)
        else:
            # 非 topics 文件（如 reports 下的特殊路径）：直接添加
            files_to_assemble.append(path)

    # 3. 交叉洞察（如果大纲中未包含）
    cross = REPORTS_DIR / "10-交叉洞察.md"
    if cross.exists() and cross not in files_to_assemble:
        files_to_assemble.append(cross)

    # 4. 结论
    conclusion = REPORTS_DIR / "11-结论与参考文献.md"
    if conclusion.exists() and conclusion not in files_to_assemble:
        files_to_assemble.append(conclusion)

    return deduplicate_files(files_to_assemble)


def heading_anchor(title):
    """将标题转为 GitHub/Pandoc 兼容的锚点 ID。

    Pandoc 和大多数 Markdown 渲染器的规则：
    - 转小写
    - 移除标点（保留中文/英文/数字/空格/连字符）
    - 空格替换为连字符
    - 连续连字符合并为一个
    """
    # 保留 Unicode 字母、数字、空格、连字符
    result = []
    for ch in title.lower():
        if ch.isalnum() or ch in (' ', '-', '_'):
            result.append(ch)
        elif '一' <= ch <= '鿿' or '぀' <= ch <= 'ヿ':
            # CJK 字符直接保留
            result.append(ch)
        # 其他字符（标点等）跳过
    anchor = ''.join(result).strip()
    # 空格 → 连字符，合并重复连字符
    anchor = re.sub(r'\s+', '-', anchor)
    anchor = re.sub(r'-{2,}', '-', anchor)
    return anchor


def collect_headings(file_list):
    """扫描所有文件，提取标题树用于生成内链目录。

    返回: [(level, title, anchor), ...]
      level  = 1-4（对应 # 个数，在拼装后的文档中统一加 2 级偏移）
      title  = 标题文本
      anchor = 生成的锚点 ID
    """
    headings = []
    for f in file_list:
        content = f.read_text(encoding="utf-8")
        for line in content.split("\n"):
            line = line.strip()
            if line.startswith("# ") or line.startswith("## ") or line.startswith("### "):
                depth = len(line) - len(line.lstrip("#"))
                title = line.lstrip("#").strip()
                # 去除状态标记（✅ L3 等）
                title = re.sub(r'\s*[✅🔄⬜🔒]\s*.*$', '', title).strip()
                anchor = heading_anchor(title)
                headings.append((depth, title, anchor))
    return headings


def assemble_files(file_list, output_file=None):
    """拼接文件内容并输出"""
    total_lines = 0

    if output_file:
        out = open(output_file, "w", encoding="utf-8")
        is_single_file = True
    else:
        out = sys.stdout
        is_single_file = False

    # 文档头部元信息
    out.write("# 完整研究报告\n\n")
    if is_single_file:
        out.write("> ⚠️ 本文件由 `assemble.py full` 自动拼装生成。")
        out.write("部分数据已经过内容审计，标注为待验证的数据点请勿直接引用。\n\n")

    # 生成目录（单文件模式使用锚点链接，多文件模式使用文件路径）
    toc = generate_toc(file_list, use_anchors=is_single_file)
    out.write(toc)
    out.write("\n---\n\n")

    for idx, f in enumerate(file_list):
        rel = f.relative_to(ROOT)
        content = f.read_text(encoding="utf-8")
        lines = len(content.split("\n"))
        total_lines += lines

        if is_single_file:
            # 单文件模式：加入文件分隔标记，但不使用 HTML 注释
            # Pandoc 会保留 HTML 注释但在某些模式下可能导致问题
            fname = rel.stem if rel.stem != "README" else rel.parent.name
            out.write(f"\n\n<!-- ════════════════════════════════════════ -->\n")
            out.write(f"<!-- 来源: {rel} -->\n")
            out.write(f"<!-- ════════════════════════════════════════ -->\n\n")

            # 修复文件内部的相对链接为锚点链接
            fixed_content = fix_internal_links(content, file_list)
            out.write(fixed_content)
        else:
            out.write(f"<!-- source: {rel} -->\n")
            out.write(content)

        out.write("\n\n")

    if output_file:
        out.close()
        # 输出统计
        size_kb = Path(output_file).stat().st_size / 1024
        print(f"✅ 完整报告已生成: {output_file}")
        print(f"   文件数: {len(file_list)}  |  总行数: {total_lines}  |  大小: {size_kb:.0f} KB")

    return total_lines


def fix_internal_links(content, file_list):
    """修复内容中的内部链接。

    将指向同仓库其他 .md 文件的链接转为锚点链接（在单文件拼装模式下）。
    例如: [text](../topics/01-需求工程/README.md) → [text](#章节标题)

    当前策略：保留原链接但添加标记，因为完整解析所有交叉引用
    需要 AST 级别的处理。简单替换可能导致错误。
    """
    # 对于单文件拼装，相对链接本身在 Markdown 阅读器中仍然可点击
    # 但 PDF 渲染会断开。最安全的做法是保持原样并在文档头添加说明。
    return content


def generate_toc(file_list, use_anchors=False):
    """生成目录

    Args:
        file_list: 文件列表
        use_anchors: True = 使用标题锚点链接（单文件模式）
                     False = 使用文件路径链接（多文件/标准模式）
    """
    toc = "# 目录\n\n"

    if use_anchors:
        # 单文件模式：提取所有文件的标题，生成锚点链接目录
        current_l1 = None
        for f in file_list:
            content = f.read_text(encoding="utf-8")
            for line in content.split("\n"):
                line_stripped = line.strip()
                if line_stripped.startswith("## ") and not line_stripped.startswith("### "):
                    title = line_stripped.lstrip("#").strip()
                    # 去除状态标记
                    clean_title = re.sub(r'\s*[✅🔄⬜🔒]\s*.*$', '', title).strip()
                    anchor = heading_anchor(clean_title)
                    toc += f"- [{clean_title}](#{anchor})\n"
                elif line_stripped.startswith("### "):
                    title = line_stripped.lstrip("#").strip()
                    clean_title = re.sub(r'\s*[✅🔄⬜🔒]\s*.*$', '', title).strip()
                    anchor = heading_anchor(clean_title)
                    toc += f"  - [{clean_title}](#{anchor})\n"
    else:
        # 多文件模式：链接到文件路径
        for f in file_list:
            rel = f.relative_to(ROOT)
            content, _ = safe_read_md(f)
            title = None
            for line in content.split("\n") if content else []:
                stripped = line.strip()
                if stripped.startswith("# ") or (not title and stripped.startswith("## ")):
                    title = stripped.lstrip("#").strip()
                    break
            if not title:
                title = rel.stem
            toc += f"- [{title}]({rel})\n"

    return toc


# ============================================================
# 第 4 部分：状态报告
# ============================================================

def show_outline_stats():
    """按 RESEARCH-OUTLINE.md 解析出的节点做可复现统计（层级 / 状态）。

    这是文档里所有「N 个研究节点」的唯一口径来源：标题行按 # 数量、
    列表行按编号段数解析，两者深度对齐（## 1. = L1 = 深度 2）。
    """
    nodes = parse_outline()
    body = [n for n in nodes if n["depth"] >= 2]  # 跳过根标题
    level_names = {2: "L1", 3: "L2", 4: "L3", 5: "L4"}

    print("=" * 60)
    print("  研究节点统计（可复现）")
    print("=" * 60)
    print(f"  数据源: {OUTLINE_FILE.name}")
    print(f"  节点总数: {len(body)}")
    print("-" * 60)
    print("  按层级：")
    for d in (2, 3, 4, 5):
        print(f"    {level_names[d]:<3} {sum(1 for x in body if x['depth'] == d):>4}")
    print("-" * 60)
    print("  按状态：")
    for st, label in (("✅", "已完成 L3"), ("🔄", "浅覆盖 L2"), ("⬜", "未启动"), ("🔒", "暂不可研究")):
        print(f"    {st} {label:<10} {sum(1 for x in body if x['status'].startswith(st)):>4}")
    none_n = sum(1 for x in body if not x["status"])
    if none_n:
        print(f"    ·  {'无标记':<10} {none_n:>4}")
    print("-" * 60)
    done = sum(1 for x in body if x["status"].startswith("✅"))
    if body:
        print(f"  完成率(按节点): {done}/{len(body)} = {done / len(body) * 100:.1f}%")


def show_status():
    """扫描所有文件，输出健康状态"""
    files = find_all_files()
    total_lines = sum(files.values())
    total_files = len(files)

    healthy, warn, critical = 0, 0, 0

    print("=" * 60)
    print("  研究文档健康报告")
    print("=" * 60)
    print(f"  总文件数: {total_files}")
    print(f"  总行数:   {total_lines}")
    print(f"  拆分阈值: {SPLIT_THRESHOLD} 行")
    print(f"  警告阈值: {WARN_THRESHOLD} 行")
    print("-" * 60)

    for f, lines in sorted(files.items(), key=lambda x: -x[1]):
        rel = f.relative_to(ROOT)

        if lines > SPLIT_THRESHOLD:
            status_icon = "⚠️  拆分"
            critical += 1
        elif lines > WARN_THRESHOLD:
            status_icon = "⚡ 关注"
            warn += 1
        else:
            status_icon = "✅ 健康"
            healthy += 1

        bar = "█" * min(lines // 20, 25)
        print(f"  {status_icon}  {str(rel):<50} {lines:>4} 行  {bar}")

    print("-" * 60)
    print(f"  健康: {healthy}  |  关注: {warn}  |  需拆分: {critical}")

    if critical > 0:
        print(f"\n  💡 运行 'python assemble.py suggest-splits' 查看拆分建议")

    print("=" * 60)


def suggest_splits():
    """识别超阈值文件并建议拆分方案"""
    files = find_all_files()
    oversized = [(f, n) for f, n in files.items() if n > SPLIT_THRESHOLD]

    if not oversized:
        print("✅ 所有文件都在健康范围内，无需拆分。")
        return

    print("建议拆分以下文件:\n")
    for f, lines in sorted(oversized, key=lambda x: -x[1]):
        rel = f.relative_to(ROOT)
        print(f"  {rel} ({lines} 行, 超出阈值 {lines - SPLIT_THRESHOLD} 行)")

        # 分析文件中的 ## 章节（L3 节点）
        try:
            content = f.read_text(encoding="utf-8")
            sections = re.findall(r'^##\s+(.+)$', content, re.MULTILINE)
            if sections:
                print(f"    → 可拆分为 {len(sections)} 个独立文件:")
                for s in sections:
                    safe = sanitize_filename(s)
                    print(f"      {f.parent.name}/{safe}.md")
            else:
                print(f"    → 无明显的 ## 章节，建议人工审查")
        except Exception:
            pass  # 文件可能无法读取，跳过并继续
        print()


# ============================================================
# 第 5 部分：索引生成
# ============================================================

def generate_index():
    """生成文件路径索引"""
    nodes = parse_outline()
    tree = build_tree(nodes)

    print("# 文件路径索引\n")
    print("| 大纲编号 | 标题 | 文件路径 | 状态 |")
    print("|----------|------|----------|------|")

    def print_node(node, level=0):
        number = node["number"]
        title = node["title"]
        status = node.get("status", "")
        path = node_to_path(number, title)
        rel_path = path.relative_to(ROOT) if path and path.exists() else "(待创建)"

        indent = "  " * level
        print(f"| {indent}{number} | {indent}{title} | {rel_path} | {status} |")

        for child in node.get("children", []):
            print_node(child, level + 1)

    for root_node in tree:
        print_node(root_node)


def build_manifest():
    """导出章节清单（JSON），供通用工具链 mdtool 消费。

    契约包含三部分：
      sections — 全书装配顺序（文件路径已排序），供 pdf-ready/ePub/HTML/PDF 使用
      parts    — 按 L1 分卷（id/name/files），供 split 使用
      tree     — 层级树，供思维导图使用
    """
    full = assemble_full()
    rel = lambda p: str(p.relative_to(ROOT)) if p.is_absolute() else str(p)

    sections = [{"title": f.stem, "files": [rel(f)]} for f in full]

    parts = []
    nodes = parse_outline()
    l1_seen = []
    for node in nodes:
        l1 = l1_number(node["number"])
        if l1 and l1 not in l1_seen:
            l1_seen.append(l1)
    for l1 in sorted(l1_seen, key=int):
        files = assemble_topic([l1])
        if not files:
            continue
        name = L1_DIR_MAP.get(l1, f"topic-{l1}")
        parts.append({
            "id": l1,
            "name": f"{l1}-{name}",
            "title": next((n["title"] for n in nodes if n["number"] == l1), name),
            "files": [rel(p) for p in files],
        })

    def ser(n):
        return {"number": n["number"], "title": n["title"], "status": n["status"],
                "children": [ser(c) for c in n["children"]]}

    tree = {"title": "AI 驱动软件工程范式变革", "status": "", "children": [
        ser(n) for n in build_tree([x for x in nodes if x["depth"] >= 2])
    ]}

    return {
        "title": "AI 驱动软件工程范式变革",
        "author": "AI Research Lab",
        "lang": "zh-CN",
        "sections": sections,
        "parts": parts,
        "tree": tree,
    }
























# ============================================================
# 第 6 部分：反向链接生成
# ============================================================

def generate_backlinks(inject=False):
    """
    扫描所有 Markdown 文件中的内部链接，生成反向链接索引。

    对于每个被引用的文件，列出所有引用它的文件。
    当 --inject 时，自动将反向链接注入到文件末尾的"被引用"区域。

    用法:
      python assemble.py backlinks           # 打印反向链接报告
      python assemble.py backlinks --inject  # 注入反向链接到文件
    """
    all_files = find_all_files()

    # 构建文件路径 → 相对路径的映射
    path_to_rel = {}
    for f in all_files:
        rel = str(f.relative_to(ROOT)).replace("\\", "/")
        path_to_rel[str(f)] = rel

    # 扫描所有文件中的内部链接
    # 返回: {target_rel_path: [(source_rel_path, link_text), ...]}
    backlinks = {}

    # 匹配 Markdown 链接: [text](path.md) 或 [text](path.md#anchor)
    link_pattern = re.compile(r'\[([^\]]*)\]\(([^)]+\.md)(?:#[^)]*)?\)')

    for f in all_files:
        source_rel = path_to_rel[str(f)]
        content, _ = safe_read_md(f)
        if not content:
            continue

        for match in link_pattern.finditer(content):
            link_text = match.group(1)
            link_target = match.group(2)

            # 解析相对路径为目标文件的绝对路径
            target_abs = (f.parent / link_target).resolve()
            target_str = str(target_abs)

            if target_str in path_to_rel:
                target_rel = path_to_rel[target_str]
                if target_rel not in backlinks:
                    backlinks[target_rel] = []
                backlinks[target_rel].append((source_rel, link_text))

    if not inject:
        # 打印反向链接报告
        print("=" * 60)
        print("  反向链接报告（哪些文件引用了本文件）")
        print("=" * 60)

        # 按引用数量排序
        sorted_targets = sorted(backlinks.items(), key=lambda x: -len(x[1]))

        for target, sources in sorted_targets:
            print(f"\n📄 {target}")
            print(f"   被 {len(sources)} 个文件引用:")
            for src, text in sources:
                print(f"   ← {src}  ({text})")

        print(f"\n{'=' * 60}")
        print(f"  总计: {len(backlinks)} 个文件有入链")
        print(f"  文件总数: {len(all_files)}")
        print(f"  孤立文件（无入链）: {len(all_files) - len(backlinks)}")
        print("=" * 60)

        if len(all_files) > len(backlinks):
            print("\n📌 无入链的文件（可能缺少交叉引用）:")
            for f in sorted(all_files):
                rel = path_to_rel[str(f)]
                if rel not in backlinks:
                    print(f"   - {rel}")

    else:
        # 注入模式：向每个文件添加或更新"被引用"区块
        updated = 0
        for f in all_files:
            rel = path_to_rel[str(f)]
            if rel not in backlinks:
                continue

            content, _ = safe_read_md(f)
            if not content:
                continue

            sources = backlinks[rel]
            # 去重（同一源文件的多个链接合并）
            seen_sources = set()
            unique_sources = []
            for src, text in sources:
                if src not in seen_sources:
                    seen_sources.add(src)
                    unique_sources.append((src, text))

            # 构建反向链接区块
            backlink_section = "\n\n---\n\n## 📎 被以下章节引用\n\n"
            for src, text in unique_sources:
                # 计算从当前文件到源文件的相对路径
                try:
                    src_path = ROOT / src
                    link = os.path.relpath(src_path, f.parent).replace("\\", "/")
                except (ValueError, OSError):
                    link = src  # fallback：路径在不同盘符下可能无法计算相对路径
                backlink_section += f"- [{text}]({link})\n"

            # 检查是否已有反向链接区块
            existing_pattern = r'\n\n---\n\n## 📎 被以下章节引用\n\n.*'
            if re.search(existing_pattern, content, re.DOTALL):
                # 替换已有区块
                content = re.sub(existing_pattern, backlink_section, content, flags=re.DOTALL)
            else:
                # 追加
                content = content.rstrip() + backlink_section

            f.write_text(content, encoding="utf-8")
            updated += 1

        print(f"✅ 反向链接已注入 {updated} 个文件")
        print(f"   (每个文件末尾增加了 '📎 被以下章节引用' 区块)")

    return backlinks


# ============================================================
# 第 7 部分：一键发布
# ============================================================





# ============================================================
# CLI 入口
# ============================================================

def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return

    mode = sys.argv[1]

    if mode == "topic":
        topics = sys.argv[2:]
        files = assemble_topic(topics)
        if files:
            assemble_files(files)

    elif mode == "depth":
        max_depth = int(sys.argv[2]) if len(sys.argv) > 2 else 3
        files = assemble_depth(max_depth)
        if files:
            assemble_files(files)

    elif mode == "path":
        node_path = sys.argv[2]
        files = assemble_path(node_path)
        if files:
            assemble_files(files)

    elif mode == "full":
        output = sys.argv[2] if len(sys.argv) > 2 else None
        files = assemble_full()
        lines = assemble_files(files, output)
        if output:
            print(f"✅ 完整报告已生成: {output} ({lines} 行)")
        else:
            print(f"\n[总计 {len(files)} 个文件, {lines} 行]", file=sys.stderr)

    elif mode == "status":
        show_status()

    elif mode == "stats":
        show_outline_stats()

    elif mode == "suggest-splits":
        suggest_splits()

    elif mode == "index":
        generate_index()

    elif mode == "manifest":
        import json as _json
        print(_json.dumps(build_manifest(), ensure_ascii=False, indent=2))

    elif mode == "backlinks":
        inject = "--inject" in sys.argv
        generate_backlinks(inject=inject)

    else:
        print(f"未知模式: {mode}", file=sys.stderr)
        print(__doc__)


if __name__ == "__main__":
    main()
