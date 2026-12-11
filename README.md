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
| 11 | 应用市场 | 123 款内置应用加 55 款第三方应用一键部署，如宝塔、1Panel、哪吒探针、OpenList、Vaultwarden、Beszel 等，详见下方「应用市场」 |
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

## 应用市场（菜单 11）

所有应用均以 Docker 部署，选中后可安装、更新、卸载、查看访问地址，已安装的显示为绿色。菜单里的 `b` / `r` 可一键备份 / 还原全部应用数据。

### 内置应用

| 编号 | 应用 | 用途 |
| --- | --- | --- |
| 1 | 宝塔面板官方版 | 宝塔官方 Linux 面板，可视化管理网站、数据库、FTP |
| 2 | aaPanel宝塔国际版 | 宝塔国际版，英文界面，功能同宝塔 |
| 3 | 1Panel新一代管理面板 | 现代化开源 Linux 管理面板，基于容器管理网站和应用 |
| 4 | NginxProxyManager可视化面板 | 可视化配置 Nginx 反向代理，自动申请 SSL 证书 |
| 5 | OpenList多存储文件列表程序 | 挂载多家网盘和存储，统一浏览、播放、分享（AList 社区分支） |
| 6 | Ubuntu远程桌面网页版 | 浏览器里直接使用的 Ubuntu 图形桌面 |
| 7 | 哪吒探针VPS监控面板 | 轻量 VPS 探针，监控多台服务器状态与流量 |
| 8 | QB离线BT磁力下载面板 | qBittorrent 网页版，BT 和磁力离线下载 |
| 9 | Poste.io邮件服务器程序 | 自建邮件服务器，含收发信与网页邮箱 |
| 10 | RocketChat多人在线聊天系统 | 团队聊天平台，支持音视频通话和文件共享 |
| 11 | 禅道项目管理软件 | 项目管理软件，管理需求、任务、缺陷 |
| 12 | 青龙面板定时任务管理平台 | 定时任务管理平台，运行签到等自动化脚本 |
| 13 | Cloudreve网盘 | 支持多家云存储的私有网盘 |
| 14 | 简单图床图片管理程序 | 简单图床，上传并管理图片外链 |
| 15 | emby多媒体管理系统 | 家庭影音服务器，整理和串流电影剧集 |
| 16 | Speedtest测速面板 | 网页测速面板，测试服务器网速 |
| 17 | AdGuardHome去广告软件 | 全网 DNS 去广告与隐私保护 |
| 18 | onlyoffice在线办公OFFICE | 在线 Office，多人协作编辑文档表格 |
| 19 | 雷池WAF防火墙面板 | 长亭雷池 WAF，网站防火墙防攻击 |
| 20 | portainer容器管理面板 | 图形化管理 Docker 容器、镜像、网络 |
| 21 | VScode网页版 | 浏览器里用的 VS Code 编辑器 |
| 22 | UptimeKuma监控工具 | 网站和服务在线监控，掉线告警 |
| 23 | Memos网页备忘录 | 轻量网页备忘录与碎碎念笔记 |
| 24 | Webtop远程桌面网页版 | 浏览器访问的 Linux 远程桌面（KDE） |
| 25 | Nextcloud网盘 | 私有云盘与协作套件，文件同步、日历、通讯录 |
| 26 | QD-Today定时任务管理框架 | HTTP 定时任务框架，自动签到 |
| 27 | Dockge容器堆栈管理面板 | 管理 Docker Compose 堆栈的面板 |
| 28 | LibreSpeed测速工具 | 轻量网页测速工具 |
| 29 | searxng聚合搜索站 | 隐私聚合搜索引擎，汇总多家搜索结果 |
| 30 | PhotoPrism私有相册系统 | AI 识别分类的私有相册 |
| 31 | StirlingPDF工具大全 | 上百种 PDF 处理工具：合并、拆分、转换、OCR |
| 32 | drawio免费的在线图表软件 | 在线画流程图、架构图 |
| 33 | Sun-Panel导航面板 | 个人导航页，收藏常用网址和服务 |
| 34 | Pingvin-Share文件分享平台 | 自建文件分享平台，生成分享链接 |
| 35 | 极简朋友圈 | 自建极简朋友圈，发动态和图文 |
| 36 | LobeChatAI聊天聚合网站 | 多模型 AI 聊天界面，支持插件与知识库 |
| 37 | MyIP工具箱 | IP 查询工具箱，查 IP、DNS、网速、连通性 |
| 38 | 小雅alist全家桶 | 小雅 Alist 影视资源全家桶 |
| 39 | Bililive直播录制工具 | B 站等平台直播自动录制 |
| 40 | webssh网页版SSH连接工具 | 网页版 SSH 客户端 |
| 41 | 耗子管理面板 | 耗子 Linux 面板，轻量服务器管理 |
| 42 | Nexterm远程连接工具 | 网页远程连接工具，支持 SSH、VNC、RDP |
| 43 | RustDesk远程桌面(服务端) | 自建 RustDesk 远程桌面服务端 |
| 44 | RustDesk远程桌面(中继端) | RustDesk 中继服务器 |
| 45 | Docker加速站 | 自建 Docker 镜像加速站 |
| 46 | GitHub加速站 | 自建 GitHub 下载加速站 |
| 47 | 普罗米修斯监控 | Prometheus + Grafana 企业级监控 |
| 48 | 普罗米修斯(主机监控) | Prometheus 主机指标采集（node-exporter） |
| 49 | 普罗米修斯(容器监控) | Prometheus 容器指标采集（cAdvisor） |
| 50 | 补货监控工具 | 监控商品补货并通知 |
| 51 | PVE开小鸡面板 | 在 PVE 上批量开 LXC/KVM 小鸡的面板 |
| 52 | DPanel容器管理面板 | 轻量 Docker 可视化管理面板 |
| 53 | llama3聊天AI大模型 | 本地运行 Llama 3 大模型聊天 |
| 54 | AMH主机建站管理面板 | AMH 主机建站管理面板 |
| 55 | FRP内网穿透(服务端) | FRP 内网穿透服务端 |
| 56 | FRP内网穿透(客户端) | FRP 内网穿透客户端 |
| 57 | Deepseek聊天AI大模型 | 本地运行 DeepSeek 大模型聊天 |
| 58 | Dify大模型知识库 | 大模型应用开发平台，搭建知识库与 AI 工作流 |
| 59 | NewAPI大模型资产管理 | 大模型 API 网关，统一管理多家 API 密钥与额度 |
| 60 | JumpServer开源堡垒机 | 开源堡垒机，集中管理服务器登录与审计 |
| 61 | 在线翻译服务器 | 自建在线翻译服务（LibreTranslate） |
| 62 | RAGFlow大模型知识库 | 基于深度文档理解的 RAG 知识库 |
| 63 | OpenWebUI自托管AI平台 | 自托管 AI 聊天平台，可接本地模型 |
| 64 | it-tools工具箱 | 开发者常用小工具合集 |
| 65 | n8n自动化工作流平台 | 可视化自动化工作流平台 |
| 66 | yt-dlp视频下载工具 | 网页版视频下载器，支持上千个网站 |
| 67 | ddns-go动态DNS管理工具 | 动态 DNS，自动更新域名解析到本机 IP |
| 68 | AllinSSL证书管理平台 | SSL 证书申请、续期与部署管理 |
| 69 | SFTPGo文件传输工具 | SFTP/FTP/WebDAV 文件传输服务 |
| 70 | AstrBot聊天机器人框架 | QQ、微信、Telegram 等聊天机器人框架 |
| 71 | Navidrome私有音乐服务器 | 私有音乐流媒体服务器 |
| 72 | bitwarden密码管理器 | Vaultwarden 密码管理器，兼容 Bitwarden 客户端 |
| 73 | LibreTV私有影视 | 私有影视聚合播放站 |
| 74 | MoonTV私有影视 | 私有影视聚合播放站，支持多源搜索 |
| 75 | Melody音乐精灵 | 音乐下载与歌单管理工具 |
| 76 | 在线DOS老游戏 | 浏览器里玩 DOS 老游戏 |
| 77 | 迅雷离线下载工具 | 迅雷离线下载 |
| 78 | PandaWiki智能文档管理系统 | AI 驱动的知识库与文档管理 |
| 79 | Beszel服务器监控 | 轻量服务器监控，支持多机与告警 |
| 80 | linkwarden书签管理 | 书签收藏与网页存档 |
| 81 | JitsiMeet视频会议 | 自建视频会议 |
| 82 | gpt-load高性能AI透明代理 | 高性能 AI 接口透明代理，多密钥轮询 |
| 83 | komari服务器监控工具 | 轻量服务器监控探针 |
| 84 | Wallos个人财务管理工具 | 订阅与个人开支追踪 |
| 85 | immich图片视频管理器 | Google 相册替代品，自动备份照片视频 |
| 86 | jellyfin媒体管理系统 | 开源家庭影音服务器 |
| 87 | SyncTV一起看片神器 | 多人同步一起看视频 |
| 88 | Owncast自托管直播平台 | 自建直播平台 |
| 89 | FileCodeBox文件快递 | 匿名口令分享文本和文件，像快递取件码 |
| 90 | matrix去中心化聊天协议 | Matrix 去中心化即时通讯服务器 |
| 91 | gitea私有代码仓库 | 轻量私有 Git 代码托管 |
| 92 | FileBrowser文件管理器 | 网页文件管理器，上传下载、在线编辑 |
| 93 | Dufs极简静态文件服务器 | 极简静态文件服务器，支持上传与 WebDAV |
| 94 | Gopeed高速下载工具 | 高速多线程下载器 |
| 95 | paperless文档管理平台 | 纸质文档扫描归档，OCR 全文搜索 |
| 96 | 2FAuth自托管二步验证器 | 自托管两步验证码管理器 |
| 97 | WireGuard组网(服务端) | WireGuard 组网服务端 |
| 98 | WireGuard组网(客户端) | WireGuard 组网客户端 |
| 99 | DSM群晖虚拟机 | Docker 里运行群晖 DSM 系统 |
| 100 | Syncthing点对点文件同步工具 | 多设备点对点文件同步 |
| 101 | AI视频生成工具 | AI 视频生成工具 |
| 102 | VoceChat多人在线聊天系统 | 轻量自建聊天系统 |
| 103 | Umami网站统计工具 | 隐私友好的网站访问统计 |
| 104 | Stream四层代理转发工具 | 四层 TCP/UDP 端口转发 |
| 105 | 思源笔记 | 本地优先的块级笔记软件 |
| 106 | Drawnix开源白板工具 | 开源白板，画思维导图和流程图 |
| 107 | PanSou网盘搜索 | 网盘资源搜索 |
| 108 | LangBot聊天机器人 | 接入多平台的大模型聊天机器人 |
| 109 | ZFile在线网盘 | 支持多种存储源的在线网盘与文件目录 |
| 110 | Karakeep书签管理 | 书签管理，AI 自动打标签 |
| 111 | 多格式文件转换工具 | 多格式文件在线转换 |
| 112 | Lucky大内网穿透工具 | 内网穿透、DDNS、反向代理多合一 |
| 113 | Firefox浏览器 | 浏览器访问的 Firefox，可远程上网 |
| 114 | OpenClaw机器人管理工具 | OpenClaw AI 机器人部署与管理 |
| 115 | Hermes机器人管理工具 | Hermes AI 机器人部署与管理 |
| 116 | DeepSeek Harness管理工具 | DeepSeek Harness 部署与管理 |
| 117 | 99CDN自建CDN管理平台 | 自建 CDN 管理平台 |
| 118 | 99DNS智能调度服务 | 智能 DNS 调度服务 |
| 119 | Claude Code编程助手 | 安装和管理 Claude Code 命令行编程助手 |
| 120 | Codex编程助手 | 安装和管理 OpenAI Codex 命令行编程助手 |
| 121 | OpenCode编程助手 | 安装和管理 OpenCode 命令行编程助手 |
| 122 | Antigravity CLI编程助手 | 安装和管理 Antigravity CLI 编程助手 |
| 123 | Cursor CLI编程助手 | 安装和管理 Cursor CLI 编程助手 |

