#!/usr/bin/env bash
# 启用仓库内的 git hooks。
#
# 用法：bash hooks/install.sh
#
# 为什么需要这一步：Git 默认从 .git/hooks 读取钩子，而那个目录不进版本库。
# 这里把 core.hooksPath 指向版本化的 hooks/，克隆后执行一次即可生效。

set -euo pipefail
cd "$(dirname "$0")/.."

git config core.hooksPath hooks
chmod +x hooks/pre-push

echo "✅ 已启用仓库钩子（core.hooksPath=hooks）"
echo "   推送前会运行 bash check.sh，失败则阻止推送"
echo "   临时绕过：git push --no-verify   或   SKIP_CHECKS=1 git push"
