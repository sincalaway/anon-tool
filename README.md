# anon-tool

一款全功能的 Linux 服务器管理脚本：系统信息、网络测试、Docker 管理、LDNMP 建站、BBR、备份迁移、应用市场、安全防护等。

> 基于 [kejilion/sh](https://github.com/kejilion/sh) 修改，遵循 Apache-2.0 协议。原作者版权归 kejilion 所有，详见 [NOTICE](NOTICE) 与 [LICENSE](LICENSE)。

## 一键运行

使用 `root` 用户执行：

```bash
bash <(curl -sL https://raw.githubusercontent.com/sincalaway/anon-tool/main/anon-tool.sh)
```

国内服务器可走加速代理：

```bash
bash <(curl -sL https://ghfast.top/https://raw.githubusercontent.com/sincalaway/anon-tool/main/anon-tool.sh)
```

首次运行后输入 `anon` 即可再次打开主菜单（菜单 101 可再加自定义快捷命令，比如 `k`）。

## 与上游的区别

- 品牌改为 anon-tool，脚本文件为 `anon-tool.sh`，快捷命令为 `anon`
- 自更新、更新日志、辅助脚本均从本仓库下载
- 移除使用统计上报
- 国内 / IPv6 模式的 GitHub 加速代理可通过环境变量 `ANON_GH_PROXY` 自定义
- 广告栏替换为“关于本项目”

部分功能（Nginx 配置模板、Docker Compose 模板、应用市场、WAF 共享包、KPanel）仍使用上游 kejilion 的公开仓库与服务。

## 同步上游

```bash
git clone --depth 1 https://github.com/kejilion/sh.git ../upstream
python3 tools/rebrand.py ../upstream .
```

## 注意

脚本包含软件安装、网络、防火墙、磁盘等系统级操作，执行前请阅读提示并备份重要数据。
