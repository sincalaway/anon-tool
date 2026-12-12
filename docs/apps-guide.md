# 常用应用部署指南

本文是 anon-tool **应用市场（主菜单 11）** 中 15 款常用应用的详细操作说明：

| 编号 | 应用 | 用途 | 默认端口 | 数据目录 |
|---|---|---|---|---|
| [5](#5-openlist-文件列表) | OpenList | 挂载网盘/存储，网页浏览、播放、WebDAV | 5244 | `/home/docker/openlist` |
| [7](#7-哪吒探针) | 哪吒探针 | 多台 VPS 状态与流量监控 | 8008 | `/opt/nezha` |
| [12](#12-青龙面板) | 青龙面板 | 定时任务（签到等脚本） | 5700 | `/home/docker/qinglong` |
| [22](#22-uptime-kuma) | Uptime Kuma | 网站/服务在线监控与掉线告警 | 8022 | `/home/docker/uptime-kuma` |
| [33](#33-sun-panel-导航面板) | Sun-Panel | 个人导航页 | 8033 | `/home/docker/sun-panel` |
| [65](#65-n8n-自动化工作流) | n8n | 可视化自动化工作流 | 8065（仅域名访问） | `/home/docker/n8n` |
| [67](#67-ddns-go-动态域名) | ddns-go | 公网 IP 变化时自动更新域名解析 | 8067 | `/home/docker/ddns-go` |
| [68](#68-allinssl-证书管理) | AllinSSL | SSL 证书申请、续期、自动部署 | 8068 | `/home/docker/allinssl` |
| [72](#72-vaultwarden-密码管理器) | Vaultwarden | 密码管理器，兼容 Bitwarden 客户端 | 8072 | `/home/docker/bitwarden` |
| [79](#79-beszel-服务器监控) | Beszel | 轻量服务器监控与告警 | 8079 | `/home/docker/beszel` |
| [92](#92-filebrowser-文件管理器) | FileBrowser | 网页文件管理器 | 8092 | `/home/docker/filebrowser` |
| [93](#93-dufs-静态文件服务器) | Dufs | 极简文件服务器，上传下载 + WebDAV | 8093 | `/home/docker/dufs` |
| [103](#103-umami-网站统计) | Umami | 隐私友好的网站访问统计 | 8103 | `/home/docker/umami` + 数据卷 |
| [115](#115-hermes-agent) | Hermes Agent | Nous Research 的 AI 智能体，可接消息平台 | 无（命令行/网关） | `~/.hermes` 等 |
| [116](#116-deepseek-harness) | DeepSeek Harness | DeepSeek 官方智能体 Web UI | 3080（仅本机） | `~/.dsh` |

进入方式：运行 `anon`（或 `./anon-tool.sh`）→ 输入 `11` 进入应用市场 → 输入应用编号。

---

## 部署前通用准备

1. **用 root 运行**。非 root 用户先 `sudo -i`。
2. **放行端口**：
   - 云厂商安全组/安全列表（甲骨文云在 VCN → 安全列表 → 添加入站规则）放行要用的端口，例如 `5244`、`8022`。
   - 系统防火墙：甲骨文云可用 主菜单 `9` → `7` 解除系统防火墙；其他机器可用 主菜单 `13`（系统工具）→ `5` 开放所有端口。
3. **用域名访问时**：先把域名 A 记录解析到服务器 IP，并放行 `80`、`443`（申请证书要用 80）。
4. **内存**：1 核 1 GB 的机器建议同时只跑 3～4 个应用，并在 主菜单 `13` 中开启虚拟内存（swap）1～2 GB。
5. Docker 会在第一次安装应用时自动安装，无需单独装。

## 通用管理菜单（除 7、115、116 外都一样）

这几款都是标准 Docker 应用，进入后都是同一个菜单：

| 选项 | 作用 | 说明 |
|---|---|---|
| 1. 安装 | 拉取镜像并启动容器 | 会先问「应用对外服务端口」，回车用默认端口；端口被占用会提示换一个 |
| 2. 更新 | 删除容器和旧镜像，拉最新镜像重新启动 | 数据目录保留，数据不丢 |
| 3. 卸载 | 删除容器、镜像，**并删除数据目录** | ⚠ 数据会被删掉，先备份 `/home/docker/应用名` |
| 5. 添加域名访问 | 自动安装 Nginx 容器、申请 SSL 证书、反向代理到应用 | 完成后会**阻止 IP+端口直连**，只能用 `https://域名` 访问 |
| 6. 删除域名访问 | 删除该域名的反代配置和证书 | 输入域名，不带 `https://` |
| 7. 允许IP+端口访问 | 恢复 `http://IP:端口` 直连 | |
| 8. 阻止IP+端口访问 | 禁止外网直连端口，只留域名访问 | 本机 127.0.0.1 仍可访问 |
| 0. 返回 | 回到应用市场 | |

安装完成后菜单顶部会显示 **已安装** 和访问地址（`http://IPv4:端口`、`http://[IPv6]:端口`，配过域名时也会显示域名）。

> 在「添加域名访问」时输入的是 IP 而不是域名，脚本会生成自签名证书并让你选一个 HTTPS 端口（默认 443），浏览器会提示证书不受信任，属正常现象。

---

## 5. OpenList 文件列表

AList 的社区分支，镜像 `openlistteam/openlist:latest-aria2`（内置 Aria2 离线下载）。

**部署**
1. 应用市场输入 `5` → `1` 安装 → 回车使用默认端口 `5244`。
2. 安装完成后脚本会自动执行 `docker exec openlist ./openlist admin random`，屏幕上会打印管理员用户名 `admin` 和一个**随机密码**，请立即记下。

**首次使用**
1. 浏览器打开 `http://服务器IP:5244`，用 `admin` 和随机密码登录。
2. 右下角/页面底部进入「管理」→「个人资料」修改密码。
3. 「管理」→「存储」→「添加」，选择驱动（本机存储、阿里云盘、115、OneDrive、S3 等），按提示填写挂载路径和令牌。本机存储的根目录要填**容器内**路径，例如先在宿主机建好 `/home/docker/openlist/files`，再填 `/opt/openlist/data/files`。
4. WebDAV 地址：`http://服务器IP:5244/dav`，账号密码同网页登录。

**常用命令**
- 忘记密码，重新生成随机密码：`docker exec openlist ./openlist admin random`
- 设置指定密码：`docker exec openlist ./openlist admin set 新密码`

**数据**：`/home/docker/openlist`（数据库、配置、本地文件）。

---

## 7. 哪吒探针

哪吒的菜单与其他应用不同，只有「1. 使用」，它会下载并运行哪吒**官方安装脚本** `nezha.sh`（保存在你运行 anon 时所在的目录），面板以 Docker 方式安装到 `/opt/nezha`。

**部署面板（Dashboard）**
1. 应用市场输入 `7` → `1` 使用 → 在官方脚本菜单中选择「安装面板端」（Docker 方式）。
2. 按提示依次输入：
   - 站点标题：随意，例如 `My VPS`。
   - 暴露端口：回车默认 `8008`。
   - 后台语言：选 `简体中文`。
3. 等待拉取镜像，完成后访问 `http://服务器IP:8008`。

**首次使用**
1. 后台地址 `http://服务器IP:8008/dashboard`，默认用户名和密码都是 `admin`。
2. **立即修改密码**：点击头像 →「个人信息」→「更新个人资料」。
3. 「设置」中填写「Agent 对接地址」，格式 `服务器IP或域名:8008`。
4. 「服务器」→「安装命令」，复制对应系统的一键命令，到每一台要被监控的 VPS 上执行，几十秒后就会上线。

**更新 / 卸载**
- 再次运行 `./nezha.sh`（或应用市场 `7` → `1`），选择「重启面板并更新」或「卸载面板端」。
- 被监控机上的 Agent 用同一个 `nezha.sh` 的「卸载 Agent」卸载。
- 注意：哪吒数据在 `/opt/nezha`，不在 `/home/docker`，`uninstall.sh --all` 不会删除它，需要用官方脚本卸载。

官方文档：https://nezha.wiki/guide/dashboard.html

---

## 12. 青龙面板

镜像 `whyour/qinglong:latest`，定时运行 JS / Python / Shell 脚本。

**部署**
1. 应用市场输入 `12` → `1` 安装 → 回车使用默认端口 `5700`。

**首次使用**
1. 打开 `http://服务器IP:5700`，进入初始化向导。
2. 「通知设置」可先跳过（以后在「系统设置」→「通知设置」配置 Telegram、Bark、企业微信等）。
3. 设置管理员用户名和密码，完成后登录。
4. 常用页面：
   - 「定时任务」：新建任务，填名称、命令（如 `task 脚本名.js`）、cron 表达式。
   - 「订阅管理」：添加脚本仓库的拉取地址，自动同步脚本。
   - 「环境变量」：填写脚本要用的 Cookie、Token。
   - 「依赖管理」：安装 NodeJs / Python3 / Linux 依赖。

**常用命令**
- 登录失败次数过多被锁：`docker exec -it qinglong ql resetlet`
- 更新面板内核：`docker exec -it qinglong ql update`

**数据**：`/home/docker/qinglong/data`（脚本、配置、日志、数据库）。

---

## 22. Uptime Kuma

镜像 `louislam/uptime-kuma:latest`，监控网站、端口、Ping、关键字、Docker 容器等。

**部署**
1. 应用市场输入 `22` → `1` 安装 → 回车使用默认端口 `8022`（容器内 3001）。

**首次使用**
1. 打开 `http://服务器IP:8022`，选择语言 `简体中文`，**首次打开时创建管理员账号**（请尽快完成，避免被别人抢先注册）。
2. 「添加监控项」：选类型（HTTP(s)、TCP 端口、Ping、关键字等），填 URL / 主机，设置检测间隔。
3. 「设置」→「通知」：添加 Telegram、邮件、Bark、钉钉等，再在监控项里勾选。
4. 「状态页」：可以生成公开的服务状态页面。

**数据**：`/home/docker/uptime-kuma/uptime-kuma-data`。

---

## 33. Sun-Panel 导航面板

镜像 `hslr/sun-panel`，浏览器首页 / NAS 导航。

**部署**
1. 应用市场输入 `33` → `1` 安装 → 回车使用默认端口 `8033`。
2. 安装完成后屏幕会显示默认账号。

**首次使用**
1. 打开 `http://服务器IP:8033`，默认账号 `admin@sun.cc`，密码 `12345678`。
2. **立即修改密码**：右上角设置 →「账号信息」→ 修改密码。
3. 添加分组和图标卡片，每个卡片可填「公网地址」和「内网地址」，页面上可一键切换网络模式。

**数据**：`/home/docker/sun-panel`（`conf`、`uploads`、`database`）。

---

## 65. n8n 自动化工作流

镜像 `docker.n8n.io/n8nio/n8n`。n8n 要求 HTTPS，所以**安装时就会走域名反代**，不能用 `IP:端口` 直接访问。

**部署**
1. 先把一个域名（如 `n8n.example.com`）解析到服务器 IP，放行 80、443。
2. 应用市场输入 `65` → `1` 安装 → 回车默认端口 `8065`。
3. 按提示输入**已解析的域名**（不带 `https://`）。
4. 脚本会自动：启动 n8n 容器 → 安装 Nginx 容器（首次）→ 申请 SSL 证书 → 反向代理 → 阻止 8065 端口外网直连。
5. 完成后访问 `https://你的域名`。

**首次使用**
1. 首次打开创建「Owner」账号（邮箱 + 密码）。
2. 「Create Workflow」开始搭工作流；Webhook 地址自动是 `https://你的域名/webhook/...`。
3. 凭据（API Key、OAuth）在左侧「Credentials」统一管理。

**注意**
- 输入的是 IP 时会用自签名证书，浏览器需要手动信任，Webhook 给外部服务调用会失败，建议一定用域名。
- n8n 运行时约占 300～500 MB 内存，1 GB 机器上注意别和太多应用一起跑。

**数据**：`/home/docker/n8n`（工作流、凭据、加密密钥）。迁移时整个目录一起拷走，否则凭据无法解密。

---

## 67. ddns-go 动态域名

镜像 `jeessy/ddns-go`。家里宽带、NAT 机、会变 IP 的服务器用它把最新 IP 自动写到域名解析里。

**部署**
1. 应用市场输入 `67` → `1` 安装 → 回车默认端口 `8067`（容器内 9876）。

**首次使用**
1. 打开 `http://服务器IP:8067`，**首次访问设置登录用户名和密码**（请马上设，否则任何人都能改你的解析）。
2. 「DNS 服务商」选你的域名托管商（Cloudflare、阿里云、腾讯云 DNSPod、华为云等），填写 API Token / AccessKey：
   - Cloudflare：在 Cloudflare「我的个人资料」→「API 令牌」→ 用「编辑区域 DNS」模板创建令牌，只授权要用的域名。
3. 「IPv4」勾选启用，获取 IP 方式选「通过接口获取」（默认的几个查询网址即可），在「Domains」里每行填一个要更新的域名，例如 `home.example.com`。
4. 「IPv6」同理；注意本脚本用桥接网络运行容器，「通过网卡获取」拿不到宿主机 IPv6，请用「通过接口获取」。
5. 点「保存」，页面下方日志会显示「新增/更新解析成功」。默认每 5 分钟检测一次。
6. 可在「Webhook」里配置 Telegram/Bark 等，IP 变化时推送通知。

**数据**：`/home/docker/ddns-go/.ddns_go_config.yaml`（所有配置，含 API Token，注意保密）。

---

## 68. AllinSSL 证书管理

镜像 `allinssl/allinssl:latest`，可视化申请 Let's Encrypt / ZeroSSL 等证书，自动续期并部署到服务器、面板、CDN、云厂商。

**部署**
1. 应用市场输入 `68` → `1` 安装 → 回车默认端口 `8068`（容器内 8888）。
2. 屏幕会显示安全入口和默认账号。
3. ⚠ 本脚本启动这个容器时**没有加自动重启**，服务器重启后它不会自己起来。安装后执行一次：
   ```bash
   docker update --restart=always allinssl
   ```

**首次使用**
1. 打开 `http://服务器IP:8068/allinssl`（**必须带 `/allinssl` 安全入口**，直接访问根路径会 404）。
2. 默认用户名 `allinssl`，密码 `allinssldocker`，登录后在「设置」里**立即修改密码**。
3. 「授权 API 管理」添加 DNS 服务商的 API（用于 DNS 验证，可签通配符证书）和要部署到的目标（SSH 服务器、宝塔、1Panel、阿里云 CDN 等）。
4. 「自动化工作流」新建：申请证书（填域名、选 DNS 授权）→ 部署（选目标）→ 通知，保存后执行一次测试，之后按设定周期自动续期。

**数据**：`/home/docker/allinssl/data`。

---

## 72. Vaultwarden 密码管理器

镜像 `vaultwarden/server`，兼容 Bitwarden 官方浏览器插件、手机 App、桌面端。

**部署**
1. 应用市场输入 `72` → `1` 安装 → 回车默认端口 `8072`。
2. **必须配 HTTPS**：网页密码库和客户端要求 HTTPS，否则无法注册/登录。回到菜单选 `5. 添加域名访问`，输入已解析的域名（如 `vault.example.com`）。

**首次使用**
1. 打开 `https://你的域名`，点「创建账户」注册，**主密码一定要记住，忘记无法找回**。
2. Bitwarden 客户端登录时，在登录页选择「自托管」/「Self-hosted」，服务器 URL 填 `https://你的域名`。
3. **注册完成后建议关闭公开注册**（防止陌生人注册）：
   ```bash
   docker rm -f bitwarden
   docker run -d --name bitwarden --restart=always \
     -p 8072:80 -v /home/docker/bitwarden/data:/data \
     -e SIGNUPS_ALLOWED=false \
     vaultwarden/server
   ```
   端口如果安装时改过，把 `8072` 换成你的端口。注意：之后在菜单里点「2. 更新」会按默认参数重建，公开注册会重新打开，更新后需再执行一次上面的命令。

**备份**：定期打包 `/home/docker/bitwarden/data`（里面的 `db.sqlite3`、`attachments`、`rsa_key*` 都要）。

---

## 79. Beszel 服务器监控

镜像 `henrygd/beszel`（Hub 面板）。被监控机器需要安装 Agent。

**部署 Hub**
1. 应用市场输入 `79` → `1` 安装 → 回车默认端口 `8079`（容器内 8090）。
2. 打开 `http://服务器IP:8079`，首次访问创建管理员账号（邮箱 + 密码）。

**添加被监控服务器**
1. 面板右上角「添加系统」，填名称和被监控机 IP，端口默认 `45876`。
2. 面板会给出 Agent 安装命令（Docker 或二进制两种），里面带有公钥 `KEY`（新版还有 `TOKEN`）。复制到被监控机上执行。
3. 被监控机的防火墙/安全组放行 `45876`（只需要允许 Hub 服务器 IP 访问）。
4. 监控 Hub 自己这台机器时，Agent 地址填宿主机的内网 IP 或公网 IP，不要填 `localhost`。

**告警**：「设置」→「通知」配置邮件或 Webhook，再在每台系统上设置 CPU / 内存 / 磁盘 / 离线告警阈值。

**数据**：`/home/docker/beszel`。

---

## 92. FileBrowser 文件管理器

镜像 `hurlenko/filebrowser`，网页上浏览、上传、下载、在线编辑文件，可建多用户并分配目录。

**部署**
1. 应用市场输入 `92` → `1` 安装 → 回车默认端口 `8092`。
2. 安装完成后脚本会自动显示 `docker logs filebrowser`，在日志里找 **admin 的初始密码**（新版会随机生成一次性密码，只打印这一次）。

**首次使用**
1. 访问地址**带路径**：`http://服务器IP:8092/filebrowser`（脚本设置了 `FB_BASEURL=/filebrowser`，直接访问根路径打不开）。
2. 用户名 `admin`，密码用日志里的随机密码；日志里找不到密码时试默认的 `admin` / `admin`。
3. 「设置」→「个人设置」修改密码；「用户管理」可新建用户并限定其根目录。

**文件放哪**：网页里看到的文件就是宿主机 `/home/docker/filebrowser/data`。想管理别的目录，需要卸载后改挂载参数手动运行，或把文件拷进这个目录。

**常用命令**
- 再次查看初始密码：`docker logs filebrowser 2>&1 | grep -i password`

**数据**：`/home/docker/filebrowser/data`（文件）、`/home/docker/filebrowser/config`（数据库和用户）。

---

## 93. Dufs 静态文件服务器

镜像 `sigoden/dufs`，单文件程序，几 MB 内存，网页浏览、上传、下载、打包下载，原生支持 WebDAV。

**部署**
1. 应用市场输入 `93` → `1` 安装 → 回车默认端口 `8093`。
2. 打开 `http://服务器IP:8093` 即可使用；WebDAV 地址同为 `http://服务器IP:8093`。
3. 文件在宿主机 `/home/docker/dufs`，直接往这个目录放文件网页上就能看到。

**⚠ 安全提醒**

脚本用 `-A`（允许全部操作）启动且**没有密码**：知道地址的人都能上传、删除文件。如果端口对外开放，建议改成带账号的方式运行：
```bash
docker rm -f dufs
docker run -d --name dufs --restart=always \
  -v /home/docker/dufs:/data -p 8093:5000 \
  sigoden/dufs /data -A -a 'admin:你的密码@/:rw' -a '@/'
```
- `-a 'admin:你的密码@/:rw'`：admin 登录后可读写全部目录。
- `-a '@/'`：游客只读；去掉这一项就是游客完全不能访问。
- 安装时改过端口的，把 `8093` 换成你的端口。之后在菜单里点「2. 更新」会恢复无密码的默认参数，更新后需再执行一次。

不想对外开放也可以用菜单 `8` 阻止 IP+端口访问，只通过 `5` 添加的域名访问。

---

## 103. Umami 网站统计

用官方仓库的 `docker-compose.yml` 部署（Umami + PostgreSQL 两个容器），隐私友好、无 Cookie 的访问统计，可替代 Google Analytics。

**部署**
1. 应用市场输入 `103` → `1` 安装 → 回车默认端口 `8103`。
2. 脚本会 `git clone` 官方仓库到 `/home/docker/umami` 并 `docker compose up -d`，首次拉镜像和初始化数据库需要一两分钟。

**首次使用**
1. 打开 `http://服务器IP:8103`，初始用户名 `admin`，密码 `umami`。
2. 右上角「设置」→「个人资料」**立即修改密码**。
3. 「设置」→「网站」→「添加网站」，填名称和域名。
4. 保存后点该网站的「编辑」→「跟踪代码」，复制形如 `<script defer src="https://统计域名/script.js" data-website-id="..."></script>` 的代码，粘贴到你网站每个页面的 `<head>` 中。
5. 建议给 Umami 自己配一个域名（菜单 `5`），否则 HTTPS 网站引用 `http://IP:8103/script.js` 会被浏览器拦截。

**注意**
- 数据库存在 Docker 数据卷（通常名为 `umami_umami-db-data`）里，不在 `/home/docker/umami`。菜单「3. 卸载」只删容器、镜像和仓库目录，**数据卷会保留**；要彻底删除：`docker volume ls | grep umami` 找到后 `docker volume rm 卷名`。
- 备份数据库：`docker exec umami-db-1 pg_dump -U umami umami > umami-$(date +%F).sql`（容器名以 `docker ps` 实际显示为准）。

---

## 115. Hermes Agent

不是 Docker 应用，而是 Nous Research 的 AI 智能体（命令行 + 消息网关）。选择 `115` 会打开 Hermes 专用管理菜单：

| 选项 | 作用 |
|---|---|
| 1 | 安装 Hermes Agent（运行官方安装脚本，并安装、启动 Gateway 后台服务） |
| 2 | 启动 Gateway（消息网关/后台服务） |
| 3 | 停止 Gateway |
| 4 | API/模型管理：添加供应商（名称、Base URL、API Key）、拉取并添加模型、同步、删除供应商 |
| 5 | 启动终端对话 UI，输入 `/exit` 退出 |
| 6 | 运行初始化配置向导（`hermes setup`） |
| 7 | 检查并更新 Hermes |
| 8 | 卸载 Hermes（调用官方 `hermes uninstall`，可选择是否保留配置） |

**推荐操作顺序**
1. `1` 安装（需要几分钟，会安装 Python 依赖）。
2. `6` 运行配置向导：选择模型供应商并填写 API Key；如需接 Telegram 等消息平台，在向导里填机器人 Token。
3. 也可以用 `4` 添加 OpenAI 兼容的供应商，例如名称 `DeepSeek`、Base URL `https://api.deepseek.com/v1`，然后选择要用的模型。
4. `2` 启动 Gateway，之后可以在绑定的消息平台里直接和它对话；或用 `5` 在终端里对话。

**注意**
- 安装后在新开的 SSH 会话里可以直接用 `hermes` 命令。
- API 调用按供应商计费，请留意额度。

---

## 116. DeepSeek Harness

DeepSeek 官方的智能体（npm 包 `@deepseek-ai/dsh`），提供 Web UI。选择 `116` 会打开专用管理菜单：

| 选项 | 作用 |
|---|---|
| 1 | 安装（自动安装 Node.js 24 和官方 npm 包，**安装后不会自动启动**） |
| 2 | 启动（注册 systemd 服务 `deepseek-harness`，开机自启） |
| 3 | 停止（同时取消开机自启） |
| 4 | API 管理：设置/更换或删除 DeepSeek API Key |
| 5 | 换模型（默认 `deepseek-v4-flash`，可从列表选或手动输入模型 ID） |
| 6 | 命令行单次任务（直接输入一句任务让它执行） |
| 7 | 更新 |
| 8 | 卸载（可选择是否删除 `~/.dsh` 中的配置和会话；Node.js 不会被删除） |
| 9 | WebUI 设置：添加/删除域名访问 |

**推荐操作顺序**
1. `1` 安装，首次需要几分钟。
2. `4` → `1` 填写 DeepSeek API Key（在 https://platform.deepseek.com 获取）。
3. `5` 按需切换模型。
4. `2` 启动。

**访问 Web UI**

Web UI 默认**只监听本机** `127.0.0.1:3080`，外网无法直接访问。两种方式：
- **SSH 隧道**（最安全）：在自己电脑上执行
  ```bash
  ssh -L 3080:127.0.0.1:3080 root@服务器IP
  ```
  保持连接，然后浏览器打开 `http://127.0.0.1:3080`。
- **域名访问**：菜单 `9` → `1`，输入已解析的域名、访问用户名（默认 admin）和密码。脚本会通过 `anon fd` 自动配置 Nginx 反代、SSL 证书和密码保护，之后访问 `https://你的域名`，浏览器会先弹出用户名密码框。

**排错**：启动失败时查看 `systemctl status deepseek-harness` 或 `journalctl -u deepseek-harness -n 50`。

---

## 常见问题

**打不开 `http://IP:端口`？**
1. `docker ps` 看容器是否在运行；没有就 `docker logs 容器名` 查原因。
2. 云厂商安全组/安全列表是否放行该端口（最常见原因）。
3. 是否做过「添加域名访问」或「阻止IP+端口访问」，这会屏蔽直连，用菜单 `7` 恢复。

**想换端口？**
在该应用菜单里 `3` 卸载会删数据，不要这样换端口。先备份数据目录，卸载后再 `1` 安装输入新端口，把备份拷回原目录后 `docker restart 容器名`。

**怎么备份全部应用？**
应用市场菜单里输入 `b` 一键备份、`r` 还原全部应用数据。也可以手动打包 `/home/docker/`：
```bash
tar czf docker-backup-$(date +%F).tar.gz -C /home docker
```
哪吒（`/opt/nezha`）、Umami 的数据库卷、Hermes 和 DeepSeek Harness（用户主目录下）需要另外备份。

**一键卸载全部应用？**
见主 README 的「卸载」一节：主菜单 `99` 或 `uninstall.sh --all`。
