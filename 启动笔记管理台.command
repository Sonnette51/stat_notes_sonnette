#!/bin/zsh
# 双击启动 Stat Hub 本地可视化笔记管理台
cd "$(dirname "$0")"

PORT=3847
URL="http://127.0.0.1:${PORT}"

# 如果管理台已在运行，直接打开浏览器
if lsof -iTCP:${PORT} -sTCP:LISTEN -t >/dev/null 2>&1; then
  echo "Stat Hub 管理台已在运行，正在打开浏览器..."
  open "${URL}"
  exit 0
fi

# 自动寻找 node
NODE_BIN="$(which node 2>/dev/null || echo /usr/local/bin/node)"
if [ ! -x "$NODE_BIN" ]; then
  if [ -x "/opt/homebrew/bin/node" ]; then
    NODE_BIN="/opt/homebrew/bin/node"
  else
    echo "未找到 Node.js，请先安装 Node.js。"
    read -k 1 "?按任意键退出..."
    exit 1
  fi
fi

echo "============================================"
echo "  Stat Hub · 清华统计系笔记可视化管理台"
echo "  地址: ${URL}"
echo "  关闭本终端窗口即可停止管理台服务"
echo "============================================"
echo ""

# 延迟 1 秒自动打开浏览器
(sleep 1 && open "${URL}") &

exec "$NODE_BIN" manager/server.js
