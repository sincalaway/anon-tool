#!/bin/bash
# socks5一键部署（菜单 9 → 8）冒烟测试：语法、菜单接线、命名冲突、配置读写、Dante 配置校验
# 用法：bash tests/test_oci_socks5_smoke.sh   （设置 DANTED=/path/to/danted 可额外校验生成的 Dante 配置）
set -euo pipefail

project_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
scripts=(anon-tool.sh cn/anon-tool.sh en/anon-tool.sh jp/anon-tool.sh kr/anon-tool.sh tw/anon-tool.sh)
start_marker='^# ==================== anon-tool: socks5一键部署'
end_marker='^# ==================== anon-tool: 甲骨文多IP SOCKS5 出口 结束'
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT

fail() { echo "FAIL: $*" >&2; exit 1; }

extract_block() { awk -v s="$start_marker" -v e="$end_marker" '$0 ~ s {p=1} p {print} $0 ~ e {exit}' "$1"; }

# 1. 语法 + 菜单接线 + 各语言版本模块一致
extract_block "$project_root/anon-tool.sh" > "$tmp/block.sh"
[ -s "$tmp/block.sh" ] || fail "module block not found"
for f in "${scripts[@]}"; do
	path="$project_root/$f"
	bash -n "$path" || fail "syntax $f"
	grep -qF '"${gl_kjlan}8." "socks5一键部署 ${gl_huang}★${gl_bai}"' "$path" || fail "menu item missing in $f"
	grep -qE '^[[:space:]]+oci_socks_menu$' "$path" || fail "menu dispatch missing in $f"
	extract_block "$path" | cmp -s - "$tmp/block.sh" || fail "module differs in $f"
	# 每个 oci_socks_ 函数只定义一次
	dup=$(grep -oE '^oci_socks_[a-z_]+\(\)' "$path" | sort | uniq -d)
	[ -z "$dup" ] || fail "duplicate functions in $f: $dup"
done

# 2. 模块里定义的函数名不得与主脚本其他函数重名；不得覆盖主脚本已有的全局变量
main_wo_block="$tmp/main.sh"
awk -v s="$start_marker" -v e="$end_marker" '$0 ~ s {skip=1} !skip {print} $0 ~ e {skip=0}' "$project_root/anon-tool.sh" > "$main_wo_block"
while read -r fn; do
	grep -qE "^[[:space:]]*(function[[:space:]]+)?${fn}[[:space:]]*\(\)" "$main_wo_block" && fail "function name collision: $fn"
done < <(grep -oE '^[a-z_]+\(\)' "$tmp/block.sh" | tr -d '()')
grep -qE '(^|[^_A-Z])OCI_SOCKS_' "$main_wo_block" && fail "OCI_SOCKS_ variables used outside module"
grep -qE '^[[:space:]]*set -e' "$tmp/block.sh" && fail "module must not enable set -e"
grep -qE '(^|[;&|[:space:]])install -m' "$tmp/block.sh" && fail "module must not call coreutils install (shadowed by script function)"
grep -qE '^[[:space:]]*umask ' "$tmp/block.sh" && fail "module must not change the shell umask globally"
# 主脚本的 systemctl()/restart()/status()/enable() 是只传两个参数的包装，模块必须走 oci_socks_systemctl
grep -vE '^[[:space:]]*#' "$tmp/block.sh" | sed -E 's/oci_socks_systemctl [a-z-]+//g' | grep -E '(^|[;&|[:space:](])(systemctl|restart|status|enable)[[:space:]]' | grep -vE 'command systemctl|ufw status' && fail "module calls a shadowed systemctl/restart/status/enable"

# 3. 加载模块（用桩函数替代主脚本依赖）并测试纯函数
gl_hong=''; gl_lv=''; gl_huang=''; gl_bai=''; gl_kjlan=''; gl_hui=''; ANON_PS='> '
anon_line() { :; }; anon_title() { :; }; anon_items() { :; }
send_stats() { :; }; install() { :; }; save_iptables_rules() { :; }; root_use() { :; }
set +u
# shellcheck disable=SC1090
source "$tmp/block.sh"
set -u

