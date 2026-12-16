#!/bin/bash
# 哪吒专用反代：校验 gRPC / WebSocket 路由注入、Host 原样转发、真实 IP 头
ROOT=$(cd "$(dirname "$0")/.." && pwd)
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
eval "$(sed -n '/^anon_nezha_proxy_patch_conf() {/,/^}/p' "$ROOT/anon-tool.sh")"
conf="$tmp/site.conf"
cp "$ROOT/tests/fixtures/reverse-proxy-backend.conf" "$conf"
sed -i 's/backend_yuming_com/backend_TEST/g; s/yuming.com/nz.example.com/g; s/# 动态添加/    server 127.0.0.1:8008;/; /remote_addr/d' "$conf"
anon_nezha_proxy_patch_conf "$conf" backend_TEST || { echo "FAIL: patch"; exit 1; }
fail=0
chk() { grep -qE "$1" "$conf" || { echo "FAIL: 缺少 $1"; fail=1; }; }
chk 'location \^~ /proto\.NezhaService/'
chk 'grpc_pass grpc://backend_TEST_grpc;'
chk 'upstream backend_TEST_grpc \{'
chk 'location ~\* \^/api/v1/ws/\(server\|terminal\|file\)'
chk 'grpc_set_header nz-realip \$anon_nz_realip;'
chk 'set \$anon_nz_realip \$remote_addr;'
chk 'proxy_read_timeout +3600s;'
grep -qE 'proxy_set_header +Host \$host;' "$conf" && { echo "FAIL: 仍有 Host \$host"; fail=1; }
[ "$(grep -c 'proto.NezhaService' "$conf")" = 1 ] || { echo "FAIL: gRPC 路由数量不对"; fail=1; }
# 重复执行不应再次注入
anon_nezha_proxy_patch_conf "$conf" backend_TEST
[ "$(grep -c 'proto.NezhaService' "$conf")" = 1 ] || { echo "FAIL: 重复注入"; fail=1; }
# gRPC 路由必须在 location / 之前
[ "$(grep -n 'proto.NezhaService' "$conf" | cut -d: -f1)" -lt "$(grep -n 'location / {' "$conf" | cut -d: -f1)" ] || { echo "FAIL: 顺序"; fail=1; }
if command -v nginx >/dev/null 2>&1; then
	sed -e '/include \/etc\/nginx\/conf.d\/waf/d; /quic/d; /add_header_inherit/d; /proxy_cache /d; /aio threads/d; /proxy_cache_path/d' \
	    -e "s#/etc/nginx/certs/nz.example.com_cert.pem#$tmp/c.pem#; s#/etc/nginx/certs/nz.example.com_key.pem#$tmp/k.pem#" "$conf" > "$tmp/s.conf"
	openssl req -x509 -newkey rsa:2048 -nodes -subj /CN=nz -keyout "$tmp/k.pem" -out "$tmp/c.pem" -days 1 >/dev/null 2>&1
	printf 'pid %s/n.pid;\nerror_log %s/e.log;\nevents{}\nhttp{\nhttp2 on;\naccess_log off;\nmap $http_upgrade $connection_upgrade { default upgrade; "" close; }\ninclude %s/s.conf;\n}\n' "$tmp" "$tmp" "$tmp" > "$tmp/n.conf"
	nginx -t -c "$tmp/n.conf" -p "$tmp" >/dev/null 2>"$tmp/t.log"; grep -q "syntax is ok" "$tmp/t.log" || { echo "FAIL: nginx -t"; cat "$tmp/t.log"; fail=1; }
fi
[ $fail = 0 ] && echo "PASS: nezha proxy patch"
exit $fail
