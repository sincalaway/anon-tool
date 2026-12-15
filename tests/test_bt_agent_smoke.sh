#!/bin/bash
# 宝塔无面板受控端菜单：解析主控命令、菜单入口存在
set -u
ROOT=$(cd "$(dirname "$0")/.." && pwd)
fail=0
for f in "$ROOT/anon-tool.sh" "$ROOT/cn/anon-tool.sh"; do
	[ "$(grep -c 'm19. .*宝塔无面板受控端安装脚本' "$f")" -eq 3 ] || { echo "FAIL: $f 主菜单「其他」三种布局都应有 19"; fail=1; }
	grep -q '^  19) bt_agent_menu ;;$' "$f" || { echo "FAIL: $f 缺少主菜单 19 分支"; fail=1; }
	eval "$(sed -n '/^bt_agent_parse_monitor_input() {/,/^}/p' "$f")"
	check() {
		local got; got=$(bt_agent_parse_monitor_input "$1" | paste -sd' ')
		[ "$got" = "$2" ] || { echo "FAIL: [$1] => [$got] 期望 [$2]"; fail=1; }
	}
	check 'if [ -f /usr/bin/curl ];then curl -sSO https://download.bt.cn/install/btmonitoragent.sh;else wget -O btmonitoragent.sh https://download.bt.cn/install/btmonitoragent.sh;fi;bash btmonitoragent.sh https://192.168.1.100:806 2bf13044c5e1eafc' 'https://192.168.1.100:806 2bf13044c5e1eafc'
	check 'https://1.2.3.4:806/ abc123' 'https://1.2.3.4:806 abc123'
	check 'https://1.2.3.4:806' 'https://1.2.3.4:806 '
	bt_agent_parse_monitor_input 'hello world' >/dev/null && { echo "FAIL: 非法输入应失败"; fail=1; }
	bt_agent_parse_monitor_input 'https://1.2.3.4:806 ;rm' >/dev/null && { echo "FAIL: 非法密钥应失败"; fail=1; }
done
[ $fail -eq 0 ] && echo "PASS: bt agent menu"
exit $fail