mkdir -p "$tmp/bin"; printf '#!/bin/sh\necho "$#:$*"\n' > "$tmp/bin/systemctl"; chmod +x "$tmp/bin/systemctl"
systemctl() { /bin/false; }   # 模拟主脚本的两参数包装
[ "$(PATH="$tmp/bin:$PATH" oci_socks_systemctl is-active --quiet danted)" = "3:is-active --quiet danted" ] || fail "systemctl wrapper args"
[ "$(PATH="$tmp/bin:$PATH" oci_socks_systemctl daemon-reload)" = "1:daemon-reload" ] || fail "daemon-reload args"
unset -f systemctl
for ip in 10.0.0.2 192.168.1.255 0.0.0.0; do oci_socks_is_ipv4 "$ip" || fail "ipv4 rejected $ip"; done
for ip in 256.0.0.1 10.0.0 a.b.c.d "10.0.0.1 "; do oci_socks_is_ipv4 "$ip" && fail "ipv4 accepted $ip"; done
oci_socks_is_port 1080 || fail "port 1080"
for p in 0 65536 abc; do oci_socks_is_port "$p" && fail "port accepted $p"; done
[ "$(oci_socks_urlencode 'p@ss:w/d#中 x')" = 'p%40ss%3Aw%2Fd%23%E4%B8%AD%20x' ] || fail "urlencode"

# 输入兼容逗号/中文逗号/顿号/分号；选 IP 时输错可重输
[ "$(oci_socks_split '10.0.0.13,10.0.0.124，10.0.0.120、10.0.0.5; 10.0.0.6')" = "10.0.0.13 10.0.0.124 10.0.0.120 10.0.0.5 10.0.0.6" ] || fail "split"
[ "$(oci_socks_split '*')" = '*' ] || fail "split globbed"
oci_socks_primary_ip() { echo 10.0.0.193; }; oci_socks_iface_ips() { echo 10.0.0.193; }; OCI_SOCKS_IFACE=ens3
oci_socks_select_ips >/dev/null <<< '10.0.0.13,10.0.0.124,10.0.0.120' || fail "comma ip input"
[ "${OCI_SOCKS_IPS[*]}" = "10.0.0.13 10.0.0.124 10.0.0.120" ] || fail "comma ip parse"
oci_socks_select_ips >/dev/null <<< $'10.0.0.999\n10.0.0.13 10.0.0.13' || fail "retry after invalid ip"
[ "${OCI_SOCKS_IPS[*]}" = "10.0.0.13" ] || fail "retry/dedupe"
oci_socks_select_ips >/dev/null <<< $'x\ny\nz' && fail "should give up after 3 tries"

# 配置读写往返，权限 600，不执行配置中的命令
OCI_SOCKS_CONF="$tmp/new.conf"; OCI_SOCKS_LEGACY_CONF="$tmp/legacy.conf"
OCI_SOCKS_IFACE=ens3; OCI_SOCKS_USER=socks; OCI_SOCKS_PORT=2080
OCI_SOCKS_IPS=(10.0.0.2 10.0.0.3); OCI_SOCKS_ALLOW="1.2.3.4 5.6.7.0/24"; OCI_SOCKS_PUBLIC="10.0.0.2=1.1.1.1"
oci_socks_save
[ "$(stat -c %a "$OCI_SOCKS_CONF")" = 600 ] || fail "config mode"
OCI_SOCKS_IPS=(); OCI_SOCKS_PORT=""; OCI_SOCKS_ALLOW=""
oci_socks_load || fail "load new config"
[ "${OCI_SOCKS_IPS[*]}" = "10.0.0.2 10.0.0.3" ] && [ "$OCI_SOCKS_PORT" = 2080 ] && [ "$OCI_SOCKS_ALLOW" = "1.2.3.4 5.6.7.0/24" ] || fail "config roundtrip"

# 兼容原独立脚本的旧配置格式
rm -f "$OCI_SOCKS_CONF"
printf 'IFACE=ens3\nSOCKS_USER=money\nPORT=1080\nPRIVATE_IPS="10.0.0.5 10.0.0.6"\nX=$(touch %s/pwned)\n' "$tmp" > "$OCI_SOCKS_LEGACY_CONF"
oci_socks_load || fail "load legacy config"
[ "$OCI_SOCKS_USER" = money ] && [ "${OCI_SOCKS_IPS[1]}" = 10.0.0.6 ] || fail "legacy fields"
[ -e "$tmp/pwned" ] && fail "config executed code"

