#!/usr/bin/env python3
"""
内部链接验证器 — 检查 Markdown 文件中的本地链接和锚点有效性。
零依赖，仅需 Python 3 标准库。

用法:
  python check_links.py              # 检查所有文件
  python check_links.py --strict     # 内部链接遇错即退出非零
  python check_links.py --external   # 额外抽查外部 URL（curl，8 并发）
  python check_links.py --json       # JSON 格式输出
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).parent
EXIT_CODE = 0


def source_markdown_files():
    """Return canonical Markdown sources, excluding generated publication copies."""
    files = []
    for path in ROOT.rglob("*.md"):
        rel_text = str(path.relative_to(ROOT)).replace("\\", "/")
        if any(part in rel_text for part in (
            "site/src", "site/book", "reports/split", "node_modules", ".git"
        )):
            continue
        if path.name == "研究报告-pdf-ready.md":
            continue
        files.append(path)
    return sorted(files)


def mask_code(text):
    """Mask fenced and inline code while preserving offsets for line reporting."""
    masked = []
    in_fence = False
    fence_marker = None

    for line in text.splitlines(keepends=True):
        stripped = line.lstrip()
        marker = stripped[:3] if stripped.startswith(("```", "~~~")) else None

        if marker and (not in_fence or marker == fence_marker):
            in_fence = not in_fence
            fence_marker = marker if in_fence else None
            masked.append("".join("\n" if ch == "\n" else " " for ch in line))
            continue

        if in_fence:
            masked.append("".join("\n" if ch == "\n" else " " for ch in line))
            continue

        masked.append(re.sub(r'`[^`\n]*`', lambda m: " " * len(m.group(0)), line))

    return "".join(masked)


def extract_links(filepath):
    """从 Markdown 文件中提取所有本地链接（跳过代码块和内联代码）"""
    text = filepath.read_text(encoding="utf-8")
    links = []

    cleaned = mask_code(text)

    # [text](path.md) 或 [text](path.md#anchor)
    # 允许 URL 内出现一层括号（如 .../section-1202(b)-theory.pdf）
    for m in re.finditer(r'\[([^\]]*)\]\(((?:[^()\s]|\([^()\s]*\))+)\)', cleaned):
        target = m.group(2)
        # 跳过外部 URL
        if target.startswith(("http://", "https://", "mailto:", "#")):
            if target.startswith("#"):
                links.append(("anchor", target[1:], m.group(1), m.start()))
            continue
        # 跳过纯锚点
        if not target or target.startswith("?"):
            continue
        links.append(("file", target, m.group(1), m.start()))

    # [[wiki-link]] 或 [[path|alias]]（跳过代码块中的）
    for m in re.finditer(r'\[\[([^\]|]+)(?:\|[^\]]+)?\]\]', cleaned):
        target = m.group(1).strip()
        if target.startswith(("http://", "https://")):
            continue
        links.append(("wiki", target, m.group(0), m.start()))

    return links


def get_headings(filepath):
    """提取文件中所有标题的 anchor"""
    text = filepath.read_text(encoding="utf-8")
    headings = set()
    for m in re.finditer(r'^#{1,6}\s+(.+)$', text, re.MULTILINE):
        title = m.group(1).strip()
        # 生成 GitHub 风格的 anchor
        anchor = title.lower()
        anchor = re.sub(r'[^\w\s一-鿿-]', '', anchor)
        anchor = re.sub(r'\s+', '-', anchor)
        headings.add(anchor)
    return headings


def resolve_link(filepath, link_type, target):
    """解析链接目标是否存在"""
    basedir = filepath.parent

    if link_type == "wiki":
        # [[01-需求工程]] → topics/01-需求工程/README.md
        candidates = [
            ROOT / f"{target}.md",
            ROOT / f"topics/{target}/README.md",
            ROOT / f"topics/{target}.md",
        ]
        # Also try fuzzy match in topics/
        for d in (ROOT / "topics").iterdir() if (ROOT / "topics").exists() else []:
            if d.is_dir() and target in d.name:
                candidates.append(d / "README.md")
        for c in candidates:
            if c.exists():
                return True, str(c.relative_to(ROOT))
        return False, None

    elif link_type == "file":
        # [text](./path/to/file.md) or [text](../file.md)
        parts = target.split("#", 1)
        file_part = parts[0]
        anchor_part = parts[1] if len(parts) > 1 else None

        target_path = (basedir / file_part).resolve()
        try:
            target_path.relative_to(ROOT.resolve())
        except ValueError:
            return None, None  # 不在项目内的链接跳过

        if not target_path.exists():
            return False, None

        if anchor_part:
            headings = get_headings(target_path)
            if anchor_part not in headings:
                return False, f"anchor '#{anchor_part}' not found"
        return True, str(target_path.relative_to(ROOT))

    elif link_type == "anchor":
        headings = get_headings(filepath)
        if target not in headings:
            return False, f"anchor '#{target}' not found in same file"
        return True, None

    return None, None


# ============================================================
# 外部链接抽查（--external）
# ============================================================

EXTERNAL_TIMEOUT = 10
EXTERNAL_WORKERS = 8
# 这些状态码视为「目标存活但不欢迎探测」，不算死链
BLOCKED_CODES = {401, 402, 403, 418, 429, 999}


def collect_external_links():
    """收集所有外部 http(s) 链接及其出现位置。"""
    urls = {}

    for md_file in source_markdown_files():
        text = mask_code(md_file.read_text(encoding="utf-8"))
        for m in re.finditer(r'\[[^\]]*\]\((https?://(?:[^()\s]|\([^()\s]*\))+)\)', text):
            url = m.group(1).rstrip('.,;')
            urls.setdefault(url, []).append(str(md_file.relative_to(ROOT)))
    return urls


def probe_external(url):
    """用 curl 探测单个外部链接，返回 (状态码, 是否算死链)。"""
    import subprocess
    try:
        result = subprocess.run(
            ["curl", "-sS", "-o", "/dev/null", "-L", "-m", str(EXTERNAL_TIMEOUT),
             "-A", ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                    "AppleWebKit/537.36 (KHTML, like Gecko) "
                    "Chrome/158.0.0.0 Safari/537.36"),
             "-H", "Accept: text/html,application/xhtml+xml,application/pdf,*/*",
             "-w", "%{http_code}", url],
            capture_output=True, text=True, timeout=EXTERNAL_TIMEOUT + 5,
        )
        code = (result.stdout or "").strip()
        if code.isdigit():
            code = int(code)
            if code == 0:
                # 并发下偶发连接失败：重试一次，避免把慢站误判为死链
                import time
                time.sleep(1.5)
                result = subprocess.run(
                    ["curl", "-sS", "-o", "/dev/null", "-L", "-m", str(EXTERNAL_TIMEOUT),
                     "-A", ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                            "AppleWebKit/537.36 (KHTML, like Gecko) "
                            "Chrome/158.0.0.0 Safari/537.36"),
                     "-w", "%{http_code}", url],
                    capture_output=True, text=True, timeout=EXTERNAL_TIMEOUT + 5,
                )
                retry = (result.stdout or "").strip()
                if retry.isdigit():
                    code = int(retry)
                    if 200 <= code < 400 or code in BLOCKED_CODES:
                        return code, False
                return 0, True
            if 200 <= code < 400:
                return code, False
            if code in BLOCKED_CODES:
                return code, False      # 被反爬拦截，链接可能仍然有效
            return code, True           # 404 / 410 / 5xx
        return None, True
    except Exception:
        return None, True


def check_external(strict):
    """抽查外部链接，返回死链列表。"""
    from concurrent.futures import ThreadPoolExecutor
    urls = collect_external_links()
    if not urls:
        print("（未发现外部链接）")
        return []

    dead = []
    with ThreadPoolExecutor(max_workers=EXTERNAL_WORKERS) as pool:
        futures = {pool.submit(probe_external, u): u for u in urls}
        for future in futures:
            url = futures[future]
            code, is_dead = future.result()
            if is_dead:
                dead.append({"url": url, "code": code, "where": urls[url][:3], "count": len(urls[url])})

    print(f"\n外部链接: 共 {len(urls)} 个唯一 URL，疑似失效 {len(dead)} 个")
    for d in sorted(dead, key=lambda x: (x["code"] is None, str(x["url"]))):
        print(f"  [{d['code']}] {d['url']}")
        print(f"        出现 {d['count']} 次，如 {', '.join(d['where'])}")
    if dead:
        EXIT_CODE_LOCAL = 1
        if strict:
            sys.exit(1)
    return dead


def main():
    global EXIT_CODE
    strict = "--strict" in sys.argv
    json_out = "--json" in sys.argv
    run_external = "--external" in sys.argv

    total_links = 0
    broken = []

    for md_file in source_markdown_files():
        rel = md_file.relative_to(ROOT)
        links = extract_links(md_file)

        for link_type, target, label, pos in links:
            total_links += 1
            status, detail = resolve_link(md_file, link_type, target)

            if status is False:
                # 获取行号
                text = md_file.read_text(encoding="utf-8")
                line_num = text[:pos].count("\n") + 1
                entry = {
                    "file": str(rel),
                    "line": line_num,
                    "type": link_type,
                    "target": target,
                    "label": label,
                    "detail": detail,
                }
                broken.append(entry)

    if json_out:
        print(json.dumps({"total": total_links, "broken": len(broken), "links": broken},
                         ensure_ascii=False, indent=2))
    else:
        if broken:
            print(f"\n❌ {len(broken)} broken links found:\n")
            for b in broken:
                loc = f"{b['file']}:{b['line']}"
                detail = f" — {b['detail']}" if b.get('detail') else ""
                print(f"  {loc}")
                print(f"    [{b['type']}] {b['target']}{detail}")
                print(f"    text: \"{b['label'][:60]}\"")
                print()
            EXIT_CODE = 1
        else:
            print(f"✅ All {total_links} internal links valid")

    if run_external:
        check_external(strict)

    if strict:
        sys.exit(EXIT_CODE)


if __name__ == "__main__":
    main()
