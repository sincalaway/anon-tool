#!/usr/bin/env python3
"""Rebrand a kejilion/sh checkout into anon-tool (sincalaway/anon-tool).

Usage: python3 rebrand.py <upstream_dir> <out_dir>
Re-runnable: run again on a fresh upstream checkout to sync new versions.
"""
import os, re, shutil, sys

SRC, DST = sys.argv[1], sys.argv[2]
OWNER_REPO = "sincalaway/anon-tool"
RAW = f"raw.githubusercontent.com/{OWNER_REPO}/main/"
NAME = "anon-tool"

LOGO_OLD = [
    'echo "╦╔═╔═╗ ╦╦╦  ╦╔═╗╔╗╔ ╔═╗╦ ╦"',
    'echo "╠╩╗║╣  ║║║  ║║ ║║║║ ╚═╗╠═╣"',
    'echo "╩ ╩╚═╝╚╝╩╩═╝╩╚═╝╝╚╝o╚═╝╩ ╩"',
]
LOGO_NEW = [
    'echo "╔═╗╔╗╔╔═╗╔╗╔   ╔╦╗╔═╗╔═╗╦  "',
    'echo "╠═╣║║║║ ║║║║───║ ║ ║║ ║║  "',
    'echo "╩ ╩╝╚╝╚═╝╝╚╝    ╩ ╚═╝╚═╝╩═╝"',
]

ABOUT_FUNC = f'''kejilion_Affiliates() {{
clear
echo "关于 {NAME}"
echo "------------------------"
echo -e "${{gl_kjlan}}项目地址: ${{gl_bai}}https://github.com/{OWNER_REPO}"
echo -e "${{gl_kjlan}}一键运行: ${{gl_bai}}bash <(curl -sL https://{RAW}{NAME}.sh)"
echo "------------------------"
echo "本项目基于 kejilion/sh (https://github.com/kejilion/sh) 修改，"
echo "遵循 Apache License 2.0 发布，原作者版权归 kejilion 所有。"
echo "------------------------"
echo ""
}}
'''

NODE_FUNC = r"""node_script_action() {
	# $1 名称  $2 安装命令  $3 卸载命令  $4 依赖
	local name="$1" install_cmd="$2" uninstall_cmd="$3" dep="${4:-curl}"
	while true; do
	  clear
	  echo -e "${gl_kjlan}${name}${gl_bai}"
	  echo -e "${gl_kjlan}------------------------"
	  echo -e "${gl_kjlan}1. ${gl_bai}安装 / 管理"
	  echo -e "${gl_kjlan}2. ${gl_bai}卸载"
	  echo -e "${gl_kjlan}------------------------"
	  echo -e "${gl_kjlan}0. ${gl_bai}返回上一级"
	  echo -e "${gl_kjlan}------------------------${gl_bai}"
	  read -e -p "请输入你的选择: " node_choice
	  case $node_choice in
		1) clear ; send_stats "${name}安装" ; install $dep ; eval "$install_cmd" ;;
		2) clear
		   read -e -p "确定卸载 ${name} 吗？(y/N): " node_confirm
		   case "$node_confirm" in
			 [Yy]) send_stats "${name}卸载" ; install $dep ; eval "$uninstall_cmd" ;;
			 *) echo "已取消" ;;
		   esac
		   ;;
		0) return ;;
		*) echo "无效的输入!" ;;
	  esac
	  break_end
	done
}

proxy_node_tools() {

	while true; do
	  clear
	  echo -e "节点搭建脚本合集"
	  echo -e "${gl_huang}以下均为第三方开源一键脚本，选择后可安装或卸载；运行前请自行了解其项目与用途，遵守当地法律法规${gl_bai}"
	  echo -e "${gl_kjlan}------------------------"
	  echo -e "${gl_kjlan}面板类"
	  echo -e "${gl_kjlan}1.  ${gl_bai}3X-UI 面板 (MHSanaei)"
	  echo -e "${gl_kjlan}2.  ${gl_bai}S-UI 面板 (sing-box 内核, alireza0)"
	  echo -e "${gl_kjlan}------------------------"
	  echo -e "${gl_kjlan}多协议一键脚本"
	  echo -e "${gl_kjlan}3.  ${gl_bai}v2ray-agent 八合一脚本 (mack-a)"
	  echo -e "${gl_kjlan}4.  ${gl_bai}sing-box 一键脚本 (233boy)"
	  echo -e "${gl_kjlan}5.  ${gl_bai}Xray 一键脚本 (233boy)"
	  echo -e "${gl_kjlan}6.  ${gl_bai}sing-box 全家桶 (fscarmen)"
	  echo -e "${gl_kjlan}7.  ${gl_bai}sing-box-yg 精装桶 (yonggekkk)"
	  echo -e "${gl_kjlan}------------------------"
	  echo -e "${gl_kjlan}单协议 / 隧道"
	  echo -e "${gl_kjlan}8.  ${gl_bai}Hysteria2 官方安装脚本"
	  echo -e "${gl_kjlan}9.  ${gl_bai}ArgoX: Argo 隧道 + Xray (fscarmen)"
	  echo -e "${gl_kjlan}10. ${gl_bai}ArgoSBX 无交互小钢炮 (yonggekkk)"
	  echo -e "${gl_kjlan}------------------------"
	  echo -e "${gl_kjlan}近期新增"
	  echo -e "${gl_kjlan}11. ${gl_bai}sing-box 四合一 Reality/HY2/TUIC/Argo (老王 eooce)"
	  echo -e "${gl_kjlan}12. ${gl_bai}Snell v4/v5/v6 + SS2022 + ShadowTLS (jinqians)"
	  echo -e "${gl_kjlan}13. ${gl_bai}Xray Reality/TLS/xHTTP + Nginx 管理脚本 (hello-yunshu)"
	  echo -e "${gl_kjlan}14. ${gl_bai}NoBrand: Mieru/Snell/HY2/TUIC/Reality (ike-sh)"
	  echo -e "${gl_kjlan}------------------------"
	  echo -e "${gl_kjlan}0.  ${gl_bai}返回主菜单"
	  echo -e "${gl_kjlan}------------------------${gl_bai}"
	  read -e -p "请输入你的选择: " sub_choice

	  case $sub_choice in
		  1) node_script_action "3X-UI 面板" \
				'bash <(curl -Ls ${gh_proxy}raw.githubusercontent.com/mhsanaei/3x-ui/master/install.sh)' \
				'x-ui uninstall' ;;
		  2) node_script_action "S-UI 面板" \
				'bash <(curl -Ls ${gh_proxy}raw.githubusercontent.com/alireza0/s-ui/master/install.sh)' \
				's-ui uninstall' ;;
		  3) node_script_action "v2ray-agent 八合一" \
				'wget -P /root -N --no-check-certificate "${gh_proxy}raw.githubusercontent.com/mack-a/v2ray-agent/master/install.sh" && chmod 700 /root/install.sh && /root/install.sh' \
				'echo -e "${gl_huang}即将打开 v2ray-agent 菜单，请选择 20 卸载脚本${gl_bai}"; sleep 2; if command -v vasma >/dev/null 2>&1; then vasma; else echo "未检测到 v2ray-agent"; fi' wget ;;
		  4) node_script_action "sing-box (233boy)" \
				'bash <(wget -qO- -o- ${gh_proxy}github.com/233boy/sing-box/raw/main/install.sh)' \
				'if [ -d /etc/sing-box/sh ]; then sing-box uninstall; else echo "未检测到 233boy sing-box"; fi' wget ;;
		  5) node_script_action "Xray (233boy)" \
				'bash <(wget -qO- -o- ${gh_proxy}github.com/233boy/Xray/raw/main/install.sh)' \
				'if [ -d /etc/xray/sh ]; then xray uninstall; else echo "未检测到 233boy Xray"; fi' wget ;;
		  6) node_script_action "sing-box 全家桶 (fscarmen)" \
				'bash <(wget -qO- ${gh_proxy}raw.githubusercontent.com/fscarmen/sing-box/main/sing-box.sh)' \
				'bash <(wget -qO- ${gh_proxy}raw.githubusercontent.com/fscarmen/sing-box/main/sing-box.sh) -u' wget ;;
		  7) node_script_action "sing-box-yg (yonggekkk)" \
				'bash <(curl -Ls ${gh_proxy}raw.githubusercontent.com/yonggekkk/sing-box-yg/main/sb.sh)' \
				'echo -e "${gl_huang}即将打开 sing-box-yg 菜单，请选择 2 删除卸载 Sing-box${gl_bai}"; sleep 2; bash <(curl -Ls ${gh_proxy}raw.githubusercontent.com/yonggekkk/sing-box-yg/main/sb.sh)' ;;
		  8) node_script_action "Hysteria2 官方" \
				'bash <(curl -fsSL https://get.hy2.sh/)' \
				'bash <(curl -fsSL https://get.hy2.sh/) --remove; rm -rf /etc/hysteria; userdel -r hysteria 2>/dev/null; rm -f /etc/systemd/system/hysteria-server*.service; systemctl daemon-reload' ;;
		  9) node_script_action "ArgoX (fscarmen)" \
				'bash <(wget -qO- ${gh_proxy}raw.githubusercontent.com/fscarmen/argox/main/argox.sh)' \
				'bash <(wget -qO- ${gh_proxy}raw.githubusercontent.com/fscarmen/argox/main/argox.sh) -u' wget ;;
		  10) node_script_action "ArgoSBX (yonggekkk)" \
				'echo "ArgoSBX 通过协议变量安装，例如: vlpt=\"\" hypt=\"\" anpt=\"\" （值留空为随机端口）"; read -e -p "输入协议变量 (回车默认 vlpt=\"\" hypt=\"\" anpt=\"\"): " agsbx_vars; [ -z "$agsbx_vars" ] && agsbx_vars="vlpt= hypt= anpt="; eval "export $agsbx_vars"; bash <(curl -Ls ${gh_proxy}raw.githubusercontent.com/yonggekkk/argosbx/main/argosbx.sh)' \
				'bash <(curl -Ls ${gh_proxy}raw.githubusercontent.com/yonggekkk/argosbx/main/argosbx.sh) del' ;;
		  11) node_script_action "sing-box 四合一 (老王 eooce)" \
				'bash <(curl -Ls ${gh_proxy}raw.githubusercontent.com/eooce/sing-box/main/sing-box.sh)' \
				'bash <(curl -Ls ${gh_proxy}raw.githubusercontent.com/eooce/sing-box/main/sing-box.sh) -u' ;;
		  12) node_script_action "Snell (jinqians)" \
				'bash <(curl -fsSL https://menu.jinqians.com)' \
				'echo -e "${gl_huang}即将打开 Snell 菜单：5 卸载 Snell，6 卸载 SS-2022，7 卸载 ShadowTLS${gl_bai}"; sleep 2; bash <(curl -fsSL https://menu.jinqians.com)' ;;
		  13) node_script_action "Xray_bash_onekey (hello-yunshu)" \
				'bash <(curl -fsSL ${gh_proxy}github.com/hello-yunshu/Xray_bash_onekey/releases/latest/download/install.sh)' \
				'bash <(curl -fsSL ${gh_proxy}github.com/hello-yunshu/Xray_bash_onekey/releases/latest/download/install.sh) --uninstall' ;;
		  14) node_script_action "NoBrand (ike-sh)" \
				'cd ~ && curl -fsSLO ${gh_proxy}github.com/ike-sh/NoBrand-OneClick/releases/latest/download/install-nobrand.sh && bash install-nobrand.sh' \
				'if command -v nobrand >/dev/null 2>&1; then nobrand uninstall; else echo "未检测到 NoBrand"; fi' ;;
		  0) kejilion ;;
		  *) echo "无效的输入!" ;;
	  esac
	done
}

"""