# 部署完成后自动出节点：设置密码（两次确认）→ 自动探测公网IP → 输出链接，密码不落盘
chpasswd() { cat > "$tmp/chpasswd.in"; }
oci_socks_set_pass socks 0 <<< $'p@ss:1\nwrong\np@ss:1\np@ss:1' >/dev/null || fail "set_pass retry"
[ "$OCI_SOCKS_PASS" = 'p@ss:1' ] && [ "$(cat "$tmp/chpasswd.in")" = 'socks:p@ss:1' ] || fail "set_pass value"
oci_socks_set_pass socks 1 <<< '' >/dev/null && [ -z "$OCI_SOCKS_PASS" ] || fail "keep old password"
OCI_SOCKS_PASS='p@ss:1'
OCI_SOCKS_CONF="$tmp/auto.conf"; OCI_SOCKS_IFACE=ens3; OCI_SOCKS_USER=socks; OCI_SOCKS_PORT=1080
OCI_SOCKS_IPS=(10.0.0.13 10.0.0.124); OCI_SOCKS_ALLOW=all; OCI_SOCKS_PUBLIC=""; oci_socks_save
oci_socks_probe() { case "$1" in 10.0.0.13) echo 129.1.1.1 ;; 10.0.0.124) echo 129.2.2.2 ;; esac; }
out=$(oci_socks_links auto </dev/null) || fail "auto links"
grep -qx 'socks5://socks:p%40ss%3A1@129.1.1.1:1080#OCI-SOCKS-1' <<< "$out" || fail "auto socks5 link 1"
grep -qx 'socks5://socks:p%40ss%3A1@129.2.2.2:1080#OCI-SOCKS-2' <<< "$out" || fail "auto socks5 link 2"
grep -q "^socks://$(printf 'socks:p@ss:1' | base64 -w0)@129.1.1.1:1080" <<< "$out" || fail "v2rayN link"
grep -q 'p@ss' "$OCI_SOCKS_CONF" && fail "password written to config"
grep -qx 'OCI_SOCKS_PUBLIC="10.0.0.13=129.1.1.1 10.0.0.124=129.2.2.2"' "$OCI_SOCKS_CONF" || fail "public map saved"
unset -f chpasswd oci_socks_probe

# 4. 生成 Dante 配置（有 danted 时做真实校验）
# 127.0.0.x 在任何机器上都可绑定，便于 danted -V 真实校验
OCI_SOCKS_DANTE_CONF="$tmp/danted.conf"; OCI_SOCKS_IPS=(127.0.0.2 127.0.0.3); OCI_SOCKS_PORT=1080; OCI_SOCKS_USER=socks
if [ -n "${DANTED:-}" ] && [ -x "$DANTED" ]; then
	danted() { "$DANTED" "$@"; }
	oci_socks_write_dante >/dev/null || fail "dante config rejected by danted"
else
	danted() { return 0; }
	oci_socks_write_dante >/dev/null || fail "write dante config"
	echo "SKIP: danted not available, config syntax not verified by Dante"
fi
grep -qx 'internal: 127.0.0.3 port = 1080' "$OCI_SOCKS_DANTE_CONF" || fail "internal line"
grep -qx 'external: 127.0.0.2' "$OCI_SOCKS_DANTE_CONF" || fail "external line"
grep -qx 'external.rotation: same-same' "$OCI_SOCKS_DANTE_CONF" || fail "rotation"
grep -qE '^[[:space:]]+user: socks$' "$OCI_SOCKS_DANTE_CONF" || fail "user restriction"

# 5. 子菜单读到 EOF 时应退出，不能空转刷屏
cat > "$tmp/menu.sh" <<'EOS'
gl_hong=''; gl_lv=''; gl_huang=''; gl_bai=''; gl_kjlan=''; gl_hui=''; ANON_PS='> '
anon_line(){ :; }; anon_title(){ :; }; anon_items(){ :; }; send_stats(){ :; }; root_use(){ :; }
clear(){ echo CLEAR; }; break_end(){ :; }
source "$1"; oci_socks_systemctl(){ return 1; }; oci_socks_menu
EOS
n=$(timeout 3 bash "$tmp/menu.sh" "$tmp/block.sh" </dev/null | grep -c CLEAR) || fail "menu loops on EOF"
[ "$n" -le 1 ] || fail "menu redraws on EOF ($n)"

echo "PASS: socks5一键部署 module smoke test"
