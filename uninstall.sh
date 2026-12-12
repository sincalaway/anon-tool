#!/usr/bin/env bash
# anon-tool 一键卸载
#   bash uninstall.sh                 交互选择
#   bash uninstall.sh --script        只卸载脚本本体
#   bash uninstall.sh --all           本体 + 用它装的 Docker 应用、LDNMP 网站及数据
#   bash uninstall.sh --all --docker  再加上卸载 Docker 引擎本身
#   -y / --yes                        跳过确认（谨慎）

set -u
red='\033[31m'; green='\033[32m'; yellow='\033[33m'; plain='\033[0m'

MODE=""; RM_DOCKER=0; YES=0
for a in "$@"; do
	case "$a" in
		--script) MODE=script ;;
		--all) MODE=all ;;
		--docker) RM_DOCKER=1 ;;
		-y|--yes) YES=1 ;;
		-h|--help) sed -n '2,8p' "$0" 2>/dev/null; exit 0 ;;
		*) echo "未知参数：$a"; exit 1 ;;
	esac
done

if [ "$(id -u)" != 0 ]; then echo -e "${red}请用 root 运行${plain}"; exit 1; fi

# curl | bash 时从终端读输入
ask() {
	local r=""
	if [ -t 0 ]; then read -r -p "$1" r || r=""
	else { read -r -p "$1" r < /dev/tty; } 2>/dev/null || r=""
	fi
	echo "$r"
}

if [ -z "$MODE" ]; then
	echo "anon-tool 卸载"
	echo "  1. 只卸载脚本本体（应用和数据全部保留）"
	echo "  2. 本体 + 用它装过的 Docker 应用、LDNMP 网站及其数据"
	echo "  0. 取消"
	case "$(ask '请选择: ')" in
		1) MODE=script ;;
		2) MODE=all ;;
		*) echo "已取消"; exit 0 ;;
	esac
fi

has_docker() { command -v docker >/dev/null 2>&1 && docker info >/dev/null 2>&1; }