VERIFY_FUNC = r'''anon_verify_sha256() {
	# anon-tool: 校验下载文件的 SHA256，校验文件不经过第三方加速代理
	local file="$1" rel="$2" sums="" expected actual src
	for src in \
		"https://raw.githubusercontent.com/sincalaway/anon-tool/main/checksums.sha256" \
		"https://fastly.jsdelivr.net/gh/sincalaway/anon-tool@main/checksums.sha256" \
		"https://cdn.jsdelivr.net/gh/sincalaway/anon-tool@main/checksums.sha256"; do
		sums=$(curl -fsS --max-time 10 "$src" 2>/dev/null) && [ -n "$sums" ] && break
		sums=""
	done
	if [ -z "$sums" ]; then
		echo -e "${gl_hong}无法获取校验文件 checksums.sha256，拒绝更新${gl_bai}"
		return 1
	fi
	expected=$(printf '%s\n' "$sums" | awk -v f="$rel" '$2==f {print $1; exit}')
	actual=$(sha256sum "$file" 2>/dev/null | awk '{print $1}')
	if [ -z "$expected" ] || [ "$expected" != "$actual" ]; then
		echo -e "${gl_hong}SHA256 校验失败（${rel}），文件可能被篡改或缓存未同步，拒绝更新${gl_bai}"
		return 1
	fi
	echo -e "${gl_lv}SHA256 校验通过${gl_bai}"
	return 0
}

'''

PROXY_OLD = '''if [ "$canshu" = "CN" ]; then
	zhushi=0
	gh_proxy="${ANON_GH_PROXY:-https://ghfast.top/}"
elif [ "$canshu" = "V6" ]; then
	zhushi=1
	gh_proxy="${ANON_GH_PROXY:-https://ghfast.top/}"
else
	zhushi=1  # 0 表示执行，1 表示不执行
	gh_proxy="https://"
fi
'''
PROXY_NEW = '''if [ "$canshu" = "CN" ]; then
	zhushi=0
elif [ "$canshu" = "V6" ]; then
	zhushi=1
else
	zhushi=1  # 0 表示执行，1 表示不执行
fi
# anon-tool: 默认直连 GitHub；只有直连不通时才使用加速代理。
# 自定义代理: ANON_GH_PROXY="https://你的代理/"；强制直连: ANON_GH_PROXY="https://"
if [ -n "${ANON_GH_PROXY:-}" ]; then
	gh_proxy="$ANON_GH_PROXY"
elif [ "$canshu" = "CN" ] || [ "$canshu" = "V6" ]; then
	if curl -fsS -o /dev/null --connect-timeout 3 --max-time 5 https://raw.githubusercontent.com/sincalaway/anon-tool/main/LICENSE 2>/dev/null; then
		gh_proxy="https://"
	else
		gh_proxy="https://ghfast.top/"
	fi
else
	gh_proxy="https://"
fi
'''

def apply_supply_chain(t: str) -> str:
    # 8a. pin upstream kejilion repos to reviewed commits
    for repo, sha in PINS.items():
        if repo.startswith("_"):
            continue
        for ref in ("refs/heads/main/", "main/"):
            t = t.replace(f"raw.githubusercontent.com/kejilion/{repo}/{ref}", f"raw.githubusercontent.com/kejilion/{repo}/{sha}/")
            t = t.replace(f"github.com/kejilion/{repo}/raw/{ref}", f"github.com/kejilion/{repo}/raw/{sha}/")
    apps_sha = PINS.get("apps")
    old_apps = '''	if [ ! -d "$apps_dir/.git" ]; then
		timeout 30s git clone --depth=1 "$apps_remote" "$apps_dir" || {
			echo -e "${gl_hong}应用列表下载失败，拒绝使用不完整配置。${gl_bai}"
			return 1
		}
		return 0
	fi
	if ! timeout 30s git -C "$apps_dir" pull --ff-only "$apps_remote" main; then'''
    new_apps = f'''	local apps_pin="{apps_sha}"  # anon-tool: 应用目录固定到已审查的提交
	if [ ! -d "$apps_dir/.git" ]; then
		timeout 30s git clone --depth=1 "$apps_remote" "$apps_dir" || {{
			echo -e "${{gl_hong}}应用列表下载失败，拒绝使用不完整配置。${{gl_bai}}"
			return 1
		}}
	fi
	if ! {{ timeout 30s git -C "$apps_dir" fetch --depth=1 "$apps_remote" "$apps_pin" && git -C "$apps_dir" checkout -q --detach "$apps_pin"; }}; then'''
    if apps_sha:
        t = t.replace(old_apps, new_apps)
    # 8b. proxy only when direct GitHub is unreachable
    t = t.replace(PROXY_OLD, PROXY_NEW)
    # 8c. self-update must pass SHA256 check
    if "\nkejilion_update() {" in t and "anon_verify_sha256() {" not in t:
        t = t.replace("\nkejilion_update() {", "\n" + VERIFY_FUNC + "kejilion_update() {", 1)
        t = re.sub(r'(download_url="\$\{gh_proxy\}raw\.githubusercontent\.com/sincalaway/anon-tool/main/([^"]+)")',
                   r'\1; anon_rel="\2"', t)
        t = t.replace("""head -1 "$tmp_file" | grep -q '^#!/bin/bash'; then""",
                      """head -1 "$tmp_file" | grep -q '^#!/bin/bash' && \\
			   anon_verify_sha256 "$tmp_file" "$anon_rel"; then""")
        # older ru/ir update flow
        t = re.sub(r'curl -sS -O \$\{gh_proxy\}raw\.githubusercontent\.com/sincalaway/anon-tool/main/((?:cn/)?anon-tool\.sh) && chmod \+x kejilion\.sh',
                   r'curl -sS -o anon-tool.sh.tmp ${gh_proxy}raw.githubusercontent.com/sincalaway/anon-tool/main/\1 && anon_verify_sha256 anon-tool.sh.tmp "\1" && mv -f anon-tool.sh.tmp anon-tool.sh && chmod +x anon-tool.sh', t)
    return t

