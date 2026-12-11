# anon-tool

一款全功能的 Linux 服务器管理脚本：系统维护、Docker、LDNMP 建站、应用市场、网络测试、节点搭建、安全防护，一个菜单全搞定。

> 基于 [kejilion/sh](https://github.com/kejilion/sh) 修改，遵循 Apache-2.0 协议。原作者版权归 kejilion 所有，详见 [NOTICE](NOTICE) 与 [LICENSE](LICENSE)。

## 一键运行

使用 `root` 用户执行：

```bash
bash <(curl -sL https://raw.githubusercontent.com/sincalaway/anon-tool/main/anon-tool.sh)
```

国内服务器若无法直连 GitHub，可走加速代理：

```bash
bash <(curl -sL https://ghfast.top/https://raw.githubusercontent.com/sincalaway/anon-tool/main/anon-tool.sh)
```

首次运行后输入 `anon` 即可再次打开主菜单（系统工具里可再加自定义快捷命令）。

## 占用空间

| 内容 | 位置 | 大小 |
| --- | --- | --- |
| 脚本本体 | `~/anon-tool.sh` | 约 1.3 MB |
| 快捷命令 | `/usr/local/bin/anon`（`/usr/bin/anon` 为软链接） | 约 1.3 MB |
| 更新时的备份 | `~/anon-tool.sh.bak` | 约 1.3 MB |
| 应用市场目录（用到时才下载） | `~/apps` | 约 0.5 MB |

脚本自身合计约 4 MB。真正占空间的是通过它安装的 Docker、网站、数据库和节点程序，大小取决于你装了什么。

## 主菜单功能说明

### 系统管理

| 编号 | 名称 | 能做什么 |
| --- | --- | --- |
| 1 | 系统信息查询 | 查看 CPU、内存、硬盘、网络流量、IP、地理位置、系统版本和运行时间 |
| 2 | 系统更新 | 自动识别发行版，一键更新所有系统软件包 |
| 3 | 系统清理 | 清理软件包缓存、旧内核、日志和临时文件，释放磁盘空间 |
| 4 | 基础工具 | 一键安装 curl、wget、htop、btop、tmux、vim、nano、git、ncdu、ffmpeg 等常用工具，还有屏保和终端小游戏 |
| 5 | BBR管理 | 查看当前 TCP 拥塞算法，开启或关闭 BBRv3 加速 |
| 13 | 系统工具 | 30 多项系统设置：修改 SSH 端口和密码、密钥登录、虚拟内存、时区、主机名、DNS 优化、防火墙、定时任务、SSH 防爆破、一键重装系统、内核参数优化、病毒扫描、TG 机器人监控预警等 |

### 容器与建站

| 编号 | 名称 | 能做什么 |
| --- | --- | --- |
| 6 | Docker管理 | 安装和更新 Docker，管理容器、镜像、网络、卷，更换镜像源，开关 IPv6，备份迁移还原整个 Docker 环境 |
| 10 | LDNMP建站 | 一键搭建 Nginx + MySQL + PHP + Redis 环境，安装 WordPress、Discuz、Typecho、Halo、苹果CMS、可道云、Bitwarden 等网站；支持反向代理、负载均衡、四层转发、站点重定向、全站备份还原、定时远程备份、WAF 防护 |
| 11 | 应用市场 | 100 多款 Docker 应用一键部署，如宝塔、1Panel、哪吒探针、OpenList、qBittorrent、邮件服务器、聊天系统等，已安装的会标绿 |
| 12 | 后台工作区 | 基于 tmux 的后台会话，断开 SSH 后任务继续跑；可开 10 个工作区、SSH 常驻模式、向后台注入命令 |
| 17 | KPanel Web管理面板 | 安装上游 kejilion 的网页版管理面板，用浏览器管理服务器 |

### 网络与节点

| 编号 | 名称 | 能做什么 |
| --- | --- | --- |
| 7 | WARP管理 | 安装和管理 Cloudflare WARP，给服务器加 IPv4/IPv6 出口或解锁流媒体 |
| 8 | 测试脚本合集 | 流媒体与 ChatGPT 解锁检测、IP 质量体检、三网回程路由、三网测速、网络质量体检、CPU 和综合性能跑分（yabs、bench、融合怪等） |
| 18 | 节点搭建脚本合集 | 14 款常用第三方节点脚本，每项都有「安装/管理」和「卸载」两个选项，详见下表 |
| 14 | 服务器集群控制 | 添加多台服务器，批量执行更新、清理、装 Docker、开 BBR3、设时区等操作，或批量运行自定义命令 |

### 其他

| 编号 | 名称 | 能做什么 |
| --- | --- | --- |
| 9 | 甲骨文云脚本合集 | 闲置机器保活、DD 重装系统、开启 root 密码登录、IPv6 恢复，以及一键解除系统防火墙（7 号，重启后依然有效；云端安全列表仍需在控制台放行） |
| 16 | 游戏开服脚本合集 | 一键开设幻兽帕鲁、我的世界服务器 |
| 15 | 关于本项目 | 项目地址、上游与许可信息 |
| 00 | 脚本更新 | 下载最新版并做 SHA256 校验，校验不通过自动保留旧版 |
| 0 | 退出脚本 | |

## 节点搭建脚本合集（菜单 18）

| 编号 | 脚本 | 能做什么 |
| --- | --- | --- |
| 1 | 3X-UI（MHSanaei） | 网页面板管理 Xray，支持 VLESS、VMess、Trojan、Reality 等多协议多用户 |
| 2 | S-UI（alireza0） | 网页面板管理 sing-box，支持 Hysteria2、TUIC、Reality 等 |
| 3 | v2ray-agent（mack-a） | 八合一脚本，Xray 和 sing-box 双核，自动申请证书，支持多种协议组合 |
| 4 | 233boy sing-box | 简洁的 sing-box 一键脚本，命令行添加和管理配置 |
| 5 | 233boy Xray | 简洁的 Xray 一键脚本 |
| 6 | fscarmen sing-box | sing-box 全家桶，多协议一键安装并输出订阅 |
| 7 | sing-box-yg（yonggekkk） | sing-box 精装桶，多协议共存，含 Argo 隧道与 WARP 分流 |
| 8 | Hysteria2 官方 | 官方安装脚本，部署 Hysteria2 服务端 |
| 9 | fscarmen ArgoX | Argo 隧道 + Xray，通过 Cloudflare 隧道出站，无需开放端口 |
| 10 | yonggekkk ArgoSBX | 无交互小钢炮，一条命令部署 Argo 隧道等节点 |
| 11 | eooce sing-box（老王） | sing-box 四合一：Reality、Hysteria2、TUIC、Argo |
| 12 | Snell（jinqians） | Snell v4/v5/v6 + SS2022 + ShadowTLS，适合 Surge 用户 |
| 13 | Xray_bash_onekey（hello-yunshu） | Xray Reality/TLS/xHTTP + Nginx 管理脚本 |
| 14 | NoBrand（ike-sh） | Mieru、Snell、Hysteria2、TUIC、Reality 多协议 |

以上均为第三方脚本，运行时从各自作者仓库下载最新版，请自行判断其可靠性。v2ray-agent、sing-box-yg、Snell 的卸载需在其自带菜单中操作，选卸载时会给出提示。

## 与上游的区别

- 品牌改为 anon-tool，脚本文件为 `anon-tool.sh`，快捷命令为 `anon`
- 全新配色：256 色主题、细线分隔、主菜单分组彩色标题栏
- 新增菜单 18「节点搭建脚本合集」
- 甲骨文云菜单新增「解除甲骨文系统防火墙」
- 修复「开放所有端口」重启后恢复旧拦截规则的问题
- 自更新、更新日志、辅助脚本均从本仓库下载，且自更新强制 SHA256 校验
- 默认直连 GitHub，只有直连不通时才用加速代理；可用环境变量 `ANON_GH_PROXY` 指定代理，设为 `https://` 可强制直连
- 上游 kejilion 的 Nginx 模板、Docker 模板、配置文件、应用市场等仓库锁定到固定提交（见 `tools/pins.json`），上游改动不会自动影响本脚本
- 移除使用统计上报，广告栏替换为「关于本项目」

## 同步上游

```bash
git clone --depth 1 https://github.com/kejilion/sh.git ../upstream
python3 tools/rebrand.py ../upstream .
```

`rebrand.py` 会重新生成所有脚本和 `checksums.sha256`。如需更新上游依赖版本，审查改动后修改 `tools/pins.json` 再运行。

## 注意

脚本包含软件安装、网络、防火墙、磁盘等系统级操作，执行前请阅读提示并备份重要数据。
