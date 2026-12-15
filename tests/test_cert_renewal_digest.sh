#!/bin/bash
# install_certbot 只接受固定摘要的 auto_cert_renewal.sh；仓库里的文件必须匹配，否则所有 Nginx/LDNMP 安装都会静默失败
ROOT=$(cd "$(dirname "$0")/.." && pwd)
d=$(sha256sum "$ROOT/auto_cert_renewal.sh" | awk '{print $1}')
grep -q "renewal_digest\" != $d" "$ROOT/anon-tool.sh" || { echo "FAIL: auto_cert_renewal.sh 摘要 $d 不在 install_certbot 白名单里"; exit 1; }
echo "PASS: cert renewal digest"