PALETTE_OLD = """gl_hui='\\e[37m'
gl_hong='\\033[31m'
gl_lv='\\033[32m'
gl_huang='\\033[33m'
gl_lan='\\033[34m'
gl_bai='\\033[0m'
gl_zi='\\033[35m'
gl_kjlan='\\033[96m'
"""
PALETTE_NEW = """gl_hui='\\033[38;5;245m'
gl_hong='\\033[1;38;5;203m'
gl_lv='\\033[1;38;5;114m'
gl_huang='\\033[1;38;5;221m'
gl_lan='\\033[38;5;75m'
gl_bai='\\033[0m'
gl_zi='\\033[38;5;177m'
gl_kjlan='\\033[1;38;5;81m'
gl_line='\\033[38;5;239m'
"""
LINE = 'echo -e "${gl_line}────────────────────────────────${gl_bai}"'

import unicodedata as _ud
def _dw(x):
    return sum(2 if _ud.east_asian_width(c) in "WF" else 1 for c in x)

MENU_SECS = [
    (24, "81", "系统管理", [("1.", "系统信息查询"), ("2.", "系统更新"), ("3.", "系统清理"),
                          ("4.", "基础工具"), ("5.", "BBR管理"), ("13.", "系统工具")]),
    (22, "114", "容器与建站", [("6.", "Docker管理"), ("10.", "LDNMP建站"), ("11.", "应用市场"),
                            ("12.", "后台工作区"), ("17.", "KPanel Web管理面板 ${kpanel_menu_status}")]),
    (54, "177", "网络与节点", [("7.", "WARP管理"), ("8.", "测试脚本合集"),
                            ("18.", "节点搭建脚本合集"), ("14.", "服务器集群控制")]),
    (94, "221", "其他", [("9.", "甲骨文云脚本合集"), ("16.", "游戏开服脚本合集"), ("15.", "关于本项目"),
                       ("99.", "卸载 anon-tool")]),
]
MENU_LOGO = ["╔═╗╔╗╔╔═╗╔╗╔   ╔╦╗╔═╗╔═╗╦  ", "╠═╣║║║║ ║║║║───║ ║ ║║ ║║  ", "╩ ╩╝╚╝╚═╝╝╚╝    ╩ ╚═╝╚═╝╩═╝"]

