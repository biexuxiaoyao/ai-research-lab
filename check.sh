#!/usr/bin/env bash
# ============================================================
# Markdown 质量管线 — 六层质量门禁
#
# 用法:
#   ./check.sh           # 运行全部检查
#   ./check.sh lint      # 仅结构检查
#   ./check.sh links     # 仅链接检查
#   ./check.sh claims    # 仅证据台账与隔离检查
#   ./check.sh assemble  # 仅装配验证
#   ./check.sh external  # 外部链接抽查（联网，默认不在 all 里跑）
#   ./check.sh fix       # 自动修复可修复的问题
# ============================================================
set -euo pipefail
cd "$(dirname "$0")"

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

PASS=0
FAIL=0

pass() { echo -e "${GREEN}✅ PASS${NC} $1"; PASS=$((PASS + 1)); }
fail() { echo -e "${RED}❌ FAIL${NC} $1"; FAIL=$((FAIL + 1)); }

summary() {
    echo ""
    echo "========================================"
    TOTAL=$((PASS + FAIL))
    if [ $FAIL -eq 0 ]; then
        echo -e "${GREEN}  All $TOTAL checks passed${NC}"
        echo "========================================"
        exit 0
    else
        echo -e "${RED}  $FAIL/$TOTAL checks failed${NC}"
        echo "========================================"
        exit 1
    fi
}

# ============================================================
# 第一层：结构 Lint
# ============================================================
run_lint() {
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "  第 1 层：结构 Lint (markdownlint)"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

    if command -v markdownlint-cli2 >/dev/null 2>&1; then
        LINT_CMD=(markdownlint-cli2)
    elif [ -x "node_modules/.bin/markdownlint-cli2" ]; then
        LINT_CMD=(node_modules/.bin/markdownlint-cli2)
    else
        fail "markdownlint — 未安装 markdownlint-cli2"
        return
    fi

    if "${LINT_CMD[@]}" \
        "topics/**/*.md" \
        "reports/*.md" \
        "!reports/研究报告-pdf-ready.md" \
        "!reports/研究报告-epub.md" \
        "docs/**/*.md" \
        "evidence/**/*.md" \
        "references/**/*.md" \
        "*.md" 2>&1; then
        pass "markdownlint — 结构规范"
    else
        fail "markdownlint — 结构问题（运行 './check.sh fix' 自动修复）"
    fi
}

# ============================================================
# 第二层：标题结构
# ============================================================
run_headings() {
    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "  第 2 层：标题结构 (check_headings.py)"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

    if python3 check_headings.py 2>&1; then
        pass "headings    — 标题层级有效"
    else
        fail "headings    — 存在标题层级问题"
    fi
}

# ============================================================
# 第三层：链接检查
# ============================================================
run_links() {
    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "  第 3 层：链接检查 (check_links.py)"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

    if python3 check_links.py --strict 2>&1; then
        pass "check_links  — 内部链接有效"
    else
        fail "check_links  — 存在断链"
    fi
}

# ============================================================
# 第四层：锚点检查
# ============================================================
run_anchors() {
    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "  第 4 层：锚点检查 (check_anchors.py)"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

    if python3 check_anchors.py 2>&1; then
        pass "anchors     — 跨文档锚点有效"
    else
        fail "anchors     — 存在断锚点"
    fi
}

# ============================================================
# 第五层：证据台账与隔离检查
# ============================================================
run_claims() {
    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "  第 5 层：证据检查 (check_claims.py)"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

    if python3 check_claims.py 2>&1; then
        pass "claims      — 台账有效且隔离主张未回流"
    else
        fail "claims      — 台账或隔离规则存在问题"
    fi
}

# ============================================================
# 第六层：装配验证
# ============================================================
run_assemble() {
    echo ""
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "  第 6 层：装配验证 (assemble.py)"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

    # 全量装配到临时文件
    TMPFILE=$(mktemp "${TMPDIR:-/tmp}/assemble-check.XXXXXX")
    if python3 assemble.py full "$TMPFILE" 2>&1; then
        LINES=$(wc -l < "$TMPFILE")
        rm "$TMPFILE"
        pass "assemble   — 全量装配成功 ($LINES 行)"
    else
        rm -f "$TMPFILE"
        fail "assemble   — 装配失败"
    fi
}

# ============================================================
# 自动修复
# ============================================================
run_external() {
    echo -e "\n${YELLOW}[外部] 外部链接抽查（需联网）${NC}"
    if python3 check_links.py --external; then
        pass "外部链接"
    else
        fail "外部链接（存在疑似失效链接）"
    fi
}

run_fix() {
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    echo "  自动修复 (markdownlint --fix)"
    echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    npx markdownlint-cli2 --fix "topics/**/*.md" "reports/**/*.md" "docs/**/*.md" "evidence/**/*.md" "*.md" 2>&1 || true
    echo "Done. Run './check.sh' to verify."
}

# ============================================================
# 主入口
# ============================================================
case "${1:-all}" in
    lint)
        run_lint
        summary
        ;;
    links)
        run_links
        summary
        ;;
    headings)
        run_headings
        summary
        ;;
    anchors)
        run_anchors
        summary
        ;;
    claims)
        run_claims
        summary
        ;;
    assemble)
        run_assemble
        summary
        ;;
    external)
        run_external
        summary
        ;;
    fix)
        run_fix
        ;;
    all|*)
        run_lint
        run_headings
        run_links
        run_anchors
        run_claims
        run_assemble
        summary
        ;;
esac