remove_apps() {
	local targets=() c wd mounts
	if has_docker; then
		for c in $(docker ps -aq); do
			wd=$(docker inspect -f '{{index .Config.Labels "com.docker.compose.project.working_dir"}}' "$c" 2>/dev/null)
			mounts=$(docker inspect -f '{{range .Mounts}}{{.Source}} {{end}}' "$c" 2>/dev/null)
			if [[ "$wd" =~ ^/home/(docker|web)(/|$) ]] || [[ " $mounts" =~ \ /home/(docker|web)(/|\ |$) ]]; then
				targets+=("$c")
			fi
		done
	fi

	echo
	echo -e "${yellow}将删除：${plain}"
	if [ ${#targets[@]} -gt 0 ]; then
		docker inspect -f '  容器 {{.Name}}  ({{.Config.Image}})' "${targets[@]}" | sed 's#容器 /#容器 #'
	else
		echo "  （没有找到 anon-tool 装的容器）"
	fi
	for d in /home/docker /home/web; do
		[ -d "$d" ] && echo "  目录 $d  ($(du -sh "$d" 2>/dev/null | cut -f1))"
	done
	echo "  crontab 里 anon-tool / 建站相关的定时任务"
	echo -e "${red}网站、数据库、应用数据都会被永久删除，无法恢复。请先备份。${plain}"
	if [ "$YES" != 1 ] && [ "$(ask '确认请输入 yes: ')" != yes ]; then echo "已取消"; exit 0; fi

	if [ ${#targets[@]} -gt 0 ]; then
		local images volumes
		images=$(docker inspect -f '{{.Config.Image}} {{.Image}}' "${targets[@]}" 2>/dev/null | tr ' ' '\n' | awk 'NF && !s[$0]++')
		volumes=$(docker inspect -f '{{range .Mounts}}{{if eq .Type "volume"}}{{.Name}} {{end}}{{end}}' "${targets[@]}" 2>/dev/null | tr ' ' '\n' | sort -u)
		# compose 项目先 down，顺带清掉它建的网络
		if docker compose version >/dev/null 2>&1; then
			find /home/docker /home/web -maxdepth 3 \( -name 'docker-compose.y*ml' -o -name 'compose.y*ml' \) 2>/dev/null | while read -r f; do
				docker compose -f "$f" down --remove-orphans </dev/null >/dev/null 2>&1
			done
		fi
		docker rm -f "${targets[@]}" >/dev/null 2>&1
		for v in $volumes; do docker volume rm "$v" >/dev/null 2>&1; done
		for i in $images; do docker rmi "$i" >/dev/null 2>&1; done   # 仍被其他容器使用的镜像会自动跳过
		echo -e "${green}已删除 ${#targets[@]} 个容器及其镜像、数据卷${plain}"
	fi
	rm -rf /home/docker /home/web
	if command -v crontab >/dev/null 2>&1 && crontab -l >/dev/null 2>&1; then
		crontab -l | grep -vE 'anon-tool\.sh|/home/docker|/home/web|auto_cert_renewal|docker exec nginx' | crontab -
	fi
	rm -f ~/auto_cert_renewal*.sh
}

remove_docker() {
	if has_docker && [ -n "$(docker ps -aq)" ]; then
		echo -e "${yellow}还有其他容器在用 Docker：${plain}"
		docker ps -a --format '  {{.Names}} ({{.Image}})'
	fi
	if [ "$YES" != 1 ] && [ "$(ask '确认卸载 Docker 引擎并删除 /var/lib/docker？输入 yes: ')" != yes ]; then
		echo "已跳过 Docker 卸载"; return
	fi
	systemctl disable --now docker docker.socket containerd >/dev/null 2>&1
	local pkgs="docker-ce docker-ce-cli docker-ce-rootless-extras containerd.io docker-compose-plugin docker-buildx-plugin docker.io docker-compose"
	if command -v apt-get >/dev/null 2>&1; then
		# apt 遇到没装的包名会整体失败，只传已安装的
		local installed
		installed=$(dpkg-query -W -f='${Package} ${Status}\n' $pkgs 2>/dev/null | awk '/ installed$/{print $1}')
		[ -n "$installed" ] && DEBIAN_FRONTEND=noninteractive apt-get purge -y $installed >/dev/null 2>&1
		apt-get autoremove -y >/dev/null 2>&1
	elif command -v dnf >/dev/null 2>&1; then dnf remove -y $pkgs docker >/dev/null 2>&1
	elif command -v yum >/dev/null 2>&1; then yum remove -y $pkgs docker >/dev/null 2>&1
	elif command -v apk >/dev/null 2>&1; then apk del docker docker-cli-compose >/dev/null 2>&1
	fi
	rm -rf /var/lib/docker /var/lib/containerd /etc/docker
	echo -e "${green}Docker 已卸载${plain}"
}

remove_script() {
	if command -v crontab >/dev/null 2>&1 && crontab -l >/dev/null 2>&1; then
		crontab -l | grep -v 'anon-tool\.sh' | crontab -
	fi
	for f in /usr/local/bin/* /usr/bin/*; do
		[ -L "$f" ] && [ "$(readlink "$f")" = /usr/local/bin/anon ] && rm -f "$f"
	done
	rm -f /usr/local/bin/anon /usr/bin/anon ~/anon-tool.sh ~/anon-tool.sh.bak ~/anon-tool_tmp.*
	echo -e "${green}anon-tool 脚本本体已卸载${plain}"
}

if [ "$MODE" = all ]; then
	remove_apps
	if [ "$RM_DOCKER" != 1 ] && command -v docker >/dev/null 2>&1 && [ "$YES" != 1 ]; then
		[ "$(ask '要不要连 Docker 引擎一起卸载？(y/N): ')" = y ] && RM_DOCKER=1
	fi
	[ "$RM_DOCKER" = 1 ] && remove_docker
fi
remove_script

if [ "$MODE" = all ]; then
	echo
	echo "以下内容不会自动还原，需要的话请手动处理："
	echo "  · 节点脚本（3X-UI、sing-box 等）：用它们自带的卸载命令"
	echo "  · 宝塔、1Panel 等非 Docker 面板：用各自官方卸载命令"
	echo "  · 系统调整：BBR/内核参数、虚拟内存、SSH 端口、防火墙规则、时区等"
fi