def _menu_block(W, ncol, COL=24, ind="\t"):
    def cell(color, num, label, last=False):
        txt = f"{num:<4}{label}"
        out = f"\\033[1;38;5;{color}m{num:<4}\\033[0m{label}"
        return out if last else out + " " * max(1, COL - 2 - _dw(txt))
    L = ["_P=0  # anon-tool: 全部菜单统一靠左", "printf -v _pad '%*s' \"$_P\" ''", "echo"]
    lp = " " * ((W - max(_dw(x) for x in MENU_LOGO)) // 2)  # logo 在菜单块内居中
    L.append(r"""_i=0
for _line in "${_logo[@]}"; do
	_out=""
	for ((_j=0; _j<${#_line}; _j++)); do
		_ch="${_line:_j:1}"
		_out+="\033[1;38;5;${_lc[$(( (_j/5 + _i) % 6 ))]}m${_ch}"
	done
	echo -e "${_pad}@LP@${_out}\033[0m"
	_i=$((_i+1))
done""".replace("@LP@", lp))
    if ncol == 1:
        s1 = "anon-tool 脚本工具箱 vX.X.XX"
        s2 = "输入 anon 快速启动"
        L.append('echo -e "${_pad}%s${gl_hui}anon-tool 脚本工具箱 ${gl_huang}v$sh_v${gl_bai}"' % (" " * max(0, (W - _dw(s1)) // 2)))
        L.append('echo -e "${_pad}%s${gl_hui}输入 ${gl_huang}anon${gl_hui} 快速启动${gl_bai}"' % (" " * max(0, (W - _dw(s2)) // 2)))
    else:
        sub = "anon-tool 脚本工具箱 vX.X.XX  ·  输入 anon 快速启动"
        sp = " " * max(0, (W - _dw(sub)) // 2)
        L.append('echo -e "${_pad}%s${gl_hui}anon-tool 脚本工具箱 ${gl_huang}v$sh_v${gl_hui}  ·  输入 ${gl_huang}anon${gl_hui} 快速启动${gl_bai}"' % sp)
    for bg, col, title, items in MENU_SECS:
        bar = f" ▍{title}"
        L.append('echo')
        L.append(f'echo -e "${{_pad}}\\033[48;5;{bg}m\\033[1;38;5;231m{bar}{" " * (W - _dw(bar))}\\033[0m"')
        rows = []
        for num, lab in items:
            if "${" in lab or not rows or len(rows[-1]) >= ncol or any("${" in x[1] for x in rows[-1]):
                rows.append([(num, lab)])
            else:
                rows[-1].append((num, lab))
        for r in rows:
            line = "".join(cell(col, *c, last=(i == len(r) - 1)) for i, c in enumerate(r))
            L.append(f'echo -e "${{_pad}}{line}"')
    sep = "─" * W
    L.append('echo')
    L.append(f'echo -e "${{_pad}}${{gl_line}}{sep}${{gl_bai}}"')
    L.append('echo -e "${_pad}' + cell("114", "00.", "脚本更新") + cell("203", "0.", "退出脚本", last=True) + '"')
    L.append(f'echo -e "${{_pad}}${{gl_line}}{sep}${{gl_bai}}"')
    return "\n".join(ind + x.replace("\n", "\n" + ind) for x in L)

def _build_main_menu_cn():
    # anon-tool: 按终端宽度自适应 —— ≥76 列三栏，≥50 列两栏，更窄单栏（手机 SSH）
    L = [r"""local _cols _P _pad _i _line _out _ch _j; _cols=$(tput cols 2>/dev/null); [[ "$_cols" =~ ^[0-9]+$ ]] || _cols=80"""]
    L.append('local _logo=(' + " ".join(f'"{x}"' for x in MENU_LOGO) + ')')
    L.append("local _lc=(203 215 221 114 81 177)")
    L.append("if (( _cols >= 76 )); then")
    L.append(_menu_block(68, 3))
    L.append("elif (( _cols >= 50 )); then")
    L.append(_menu_block(48, 2))
    L.append("else")
    L.append(_menu_block(36, 1))
    L.append("fi")
    L.append("read -e -p \"$_pad\"$'\\001\\033[1;38;5;81m\\002»\\001\\033[0m\\002 请输入你的选择: ' choice")
    return "\n".join(L) + "\n"

MAIN_MENU_CN = _build_main_menu_cn()

def apply_ui(t: str) -> str:
    t = t.replace(PALETTE_OLD, PALETTE_NEW, 1)
    t = re.sub(r'(?m)^(\s*)echo "-{20,}"\s*$', lambda m: m.group(1) + LINE, t)
    t = re.sub(r'(?m)^(\s*)echo -e "\$\{gl_[a-z]+\}-{20,}\$\{gl_bai\}"\s*$', lambda m: m.group(1) + LINE, t)
    # Chinese main menu redesign
    start = t.find("\nkejilion_sh() {")
    if start != -1:
        a = t.find('echo -e "${gl_kjlan}"\necho "╔═╗', start)
        b = t.find('read -e -p "请输入你的选择: " choice\n', start)
        if a != -1 and b != -1 and b - a < 4000:
            b += len('read -e -p "请输入你的选择: " choice\n')
            t = t[:a] + MAIN_MENU_CN + t[b:]
    return t

def apply_fixes(t: str) -> str:
    # iptables_open: upstream saved the OLD rules before flushing, so @reboot restored the
    # old REJECT rules (e.g. Oracle Cloud images). Save after opening instead.
    old = """	install iptables || return 1
	save_iptables_rules || return 1
	iptables -P INPUT ACCEPT || return 1
	iptables -P FORWARD ACCEPT || return 1
	iptables -P OUTPUT ACCEPT || return 1
	iptables -F || return 1

	ip6tables -P INPUT ACCEPT || return 1
	ip6tables -P FORWARD ACCEPT || return 1
	ip6tables -P OUTPUT ACCEPT || return 1
	ip6tables -F || return 1
"""
    new = """	install iptables || return 1
	iptables -P INPUT ACCEPT || return 1
	iptables -P FORWARD ACCEPT || return 1
	iptables -P OUTPUT ACCEPT || return 1
	iptables -F || return 1

	ip6tables -P INPUT ACCEPT || return 1
	ip6tables -P FORWARD ACCEPT || return 1
	ip6tables -P OUTPUT ACCEPT || return 1
	ip6tables -F || return 1
	# anon-tool: 先放行再保存，避免重启后恢复旧的拦截规则
	save_iptables_rules || return 1
"""
    t = t.replace(old, new)
    old2 = "\tinstall iptables\n\tsave_iptables_rules\n\tiptables -P INPUT ACCEPT\n\tiptables -P FORWARD ACCEPT\n\tiptables -P OUTPUT ACCEPT\n\tiptables -F\n\n\tip6tables -P INPUT ACCEPT\n\tip6tables -P FORWARD ACCEPT\n\tip6tables -P OUTPUT ACCEPT\n\tip6tables -F\n"
    new2 = "\tinstall iptables\n\tiptables -P INPUT ACCEPT\n\tiptables -P FORWARD ACCEPT\n\tiptables -P OUTPUT ACCEPT\n\tiptables -F\n\n\tip6tables -P INPUT ACCEPT\n\tip6tables -P FORWARD ACCEPT\n\tip6tables -P OUTPUT ACCEPT\n\tip6tables -F\n\t# anon-tool: 先放行再保存，避免重启后恢复旧的拦截规则\n\tsave_iptables_rules\n"
    t = t.replace(old2, new2)
    # built-in uninstall (系统工具 102): also remove /usr/bin/anon, custom shortcut links, .bak, temp files
    t = re.sub(r'([ \t]*)echo "将彻底卸载kejilion脚本，不影响你其他功能"\n',
               lambda m: m.group(1) + 'echo "将彻底卸载 anon-tool 脚本，已装的应用和数据保留"\n'
               + m.group(1) + 'echo "要连同应用一起删：bash <(curl -sL https://raw.githubusercontent.com/sincalaway/anon-tool/main/uninstall.sh)"\n', t)
    t = re.sub(r"\n([ \t]*)rm -f /usr/local/bin/anon\n[ \t]*rm ~/anon-tool\.sh\n",
               lambda m: "\n" + m.group(1) + UNINSTALL_CMD.replace("\n", "\n" + m.group(1)) + "\n", t)
    return t

UNINSTALL_CMD = """for f in /usr/local/bin/* /usr/bin/*; do [ "$(readlink "$f")" = /usr/local/bin/anon ] && rm -f "$f"; done
rm -f /usr/local/bin/anon /usr/bin/anon ~/anon-tool.sh ~/anon-tool.sh.bak ~/anon-tool_tmp.*"""

ORACLE_FW_FUNC = """oracle_open_firewall() {
	# anon-tool: 解除甲骨文云系统防火墙
	root_use
	echo -e "${gl_huang}将清空系统防火墙规则并放行全部端口（iptables / firewalld / ufw），重启后依然有效${gl_bai}"
	read -e -p "确定继续吗？(Y/N): " choice
	case "$choice" in
		[Yy]) ;;
		*) echo "已取消"; return ;;
	esac
	systemctl disable --now firewalld > /dev/null 2>&1
	ufw disable > /dev/null 2>&1
	iptables_open
	remove iptables-persistent ufw firewalld iptables-services > /dev/null 2>&1
	echo -e "${gl_lv}系统防火墙已解除，当前 INPUT 链：${gl_bai}"
	iptables -L INPUT -n --line-numbers 2>/dev/null | head -n 8
	echo ""
	echo -e "${gl_huang}注意：甲骨文还有一层云端防火墙，系统命令改不了。${gl_bai}"
	echo "请到控制台：实例 → 子网 → 安全列表（或网络安全组）→ 添加入站规则"
	echo "源 CIDR 0.0.0.0/0，IP 协议 所有协议；需要 IPv6 再加一条 ::/0"
}

"""

def apply_oracle_fw(t: str) -> str:
    if "oracle_open_firewall() {" in t or "\nlinux_Oracle() {" not in t:
        return t
    menu_old = '\t  echo -e "${gl_kjlan}6.   ${gl_bai}IPV6恢复工具"\n'
    case_old = '\t  case $sub_choice in\n\t\t  1)\n\t\t\t  clear\n\t\t\t  echo "活跃脚本'
    if menu_old not in t or case_old not in t:
        return t
    t = t.replace(menu_old, menu_old + '\t  echo -e "${gl_kjlan}7.   ${gl_bai}解除甲骨文系统防火墙 ${gl_huang}★${gl_bai}"\n', 1)
    t = t.replace(case_old, '\t  case $sub_choice in\n\t\t  7)\n\t\t\t  clear\n\t\t\t  oracle_open_firewall\n\t\t\t  ;;\n\t\t  1)\n\t\t\t  clear\n\t\t\t  echo "活跃脚本', 1)
    t = t.replace("\nlinux_Oracle() {", "\n" + ORACLE_FW_FUNC + "linux_Oracle() {", 1)
    return t

PINS = {}

def apply_tty(t: str) -> str:
    # When stdin is not the keyboard (curl | bash, redirected, EOF), every read returned at
    # once and the main menu redrew forever: "无效的输入" + 按任意键无效 + heavy CPU.
    # Run the interactive menu with input from the real terminal, and quit on EOF.
    t = t.replace('\tkejilion_sh\nelse', '\tif [ ! -t 0 ] && (: < /dev/tty) 2>/dev/null; then\n\t\tkejilion_sh < /dev/tty\n\telse\n\t\tkejilion_sh\n\tfi\nelse', 1)
    t = re.sub(r'(?m)^(\t  read -n 1 -s -r -p "")$', r'\1 || exit 0', t, count=1)
    start = t.find("\nkejilion_sh() {")
    if start != -1:
        m = re.compile(r'(?m)^(read -e -p .*\bchoice)$').search(t, start)
        if m and m.start() - start < 8000:
            t = t[:m.end()] + " || { echo; exit 0; }" + t[m.end():]
    return t

SELF_INSTALL = r"""@I@# anon-tool: 用 bash <(curl ...) 运行时本地没有脚本文件，自动补装 ~/anon-tool.sh 和 anon 命令
@I@if [ ! -s ~/anon-tool.sh ] && [ ! -f ./anon-tool.sh ]; then
@I@	_anon_src=$(readlink -f "$0" 2>/dev/null)
@I@	if [ -f "$_anon_src" ] && head -1 "$_anon_src" 2>/dev/null | grep -q '^#!/bin/bash'; then
@I@		cp -f "$_anon_src" ~/anon-tool.sh > /dev/null 2>&1
@I@	else
@I@		_anon_tmp=$(mktemp ~/anon-tool_tmp.XXXXXX 2>/dev/null) || _anon_tmp=""
@I@		_anon_ok=""; _anon_sums=""
@I@		for _anon_u in "https://raw.githubusercontent.com/sincalaway/anon-tool/main/@REL@" "${ANON_GH_PROXY:-https://ghfast.top/}https://raw.githubusercontent.com/sincalaway/anon-tool/main/@REL@"; do
@I@			[ -n "$_anon_tmp" ] && curl -fsSL --max-time 60 -o "$_anon_tmp" "$_anon_u" 2>/dev/null && head -1 "$_anon_tmp" | grep -q '^#!/bin/bash' && _anon_ok=1 && break
@I@		done
@I@		if [ -n "$_anon_ok" ]; then
@I@			for _anon_u in "https://raw.githubusercontent.com/sincalaway/anon-tool/main/checksums.sha256" "https://fastly.jsdelivr.net/gh/sincalaway/anon-tool@main/checksums.sha256" "https://cdn.jsdelivr.net/gh/sincalaway/anon-tool@main/checksums.sha256"; do
@I@				_anon_sums=$(curl -fsS --max-time 10 "$_anon_u" 2>/dev/null) && [ -n "$_anon_sums" ] && break
@I@			done
@I@			_anon_exp=$(printf '%s\n' "$_anon_sums" | awk '$2=="@REL@" {print $1; exit}')
@I@			if [ -n "$_anon_exp" ] && [ "$_anon_exp" = "$(sha256sum "$_anon_tmp" | awk '{print $1}')" ]; then
@I@				chmod +x "$_anon_tmp" && mv -f "$_anon_tmp" ~/anon-tool.sh
@I@			else
@I@				echo "anon 命令安装失败：SHA256 校验未通过，可稍后重试或改用 README 里的下载命令" >&2
@I@			fi
@I@		fi
@I@		[ -n "$_anon_tmp" ] && rm -f "$_anon_tmp"
@I@	fi
@I@	[ -s ~/anon-tool.sh ] && chmod +x ~/anon-tool.sh
@I@fi
"""

UNINSTALL_MENU_FUNC = r"""anon_uninstall_menu() {
	# anon-tool: 主菜单 99，下载并校验 uninstall.sh 后运行
	root_use
	clear
	local tmp rel="uninstall.sh" base="raw.githubusercontent.com/sincalaway/anon-tool/main/uninstall.sh"
	tmp=$(mktemp) || return 1
	if { curl -fsSL --max-time 30 -o "$tmp" "https://$base" || curl -fsSL --max-time 30 -o "$tmp" "${ANON_GH_PROXY:-https://ghfast.top/}https://$base"; } 2>/dev/null \
	   && anon_verify_sha256 "$tmp" "$rel"; then
		bash "$tmp"
		rm -f "$tmp"
		[ -e /usr/local/bin/anon ] || [ -e ~/anon-tool.sh ] || exit 0
	else
		rm -f "$tmp"
		echo -e "${gl_hong}卸载脚本下载失败。${gl_bai}只卸载本体可用：系统工具(13) → 102"
	fi
}

"""

LM_SED_OLD = """LC_ALL=C sed 's/\\[\\[:ascii:\\]\\]/[\\\\ -~]/g' "$source" > "$script\""""
LM_SED_NEW = """LC_ALL=C sed -e 's/\\[\\[:ascii:\\]\\]/[\\\\ -~]/g' -e 's/^function run_end() {$/function run_end() { echo; return 0;  # anon-tool: 去掉赞助商广告/' "$source" > "$script\""""

CUR_REL = "anon-tool.sh"

def apply_v2(t: str) -> str:
    # a. self-install when run via bash <(curl ...)
    if "_anon_src=$(readlink" not in t:
        m = re.search(r"(?m)^([ \t]*)canshu_v6\n\1CheckFirstRun_true\n", t)
        if m:
            snip = SELF_INSTALL.replace("@REL@", CUR_REL)
            snip = "".join(m.group(1) + l[3:] + "\n" if l.startswith("@I@") else l + "\n" for l in snip.rstrip("\n").split("\n"))
            snip = re.sub(r"(?m)^[ \t]+$", "", snip)
            t = t[:m.start()] + snip + t[m.start():]
        t = re.sub(r"(?m)^([ \t]*)cp -f ~/anon-tool\.sh /usr/local/bin/anon > /dev/null 2>&1\n(?![ \t]*chmod)",
                   lambda mm: mm.group(0) + mm.group(1) + "chmod +x /usr/local/bin/anon > /dev/null 2>&1\n", t, count=1)
    # b. LinuxMirrors sponsor ads off
    t = t.replace(LM_SED_OLD, LM_SED_NEW)
    # c. main menu 99: uninstall
    if "anon_uninstall_menu() {" not in t and "local _cols" in t and "  00) kejilion_update ;;\n" in t:
        t = t.replace("  00) kejilion_update ;;\n", "  99) anon_uninstall_menu ;;\n  00) kejilion_update ;;\n", 1)
        t = t.replace("\nkejilion_sh() {", "\n" + UNINSTALL_MENU_FUNC + "kejilion_sh() {", 1)
    return t

DUFS_RUM_OLD = """			docker run -d \\
			  --name ${docker_name} \\
			  --restart=always \\
			  -v /home/docker/${docker_name}:/data \\
			  -p ${docker_port}:5000 \\
			  ${docker_img} /data -A
"""
DUFS_RUM_NEW = """			# anon-tool: 默认带账号密码，不再匿名可写
			local auth_conf=/home/docker/dufs_auth.conf app_use="" app_passwd="" reuse=""
			if [ -s "$auth_conf" ]; then
				read -e -p "沿用已保存的 dufs 账号？(Y/n): " reuse
				case "$reuse" in [Nn]*) ;; *) IFS=: read -r app_use app_passwd < "$auth_conf" ;; esac
			fi
			while [ -z "$app_use" ] || [ -z "$app_passwd" ]; do
				read -e -p "设置登录用户名: " app_use
				read -r -s -p "设置登录密码: " app_passwd; echo
				if ! [[ "$app_use" =~ ^[A-Za-z0-9._-]+$ ]] || [ -z "$app_passwd" ] || [[ "$app_passwd" =~ [:@[:space:]] ]]; then
					echo "用户名只能含字母数字._-，密码不能为空且不能含 : @ 空格"
					app_use=""; app_passwd=""
				fi
			done
			local guest_rule=""
			read -e -p "允许游客只读浏览？(y/N): " reuse
			case "$reuse" in [Yy]*) guest_rule="-a @/" ;; esac
			( umask 077; printf '%s:%s\\n' "$app_use" "$app_passwd" > "$auth_conf" )

			docker run -d \\
			  --name ${docker_name} \\
			  --restart=always \\
			  -v /home/docker/${docker_name}:/data \\
			  -p ${docker_port}:5000 \\
			  ${docker_img} /data -A -a "${app_use}:${app_passwd}@/:rw" $guest_rule
"""
ALLINSSL_OLD = "docker run -d --name allinssl -p ${docker_port}:8888 "
ALLINSSL_NEW = "docker run -d --name allinssl --restart=always -p ${docker_port}:8888 "

def apply_v3(t: str) -> str:
    # a. AllinSSL: restart policy (upstream omitted it)
    t = t.replace(ALLINSSL_OLD, ALLINSSL_NEW)
    t = t.replace(ALLINSSL_OLD.replace("run -d", "run -itd"), ALLINSSL_NEW.replace("run -d", "run -itd"))
    # b. Dufs: require login instead of anonymous read-write
    t = t.replace(DUFS_RUM_OLD, DUFS_RUM_NEW)
    return t

SUBMENU_HELPERS = r"""
# anon-tool: 子菜单统一样式（与首页一致：彩色标题条 / 细分隔线 / 自适应分栏 / 彩色提示符）
ANON_COLS=$(tput cols 2>/dev/null); [[ "$ANON_COLS" =~ ^[0-9]+$ ]] || ANON_COLS=80
if (( ANON_COLS >= 76 )); then ANON_W=68; elif (( ANON_COLS >= 50 )); then ANON_W=48; else ANON_W=36; fi
printf -v ANON_SEP '%*s' "$ANON_W" ''; ANON_SEP=${ANON_SEP// /─}
ANON_PS=$'\001\033[1;38;5;81m\002» \001\033[0m\002'
ANON_BGS=(24 22 54 94 30 89 58 130 60 124 25 64)
anon_line() { echo -e "${gl_line}${ANON_SEP}${gl_bai}"; }
anon_dw() {
	local LC_ALL=C.UTF-8 s="$1" re=$'\033''\[[0-9;]*m' wide
	while [[ $s =~ $re ]]; do s=${s/"${BASH_REMATCH[0]}"/}; done
	wide=${s//[^　-〿ぁ-ヿ一-鿿가-힯＀-｠]/}
	echo $(( ${#s} + ${#wide} ))
}
anon_title() {
	local s plain w pad h bar
	s=$(printf '%b' "$*")
	plain=$(printf '%s' "$s" | sed 's/\x1b\[[0-9;]*m//g')
	h=$(printf '%s' "$plain" | cksum 2>/dev/null); h=${h%% *}; [[ "$h" =~ ^[0-9]+$ ]] || h=0
	bar=$'\033[48;5;'"${ANON_BGS[h % ${#ANON_BGS[@]}]}"$'m\033[1;38;5;231m'
	w=$(printf '%s' "$plain" | wc -L 2>/dev/null); [[ "$w" =~ ^[0-9]+$ ]] || w=${#plain}
	pad=$(( ANON_W - w - 2 )); (( pad < 1 )) && pad=1
	s=${s//$'\033[0m'/$'\033[0m'$bar}
	printf '%s ▍%s%*s\033[0m\n' "$bar" "$s" "$pad" ''
	ANON_MCOLS=0
}
# anon_items "<彩色编号>" "<文字>" ...  按屏宽自动排成 3/2/1 栏（行优先）
anon_items() {
	local -a N T NW TW; local i c cnt maxn=0 maxw=0 cols=1 cw line="" R
	R=$(printf '%b' "${gl_bai:-\033[0m}")
	while (( $# >= 2 )); do N+=("$(printf '%b' "$1")"); T+=("$(printf '%b' "$2")"); shift 2; done
	cnt=${#N[@]}; (( cnt == 0 )) && return 0
	for ((i = 0; i < cnt; i++)); do
		NW[i]=$(anon_dw "${N[i]}"); TW[i]=$(anon_dw "${T[i]}")
		[[ "${NW[i]}" =~ ^[0-9]+$ ]] || NW[i]=3; [[ "${TW[i]}" =~ ^[0-9]+$ ]] || TW[i]=20
		(( NW[i] > maxn )) && maxn=${NW[i]}
	done
	(( maxn < 3 )) && maxn=3
	for ((i = 0; i < cnt; i++)); do (( maxn + 1 + TW[i] > maxw )) && maxw=$(( maxn + 1 + TW[i] )); done
	for c in 3 2; do (( maxw + 2 <= ANON_W / c )) && { cols=$c; break; }; done
	# 同一菜单内各组栏数保持一致（以第一组为准，放不下才减少）
	if (( ${ANON_MCOLS:-0} > 0 )); then (( cols > ANON_MCOLS )) && cols=$ANON_MCOLS; else ANON_MCOLS=$cols; fi
	cw=$(( ANON_W / cols ))
	for ((i = 0; i < cnt; i++)); do
		line+="${N[i]}${R}$(printf '%*s' $(( maxn - NW[i] + 1 )) '')${T[i]}${R}"
		if (( (i + 1) % cols == 0 || i == cnt - 1 )); then
			printf '%s\n' "$line"; line=""
		else
			line+=$(printf '%*s' $(( cw - maxn - 1 - TW[i] )) '')
		fi
	done
}
"""

_SEP_RE = re.compile(r'^([ \t]*)echo (?:-e )?"(?:\$\{gl_[a-z]+\})?(?:-{10,}|─{10,}|={6,})(?:\$\{gl_[a-z]+\})?"[ \t]*$')
_EQ_TITLE_RE = re.compile(r'^([ \t]*)echo (?:-e )?"(?:\$\{gl_[a-z]+\})?={3,} *([^"=\\`]{1,40}?) *={3,}(?:\$\{gl_[a-z]+\})?"[ \t]*$')
_ANY_PROMPT_RE = re.compile(r'(\bread\b(?:[ \t]+-[a-zA-Z]+)*?[ \t]+-[a-zA-Z]*p[ \t]+)"(?!\$\{ANON_PS\})(?!\$\()([^"]+)"')
_PROMPT_RE = re.compile(r'read -e -p "((?:请)?输入你的选择: )"')
_TITLE_RE = re.compile(r'^([ \t]*)echo (?:-e )?"([^"\\]{1,60})"[ \t]*$')

def _color_nums(m):
    ind, body = m.group(1), m.group(2)
    def rep(mm):
        col = "${gl_hong}" if mm.group(2) == "0." else "${gl_kjlan}"
        return mm.group(1) + col + mm.group(2) + "${gl_bai}"
    body = re.sub(r'(^|\s{2,}|\| ?)(\d{1,3}\.)(?=\s)', rep, body)
    return f'{ind}echo -e "{body}"'

def _realign2(l):
    # two-column item lines: right column starts at display col 40 (rebranding shifted some)
    m = re.match(r'^([ \t]*echo -e ")(\$\{gl_kjlan\}\d{1,3}\..*?)(\s+)(\$\{gl_kjlan\}\d{1,3}\..*)("[ \t]*)$', l)
    if not m or len(re.findall(r'\$\{gl_kjlan\}\d{1,3}\.', l)) != 2:
        return l
    left = m.group(2)
    if re.search(r'\$\{(?!gl_\w+\}|color\d+\})', left) or "\\" in left:
        return l
    w = _dw(re.sub(r'\$\{(gl_\w+|color\d+)\}', '', left))
    return m.group(1) + left + " " * max(2, 40 - w) + m.group(4) + m.group(5)

HELPER_UI = r"""
__ANON_W() { local w; w=$(tput cols 2>/dev/null); [[ "$w" =~ ^[0-9]+$ ]] || w=80; ((w>72)) && w=72; ((w<32)) && w=32; echo "$w"; }
__P_title() {
    local w tw pad; w=$(__ANON_W); tw=$(printf '%s' "$1" | wc -L 2>/dev/null); [[ "$tw" =~ ^[0-9]+$ ]] || tw=${#1}
    pad=$((w - tw - 2)); ((pad < 1)) && pad=1
    local bgs=(24 22 54 94 30 89 58 130 60 124 25 64) h; h=$(printf '%s' "$1" | cksum 2>/dev/null); h=${h%% *}; [[ "$h" =~ ^[0-9]+$ ]] || h=0
    if [ -n "$__NC" ]; then printf '\033[48;5;%sm\033[1;38;5;231m ▍%s%*s\033[0m\n' "${bgs[h % 12]}" "$1" "$pad" ''; else printf '\n== %s ==\n' "$1"; fi
}
__P_separator() {
    local s; printf -v s '%*s' "$(__ANON_W)" ''; s=${s// /─}
    if [ -n "$__NC" ]; then printf '\033[38;5;239m%s\033[0m\n' "$s"; else printf '%s\n' "$s"; fi
}
__P_item() {
    local c='\033[1;38;5;81m'; [ "$1" = 0 ] && c='\033[1;38;5;203m'; [ -z "$__NC" ] && c=''
    printf '%b%-4s%b %b%s%b\n' "$c" "$1." "$__NC" "${3:-}" "$2" "$__NC"
}
__P_prompt() {
    if [ -n "$__NC" ]; then printf '\033[1;38;5;81m»\033[0m %b%s%b' "${2:-}" "$1" "$__NC"; else printf '» %s' "$1"; fi
}
"""

def _helper_block(prefix, nc):
    return HELPER_UI.replace("__P_", prefix).replace("__ANON_W", prefix + "anon_w").replace("$__NC", "$" + nc)

def apply_helper_ui(name: str, t: str) -> str:
    if "anon_w()" in t:
        return t
    if name in ("hermes_manager.sh", "deepseek_harness_manager.sh"):
        pre = "hermes_menu_" if name.startswith("hermes") else "dsh_menu_"
        first = t.find(pre + "title() {")
        last = t.find(pre + "prompt() {")
        if first < 0 or last < 0:
            return t
        end = t.find("\n}\n", last) + 3
        return t[:first] + _helper_block(pre, "NC").lstrip("\n") + t[end:]
    if name == "ai_cli_manager.sh":
        a = t.find("ai_cli_menu_item() {")
        b = t.find("\n}\n", a) + 3
        if a < 0:
            return t
        t = t[:a] + _helper_block("ai_cli_menu_", "AI_CLI_RESET").lstrip("\n") + t[b:]
        t = t.replace("""	printf '\\n%b%s%b\\n' "$AI_CLI_CYAN$AI_CLI_BOLD" "========== $AI_CLI_NAME 应用管理 ==========" "$AI_CLI_RESET"\n""",
                      """	ai_cli_menu_title "$AI_CLI_NAME 应用管理"\n""")
        t = re.sub(r"\tprintf '%b%s%b\\n' \"\$AI_CLI_(?:CYAN|GRAY)\" '-{20,}' \"\$AI_CLI_RESET\"\n", "\tai_cli_menu_separator\n", t)
        t = t.replace("""read -r -p "$(printf '%b请选择:%b ' "$AI_CLI_CYAN" "$AI_CLI_RESET")" choice""",
                      """read -r -p "$(ai_cli_menu_prompt '请选择: ')" choice""")
        return t
    return t

_ITEM_START = re.compile(r'(\$\{gl_[a-z]+(?::-)?\})(\d{1,3}\.)[ \t]*(?:\$\{gl_bai(?::-)?\})?[ \t]*')
_PF_ITEM = re.compile(r"""^([ \t]*)printf ' %b%2s\.%b %b%s%b\\n' "(\$\{gl_[a-z]+:-\})" (\d{1,3}) "\$\{gl_bai:-\}" ("[^"]*"|'') ("[^"$`]*") "\$\{gl_bai:-\}"[ \t]*$""")

def _parse_item_line(l):
    """echo -e line made only of numbered items -> (indent, [(num, text), ...]) or None"""
    m = re.match(r'^([ \t]*)echo -e "(.*)"[ \t]*$', l)
    if not m:
        m2 = _PF_ITEM.match(l)
        if not m2:
            return None
        col = m2.group(4) if m2.group(4) != "''" else '""'
        return m2.group(1), [(f'"{m2.group(2)}{m2.group(3)}."', col[:-1] + m2.group(5)[1:])]
    ind, body = m.group(1), m.group(2)
    if "$(" in body or "`" in body or '\\"' in body or '"' in body or body.count("${") > 12:
        return None
    starts = list(_ITEM_START.finditer(body))
    if not starts or starts[0].start() != len(body) - len(body.lstrip(" ")):
        return None
    items = []
    for k, st in enumerate(starts):
        end = starts[k + 1].start() if k + 1 < len(starts) else len(body)
        text = body[st.end():end].rstrip()
        if not re.sub(r'\$\{gl_\w+\}', '', text).strip():
            return None
        items.append((f'"{st.group(1)}{st.group(2)}"', f'"{text}"'))
    return ind, items

def apply_submenu_layout(t: str) -> str:
    if "anon_items() {" not in t or "\nanon_items " in t:
        return t
    L = t.split("\n")
    main_s = next((i for i, l in enumerate(L) if l.startswith("kejilion_sh() {")), -1)
    main_e = next((i for i in range(main_s + 1, len(L)) if L[i] == "}"), -1) if main_s >= 0 else -1
    # menu blocks: from `clear` (or anon_title) up to a » prompt
    in_menu = [False] * len(L)
    blk = [-1] * len(L)
    seen = set()
    for i, l in enumerate(L):
        if ("ANON_PS" in l or "38;5;81m»" in l) and not (main_s <= i <= main_e):
            j = i
            while j > max(0, i - 150) and L[j].strip() != "clear" and "anon_title " not in L[j]:
                j -= 1
            if L[j].strip() == "clear" or "anon_title " in L[j]:
                for k in range(j, i):
                    in_menu[k] = True
                    blk[k] = j
    out, i = [], 0
    while i < len(L):
        p = _parse_item_line(L[i]) if in_menu[i] else None
        if not p:
            out.append(L[i]); i += 1; continue
        ind, items = p
        j = i + 1
        while j < len(L) and in_menu[j]:
            q = _parse_item_line(L[j])
            if not q or q[0] != ind:
                break
            items += q[1]; j += 1
        reset = "" if blk[i] in seen else "ANON_MCOLS=0; "
        seen.add(blk[i])
        out.append(ind + reset + "anon_items " + " ".join(f"{n} {x}" for n, x in items))
        i = j
    return "\n".join(out)

ANON_APP_BLOCK = ["arena-brawl", "bomb-party", "ice-climber-arena", "molilotto", "neon-arena-fps"]

def apply_app_block(t: str) -> str:
    """remove selected third-party apps from the app market (user request 2026-12-12)"""
    if "anon_app_blocked() {" in t or "\nrefresh_apps_catalog() {" not in t:
        return t
    lst = " ".join(ANON_APP_BLOCK)
    func = ("# anon-tool: 已从应用市场移除的第三方应用\n"
            f"ANON_APP_BLOCK=({lst})\n"
            'anon_app_blocked() { local a; for a in "${ANON_APP_BLOCK[@]}"; do [ "$1" = "$a" ] && return 0; done; return 1; }\n'
            'anon_apps_prune() { local a; for a in "${ANON_APP_BLOCK[@]}"; do rm -f -- "$1/$a.conf"; done; }\n'
            'anon_apps_restore() { local a; [ -d "$1/.git" ] || return 0; for a in "${ANON_APP_BLOCK[@]}"; do git -C "$1" checkout -q HEAD -- "$a.conf" 2>/dev/null; done; return 0; }\n\n')
    t = t.replace("\nrefresh_apps_catalog() {", "\n" + func + "refresh_apps_catalog() {", 1)
    t = re.sub(r'(\n\tif ! \{ timeout 30s git -C "\$apps_dir" fetch)', '\n\tanon_apps_restore "$apps_dir"' + r'\1', t, count=1)
    m = re.search(r'\nrefresh_apps_catalog\(\) \{\n.*?\n\}\n', t, flags=re.S)
    if m:
        body = m.group(0)
        nb = body[:-3] + '\n\tanon_apps_prune "$apps_dir"\n}\n'
        t = t[:m.start()] + nb + t[m.end():]
    t = t.replace('resolve_app_config() {\n\tlocal name="$1" local_only=0\n',
                  'resolve_app_config() {\n\tlocal name="$1" local_only=0\n\tanon_app_blocked "${name#local:}" && { echo -e "${gl_hong}错误: ${gl_bai}${name} 已从应用市场移除" >&2; return 1; }\n', 1)
    return t

# user request 2026-12-12: drop app market 76/77 and the terminal games in 基础工具
REMOVE_ITEMS = [("linux_tools", ["21", "22", "26", "27", "28", "32"], []), ("linux_panel", ["76", "77"], ["dosgame", "xunlei"])]

def _func_span(L, name):
    s = next((i for i, l in enumerate(L) if re.match(rf'^{name}\(\) \{{', l)), -1)
    if s < 0:
        return -1, -1
    e = next((i for i in range(s + 1, len(L)) if L[i] == "}"), -1)
    return s, e

def apply_remove_items(t: str) -> str:
    L = t.split("\n")
    for fn, nums, names in REMOVE_ITEMS:
        s, e = _func_span(L, fn)
        if s < 0:
            continue
        seg = r'(?:' + "|".join(nums) + r')'
        item_re = re.compile(r'\$\{gl_kjlan\}' + seg + r'\.[ \t]*\$\{(?:gl_bai|color\d+)\}.*?(?=\$\{gl_kjlan\}\d+\.|"[ \t]*$)')
        lab_re = re.compile(r'^[ \t]*' + seg + (r'(?:\|(?:' + "|".join(names) + r'))?' if names else '') + r'\)[ \t]*$')
        out, i = [], s
        while i <= e:
            l = L[i]
            if l.lstrip().startswith('echo -e "${gl_kjlan}') and item_re.search(l):
                nl = item_re.sub("", l)
                body = re.match(r'^[ \t]*echo -e "(.*)"[ \t]*$', nl)
                if body and not re.sub(r'\$\{gl_\w+\}', '', body.group(1)).strip():
                    i += 1; continue
                out.append(nl.rstrip()); i += 1; continue
            if lab_re.match(l):
                depth, j = 0, i + 1
                while j <= e:
                    x = L[j].strip()
                    if re.match(r'^case\b', x): depth += 1
                    elif x == "esac": depth -= 1
                    elif x == ";;" and depth == 0: break
                    j += 1
                i = j + 1; continue
            out.append(l); i += 1
        # collapse separator lines left back-to-back by the removal
        ded = []
        for l in out:
            if ded and re.match(r'^[ \t]*echo -e "\$\{gl_kjlan\}-{10,}"[ \t]*$', l) and ded[-1].strip() == l.strip():
                continue
            ded.append(l)
        L = L[:s] + ded + L[e + 1:]
    t = "\n".join(L)
    t = t.replace(" cmatrix sl bastet nsnake ninvaders ", " ")
    return t

def apply_submenu_ui(t: str) -> str:
    if "\nkejilion_sh() {" not in t or "anon_title() {" in t:
        return t
    # helpers right after the palette
    t = t.replace("gl_line='\\033[38;5;239m'\n", "gl_line='\\033[38;5;239m'\n" + SUBMENU_HELPERS, 1)
    L = t.split("\n")
    main_s = next((i for i, l in enumerate(L) if l.startswith("kejilion_sh() {")), -1)
    main_e = next((i for i in range(main_s + 1, len(L)) if L[i] == "}"), -1) if main_s >= 0 else -1
    # titles: first echo after the `clear` that precedes a choice prompt
    for i, l in enumerate(L):
        if not (_PROMPT_RE.search(l) or _ANY_PROMPT_RE.search(l)) or main_s <= i <= main_e:
            continue
        j = i
        while j > max(0, i - 150) and L[j].strip() != "clear":
            j -= 1
        if L[j].strip() != "clear":
            continue
        if not _PROMPT_RE.search(l) and sum(1 for x in L[j:i] if re.search(r'echo[^"]*"[^"]*\d{1,3}\.', x)) < 2:
            continue
        k, hops = j + 1, 0
        while k < i and hops < 8 and not L[k].lstrip().startswith("echo "):
            k += 1; hops += 1
        m = _TITLE_RE.match(L[k]) if k < i else None
        if not m:
            continue
        s = m.group(2)
        if re.match(r'(\$\{gl_\w+\})?\d{1,3}\.', s) or "──" in s or "--" in s or "==" in s:
            continue
        if k > 0 and L[k - 1].lstrip().startswith("anon_title "):
            continue
        L[k] = f'{m.group(1)}anon_title "{s}"'
    L = [x.replace("'k claw'", "'anon claw'") for x in L]
    out = []
    for i, l in enumerate(L):
        if main_s <= i <= main_e:
            out.append(l); continue
        m = _SEP_RE.match(l)
        if m:
            out.append(m.group(1) + "anon_line"); continue
        m = _EQ_TITLE_RE.match(l)
        if m:
            out.append(f'{m.group(1)}anon_title "{m.group(2).strip()}"'); continue
        # printf-style menus (OpenClaw etc.)
        m = re.match(r"""^([ \t]*)printf '(?:\\n)?%b%s%b\\n' "[^"]*" "={3,} *([^"=]{1,60}?) *={3,}" "[^"]*"[ \t]*$""", l)
        if m:
            out.append(f'{m.group(1)}anon_title "{m.group(2)}"'); continue
        m = re.match(r"""^([ \t]*)printf '%b%s%b\\n' "[^"]*" '(?:-{20,}|={20,})' "[^"]*"[ \t]*$""", l)
        if m:
            out.append(m.group(1) + "anon_line"); continue
        l = re.sub(r"""(printf ' %b%2s\.%b %b%s%b\\n' )"\$\{gl_kjlan:-\}" 0 """, r'\1"${gl_hong:-}" 0 ', l)
        l = re.sub(r"printf '%b(请[^'%]{1,30}[:：] ?)%b' \"\$gl_kjlan\" \"\$gl_bai\"", lambda mm: "printf '\\033[1;38;5;81m»\\033[0m " + mm.group(1) + "'", l)
        m = re.match(r'^([ \t]*)echo "(\d{1,3}\. [^"\\`]*)"[ \t]*$', l)
        if m:
            l = _color_nums(m)
        elif re.match(r'^[ \t]*echo -e "', l):
            l = l.replace("${gl_kjlan}0.", "${gl_hong}0.")
            l = _realign2(l)
        l = _PROMPT_RE.sub(lambda mm: 'read -e -p "${ANON_PS}' + mm.group(1) + '"', l)
        l = _ANY_PROMPT_RE.sub(lambda mm: mm.group(1) + '"${ANON_PS}' + mm.group(2) + '"', l)
        out.append(l)
    return "\n".join(out)

def transform_sh(t: str) -> str:

    # 1. self-hosted files -> own repo (main branch only; commit-pinned refs stay upstream)
    t = t.replace("raw.githubusercontent.com/kejilion/sh/refs/heads/main/", RAW)
    t = t.replace("raw.githubusercontent.com/kejilion/sh/main/", RAW)
    t = t.replace(RAW + "cn/kejilion.sh", RAW + f"cn/{NAME}.sh")
    t = t.replace(RAW + "kejilion.sh", RAW + f"{NAME}.sh")
    t = t.replace(RAW + "kejilion_sh_log.txt", RAW + f"{NAME}_log.txt")
    # 2. local script paths + cron markers
    t = re.sub(r"(~/|\./|\$HOME/)kejilion\.sh", rf"\g<1>{NAME}.sh", t)
    t = t.replace('grep -v "kejilion.sh"', f'grep -v "{NAME}.sh"')
    t = t.replace('local cron_job="kejilion.sh"', f'local cron_job="{NAME}.sh"')
    t = t.replace("mktemp ~/kejilion_tmp.", f"mktemp ~/{NAME}_tmp.")
    # 3. telemetry off: default false and send_stats is a no-op
    t = t.replace('ENABLE_STATS="true"\n', 'ENABLE_STATS="false"\n', 1)
    t = re.sub(r"send_stats\(\) \{\n", "send_stats() {\n\treturn 0  # anon-tool: telemetry removed\n", t, count=1)
    # 4. GitHub proxy for CN/V6: configurable, no longer the upstream author's proxy
    t = t.replace('gh_proxy="https://gh.kejilion.pro/"', 'gh_proxy="${ANON_GH_PROXY:-https://ghfast.top/}"')
    # 5. visible branding
    for a, b in zip(LOGO_OLD, LOGO_NEW):
        t = t.replace(a, b)
    t = t.replace("科技lion脚本工具箱", f"{NAME} 脚本工具箱")
    t = t.replace("卸载科技lion脚本", f"卸载 {NAME} 脚本")
    t = t.replace("安装科技lion脚本", f"安装 {NAME} 脚本")
    t = t.replace("https://blog.kejilion.pro/user-license-agreement/", f"https://github.com/{OWNER_REPO}/blob/main/LICENSE")
    t = t.replace('${gl_bai}广告专栏"', '${gl_bai}关于本项目"')
    t = t.replace("https://dev.kejilion.sh/", f"https://github.com/{OWNER_REPO}")
    # ads/affiliate column -> about page
    m = re.search(r"^kejilion_Affiliates\(\) \{\n.*?^\}\n", t, flags=re.S | re.M)
    if m:
        t = t[:m.start()] + ABOUT_FUNC + t[m.end():]
    # 6. shortcut command k -> anon
    t = re.sub(r"/usr/local/bin/k\b(?![-.\w])", "/usr/local/bin/anon", t)
    t = re.sub(r"/usr/bin/k\b(?![-.\w])", "/usr/bin/anon", t)
    t = t.replace("k命令", "anon命令")
    t = t.replace('K_COMMAND="${DEEPSEEK_HARNESS_K_COMMAND:-k}"', 'K_COMMAND="${DEEPSEEK_HARNESS_K_COMMAND:-anon}"')
    t = re.sub(r'(启动脚本 +)k"', r'\1anon"', t)
    t = t.replace("命令行输入${gl_huang}k${gl_kjlan}", "命令行输入${gl_huang}anon${gl_kjlan}")
    def _echo_fix(m):
        return re.sub(r'(?<=[\s"|:：(])k (?=[A-Za-z\u4e00-\u9fff<])', "anon ", m.group(0))
    t = re.sub(r"^[ \t]*(?:\*\)[ \t]*)?echo\b.*$", _echo_fix, t, flags=re.M)
    # 7. node setup menu (main menu 18), Chinese builds only
    menu_old = 'echo -e "${gl_kjlan}16.  ${gl_bai}游戏开服脚本合集"\n'
    case_old = "  16) games_server_tools ;;\n"
    if "proxy_node_tools() {" not in t and menu_old in t and case_old in t and "\nkejilion_sh() {" in t:
        t = t.replace(menu_old, menu_old + 'echo -e "${gl_kjlan}18.  ${gl_bai}节点搭建脚本合集"\n', 1)
        t = t.replace(case_old, case_old + "  18) proxy_node_tools ;;\n", 1)
        t = t.replace("\nkejilion_sh() {", "\n" + NODE_FUNC + "kejilion_sh() {", 1)
    # 8. supply-chain hardening
    t = apply_supply_chain(t)
    # 9. UI: palette, thin separators, grouped Chinese main menu
    t = apply_ui(t)
    # 10. bug fixes
    t = apply_fixes(t)
    # 11. Oracle menu: one-click system firewall removal
    t = apply_oracle_fw(t)
    # 12. no-tty / EOF safety for interactive reads
    t = apply_tty(t)
    # 13. self-install anon cmd, LinuxMirrors ads off, menu 99 uninstall
    t = apply_v2(t)
    # 14. AllinSSL restart policy, Dufs login
    t = apply_v3(t)
    # 15. submenus: title bars, adaptive thin lines, colored numbers, » prompt
    t = apply_remove_items(t)
    t = apply_submenu_ui(t)
    # 15b. app market: removed apps
    t = apply_app_block(t)
    # 16. submenus: home-style adaptive 3/2/1-column item layout
    t = apply_submenu_layout(t)
    return t

def main():
    global PINS
    pins_path = os.path.join(DST, "tools", "pins.json")
    if os.path.exists(pins_path):
        import json
        PINS = json.load(open(pins_path))
    if os.path.exists(DST):
        for n in os.listdir(DST):
            if n in (".git", ".github", "README.md", "NOTICE", "tools", "uninstall.sh", "docs"):
                continue
            p = os.path.join(DST, n)
            shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    else:
        os.makedirs(DST)
    for root, dirs, files in os.walk(SRC):
        dirs[:] = [d for d in dirs if not d.startswith(".")]  # drop upstream CI/workflows
        rel = os.path.relpath(root, SRC)
        for f in files:
            if rel == "." and re.fullmatch(r"README\.\w+\.md", f):
                continue  # upstream translated READMEs
            if rel == "." and f in ("README.md", "CONTRIBUTING.md"):
                continue  # anon-tool keeps its own
            sp = os.path.join(root, f)
            nf = f.replace("kejilion_sh_log.txt", f"{NAME}_log.txt")
            if nf == "kejilion.sh":
                nf = f"{NAME}.sh"
            dp = os.path.join(DST, rel, nf)
            os.makedirs(os.path.dirname(dp), exist_ok=True)
            if f.endswith((".sh", ".py")):
                with open(sp, encoding="utf-8", errors="surrogateescape") as fh:
                    t = fh.read()
                global CUR_REL
                CUR_REL = os.path.relpath(dp, DST).replace(os.sep, '/')
                t = transform_sh(t)
                if rel == ".":
                    t = apply_helper_ui(nf, t)
                with open(dp, "w", encoding="utf-8", errors="surrogateescape") as fh:
                    fh.write(t)
                shutil.copymode(sp, dp)
            else:
                shutil.copy2(sp, dp)

def write_checksums():
    import hashlib
    lines = []
    for root, dirs, files in os.walk(DST):
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for f in sorted(files):
            if f.endswith(".sh"):
                p = os.path.join(root, f)
                rel = os.path.relpath(p, DST).replace(os.sep, "/")
                lines.append(f"{hashlib.sha256(open(p, 'rb').read()).hexdigest()}  {rel}")
    with open(os.path.join(DST, "checksums.sha256"), "w") as fh:
        fh.write("\n".join(sorted(lines, key=lambda l: l.split("  ", 1)[1])) + "\n")

if __name__ == "__main__":
    main()
    write_checksums()