### 第三方应用目录

列表下方的第三方应用，输入名称即可安装（目录来自上游 kejilion/apps，已锁定到固定提交）。也可以把自己写的 `.conf` 放进 `~/apps-local/`，会显示在「本地应用列表」。

| 输入名称 | 应用 | 用途 |
| --- | --- | --- |
| `115lite` | 115Lite Web | 115 网盘轻量 Web 管理端 |
| `AIClient-2-API` | AIClient-2-API | AI客户端转API代理，将Gemini/Kiro/Qwen Code等客户端大模型转为OpenAI兼容接口 |
| `CLIProxyAPI` | CLIProxyAPI | 将 Gemini、Claude、Codex、Qwen 等免费模型包装成 OpenAI 兼容 API 服务 |
| `actual-budget` | Actual Budget | 个人预算与记账，管理账户、分类和收支；远程使用需配置 HTTPS 域名 |
| `airadio` | AIradio | AI 驱动的在线电台，可制作节目、生成配音并管理音乐播放 |
| `aistudio-to-api` | AIStudioToAPI | 将 Google AI Studio Build 封装为 OpenAI、Gemini、Anthropic 兼容 API |
| `antigravity` | Antigravity Manager | 专业级 AI 账号管理与协议代理系统 |
| `arena-brawl` | 大乱斗 Arena Brawl | 实时多人在线网页大乱斗游戏，支持排行榜与聊天 |
| `artalk` | Artalk | 自托管网站评论系统，支持评论审核与多站点管理 |
| `bomb-party` | 炸弹派对 Bomb Party | Q版多人在线炸弹人对战游戏，实时联机，排行榜持久化 |
| `clouddrive2` | clouddrive2 | 一个全方位的云存储管理平台，旨在无缝集成多个云存储服务 |
| `coolify` | Coolify | 一个开源的自动化部署平台，是自托管的 Vercel、Netlify、Heroku、Railway 等平台的免费替代方案 |
| `copaw` | CoPaw AI Assistant | 阿里开源的个人AI助手，支持钉钉/飞书/QQ/Discord多渠道，内置技能系统与长期记忆 |
| `discourse` | Discourse | 开源社区论坛与知识讨论平台 |
| `dnsmgr` | 彩虹聚合DNS管理系统 | 彩虹聚合DNS一站式管理阿里云、腾讯云、Cloudflare等解析，支持容灾自动切换 |
| `docmost` | Docmost | 团队文档与知识库，支持空间、富文本和实时编辑，内置独立数据库与缓存 |
| `dokploy` | Dokploy | 开源的自托管部署平台，支持应用、数据库和 Docker Compose 的部署与管理 |
| `dstatus` | DStatus | 现代化服务器状态监控面板，支持实时监控与多服务器管理 |
| `easyimg` | EasyImg | 一站式图床服务. 支持公共上传，支持部署AI鉴黄检测，权限控制、数据统计、实时推送等功能 |
| `easytier` | EasyTier | 简单、安全、去中心化的异地组网方案，支持 NAT 穿透、Web 管理与 WireGuard |
| `excalidraw` | Excalidraw | 虚拟手绘风格白板，支持绘制流程图、图表，数据存储在本地浏览器中 |
| `fast-note-sync-service` | Fast Note Sync Service | 高性能、低延迟的笔记同步、在线管理平台，支持MCP协议和多设备实时同步 |
| `freshrss` | FreshRSS | 自托管 RSS 阅读器，订阅、收藏和搜索文章，定时获取新内容 |
| `gately` | Gately | 类 Lucky 的开源网络工具集，支持 DDNS、STUN 穿透、端口转发、反向代理、证书与 WAF |
| `gemini-business2api` | Gemini Business2API | Gemini Business 转 OpenAI 兼容 API（含管理面板/多账号负载） |
| `global-radio` | 全球电台 (GlobalRadio) | 一个在线电台应用，支持全球电台收听、搜索、收藏、定时、多语言 |
| `gmssh` | GMSSH | 桌面级AI运维系统，高性能·零侵入·AI智驱的SSH远程工具 |
| `grok2api` | Grok2API | 多账号 Grok API 网关，支持 OpenAI/Anthropic 兼容接口与管理控制台 |
| `headscale` | Headscale | 自托管 Tailscale 控制服务器 + Web管理面板，基于 WireGuard 的 Mesh VPN 组网 |
| `homebox` | HomeBox | 家庭物品管理，记录位置、标签、购买资料和保修信息，支持搜索 |
| `hubproxy` | HubProxy | Docker和GitHub加速服务器 |
| `ice-climber-arena` | 敲冰块大逃脱 Ice Climber Arena | 多人在线敲冰块爬塔逃杀游戏，实时联机，排行榜持久化 |
| `iyuuplus` | IYUUPlus | 全自动PT辅种与管理工具，支持多客户端互通 |
| `kpanel` | KPanel | 完全贴合 kejilion.sh 业务的现代化 Linux Web 管理面板 |
| `lanqin-email` | LanQin Email 蓝钦邮件 | 自托管邮件系统，支持 Webmail、多域名、外部 IMAP 与细粒度权限；需配置邮件 DNS 和 TLS |
| `lsky-pro` | Lsky Pro | 高性能、功能丰富的自托管图床系统(Postgres + Redis版) |
| `mlflow` | MLflow | 开源AI/ML开发平台，支持实验追踪、模型管理、LLM可观测性与评估 |
| `molilotto` | 魔力彩票助手（Lottery Prediction Assistant） | 自动抓取开奖信息+ 自定义AI大模型分析对比+后台管理 |
| `monitor` | Monitor Probe | 极简探针 Rust 编写的轻量级服务器探针，支持实时监控、流量统计与掉线通知 |
| `mytube` | MyTube | 私人视频收藏与管理工具(支持 YouTube BiliBli 下载) |
| `neon-arena-fps` | 霓虹竞技场 NEON ARENA | 3D第一人称多人在线射击游戏，霓虹风格竞技场 |
| `next-terminal` | Next Terminal | Web 运维审计堡垒机，支持 SSH、RDP、VNC 等协议 |
| `nodeget` | NodeGet | NodeGet 服务器节点监控、API 扩展与自动化运维平台 |
| `npc` | NPC | NPS内网穿透客户端，连接服务端后支持TCP/UDP/HTTP/HTTPS/SOCKS5等隧道穿透 |
| `nps` | NPS | 轻量级内网穿透服务端，支持TCP/UDP/HTTP/HTTPS等多种隧道，自带Web管理面板 |
| `ntfy` | ntfy | 轻量通知服务，通过主题接收脚本、监控和个人消息，默认启用私有鉴权 |
| `octopus` | Octopus | 为个人打造的简单美观优雅的LLMAPI聚合与负载均衡服务 |
| `pika` | Pika Monitor | 基于 Go 的实时探针监控系统，支持性能监控、服务监控与安全审计 |
| `simplex` | SimpleX Chat | 端到端加密聊天的 SMP 消息中继和 XFTP 文件中继，使用客户端直连 |
| `sub2api` | Sub2API | AI API 网关平台 - 订阅配额分发管理（Claude/Gemini/OpenAI/Grok 等） |
| `transmission` | Transmission | 轻量开源的 BT / 磁力下载工具，提供 Web 管理、限速和种子监视目录 |
| `workbuddy2api-panel` | WorkBuddy2API Panel | WorkBuddy / CodeBuddy 多账号池 API 网关，兼容 OpenAI / Anthropic，带 Web 面板、任务、生图、视频与 MCP（仅本机监听） |
| `workbuddy2api` | WorkBuddy2API + Manager | 第三方 CodeBuddy 账号池 API 网关与管理面板（仅本机监听） |
| `wxchat` | WxChat | MoviePilot微信转发代理Docker |
| `zeroclaw` | ZeroClaw | 快速、小型且完全自主的 AI 助手基础设施，可在低成本硬件上部署，并支持可替换组件 |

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
