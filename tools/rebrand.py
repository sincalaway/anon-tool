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
    return t

def main():
    if os.path.exists(DST):
        for n in os.listdir(DST):
            if n in (".git", "README.md", "NOTICE", "tools"):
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
                t = transform_sh(t)
                with open(dp, "w", encoding="utf-8", errors="surrogateescape") as fh:
                    fh.write(t)
                shutil.copymode(sp, dp)
            else:
                shutil.copy2(sp, dp)

if __name__ == "__main__":
    main()
