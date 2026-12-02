#!/bin/zsh
cd -- "${0:A:h}"
PORT=4191
URL="http://127.0.0.1:${PORT}/"
if curl --fail --silent --output /dev/null "$URL"; then
  print "方案11 预览已在运行：$URL"
  open "$URL"
  read '?按回车关闭此窗口。'
else
  print "正在启动方案11 · Influx 预览：$URL"
  print '保留此窗口；按 Control+C 停止预览。'
  exec python3 serve-preview.py --port "$PORT"
fi
