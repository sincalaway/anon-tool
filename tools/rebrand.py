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
