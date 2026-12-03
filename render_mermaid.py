#!/usr/bin/env python3
"""把 Markdown 中的 ```mermaid 代码块预渲染成 PNG。

用途：ePub / PDF 等不执行 JavaScript 的格式里，mermaid 图只会显示成源码文本。
本脚本用 mermaid-cli（mmdc）+ 系统 Chrome 把每张图渲染成 PNG，并把代码块替换为图片引用。

用法:
    python3 render_mermaid.py <input.md> [output.md] [--assets DIR] [--scale 2] [--limit N]

约定:
    - 相同内容的代码块只渲染一次（按内容去重）
    - 渲染失败时先尝试把 ASCII 双引号替换成单引号重试（mermaid 标签内不能出现裸双引号）
    - 仍失败则保留原始代码块，并在结尾报告失败位置，不静默丢弃

依赖:
    npm install --no-save @mermaid-js/mermaid-cli
    系统需有 Chrome / Chromium（自动探测常见路径）
"""

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MMDC = ROOT / "node_modules" / ".bin" / "mmdc"

BLOCK_RE = re.compile(r"^```mermaid\s*\n(.*?)^```\s*$", re.M | re.S)

CHROME_CANDIDATES = [
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
    "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe",
    "C:\\Program Files (x86)\\Google\\Chrome\\Application\\chrome.exe",
]


def find_chrome():
    for path in CHROME_CANDIDATES:
        if os.path.exists(path):
            return path
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser"):
        found = shutil.which(name)
        if found:
            return found
    return None


def write_puppeteer_config(tmpdir):
    chrome = find_chrome()
    if chrome is None:
        return None
    cfg = {"executablePath": chrome, "args": ["--no-sandbox", "--disable-gpu"]}
    path = Path(tmpdir) / "puppeteer.json"
    path.write_text(json.dumps(cfg), encoding="utf-8")
    return path


def candidates(source):
    """按「最小改动优先」的顺序给出清洗候选，逐个尝试直到渲染成功。

    已知需要清洗的写法：
      1. 标签内裸双引号（flowchart 节点文本里出现 " 会破坏解析）
      2. mindmap 节点文本里的 [[双向链接]]（方括号被当成节点形状语法）
      3. mindmap 节点文本里的 <br/>（mindmap 不支持 HTML 换行）
    """
    yield source, None
    s1 = source.replace('"', "'")
    if s1 != source:
        yield s1, "quotes"
    s2 = s1.replace("[[", "［").replace("]]", "］")
    if s2 != s1:
        yield s2, "brackets"
    if source.lstrip().startswith(("mindmap", "mindmap\n")):
        s3 = s2.replace("<br/>", " ").replace("<br>", " ")
        if s3 != s2:
            yield s3, "mindmap"


def render_one(source, out_png, puppeteer_cfg, scale, workdir):
    """渲染单个图，成功返回 True。失败时按候选清洗方案自动重试。"""
    mmd = Path(workdir) / (out_png.stem + ".mmd")
    mmd.write_text(source, encoding="utf-8")

    def run(src_path):
        cmd = [str(MMDC), "-i", str(src_path), "-o", str(out_png), "-b", "white"]
        if out_png.suffix.lower() == ".png":
            cmd += ["-s", str(scale)]
        if puppeteer_cfg is not None:
            cmd += ["-p", str(puppeteer_cfg)]
        return subprocess.run(cmd, capture_output=True, text=True, timeout=180)

    last = None
    for candidate, note in candidates(source):
        mmd.write_text(candidate, encoding="utf-8")
        last = run(mmd)
        if last.returncode == 0 and out_png.exists():
            return True, note

    err = (last.stderr or last.stdout or "").strip().splitlines() if last else []
    return False, (err[-6:] if err else ["unknown error"])


def main():
    ap = argparse.ArgumentParser(description="把 mermaid 代码块渲染成 PNG 并替换引用")
    ap.add_argument("input")
    ap.add_argument("output", nargs="?")
    ap.add_argument("--assets", default=None, help="图片输出目录（默认：输出文件同级的 <name>-assets）")
    ap.add_argument("--scale", type=float, default=2, help="渲染倍率，默认 2")
    ap.add_argument("--limit", type=int, default=0, help="只处理前 N 张（调试用）")
    ap.add_argument("--format", choices=("png", "svg"), default="png",
                    help="输出格式：png（ePub 兼容性好）或 svg（矢量，适合 HTML/PDF）")
    args = ap.parse_args()

    src_path = Path(args.input)
    out_path = Path(args.output) if args.output else src_path
    assets = Path(args.assets) if args.assets else out_path.parent / (out_path.stem + "-assets")

    if not MMDC.exists():
        print("[ERROR] 未找到 mermaid-cli，请先运行：npm install --no-save @mermaid-js/mermaid-cli",
              file=sys.stderr)
        return 2

    text = src_path.read_text(encoding="utf-8")
    blocks = list(BLOCK_RE.finditer(text))
    if not blocks:
        print("（没有 mermaid 代码块，跳过）")
        return 0

    assets.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="mmdc-") as tmpdir:
        puppeteer_cfg = write_puppeteer_config(tmpdir)
        if puppeteer_cfg is None:
            print("[WARN] 未找到 Chrome/Chromium，mmdc 可能无法启动", file=sys.stderr)

        rendered = {}      # 内容哈希 → 图片文件名
        failures = []
        sanitized = 0

        for idx, m in enumerate(blocks, 1):
            if args.limit and idx > args.limit:
                break
            source = m.group(1).strip()
            digest = hashlib.sha1(source.encode("utf-8")).hexdigest()[:12]
            if digest in rendered:
                continue
            name = f"mermaid-{len(rendered) + 1:02d}-{digest}.{args.format}"
            out_png = assets / name
            ok, note = render_one(source, out_png, puppeteer_cfg, args.scale, tmpdir)
            if ok:
                rendered[digest] = name
                if note:
                    sanitized += 1
                print(f"  ✅ 图 {idx}: {name}")
            else:
                failures.append((idx, m.start(), note))
                print(f"  ❌ 图 {idx}: 渲染失败", file=sys.stderr)

    # 替换为图片引用（相对输出文件所在目录）
    def repl(m):
        source = m.group(1).strip()
        digest = hashlib.sha1(source.encode("utf-8")).hexdigest()[:12]
        name = rendered.get(digest)
        if not name:
            return m.group(0)
        rel = os.path.relpath(assets / name, out_path.parent)
        return f"![Mermaid 图]({rel})"

    new_text = BLOCK_RE.sub(repl, text)
    out_path.write_text(new_text, encoding="utf-8")

    print(f"\n渲染完成：{len(rendered)} 张唯一图（语法清洗 {sanitized} 张），失败 {len(failures)} 张")
    if failures:
        for idx, pos, err in failures:
            line = text[:pos].count("\n") + 1
            print(f"  图 {idx}（第 {line} 行）: {err}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
