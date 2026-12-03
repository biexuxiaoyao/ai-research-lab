#!/usr/bin/env bash
# 质量门禁薄壳：真正的检查逻辑在独立工具链 mdtool 中。
#
# 解析顺序：$MDTOOL_HOME → ../active/python/md-toolkit → 已安装的 mdtool 包
#
# 用法:
#   ./check.sh            # 六层全跑
#   ./check.sh lint       # 仅结构检查
#   ./check.sh links      # 仅链接检查
#   ./check.sh claims     # 仅主张台账检查
#   ./check.sh assemble   # 仅装配验证
#   ./check.sh external   # 外部链接抽查（联网）
#   ./check.sh fix        # 自动修复可修复项

set -euo pipefail
cd "$(dirname "$0")"
ROOT="$(pwd)"

TOOLKIT="${MDTOOL_HOME:-$HOME/Projects/active/python/md-toolkit}"

if [ -d "$TOOLKIT/mdtool" ]; then
    export PYTHONPATH="$TOOLKIT${PYTHONPATH:+:$PYTHONPATH}"
elif python3 -c "import mdtool" >/dev/null 2>&1; then
    :
else
    echo "❌ 未找到 mdtool 工具链。" >&2
    echo "   请设置 MDTOOL_HOME，或安装：pip install -e <toolkit-dir>" >&2
    echo "   默认查找：$TOOLKIT" >&2
    exit 1
fi

exec python3 -m mdtool --root "$ROOT" check "${1:-all}"
