#!/bin/bash
# 回归：误按 Ctrl+S（XOFF）后，"按任意键返回"不应卡死。
# 用 anon-tool.sh 里的 anon_tty_reset 设置终端，再在子脚本里 read -n 1 时先发 Ctrl+S 再发按键。
set -u
ROOT=$(cd "$(dirname "$0")/.." && pwd)
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
fail=0
for f in "$ROOT/anon-tool.sh" "$ROOT/cn/anon-tool.sh"; do
	grep -q '^\[ -t 0 \] && stty -ixon 2>/dev/null$' "$f" || { echo "FAIL: $f 启动时未关闭 ixon"; fail=1; }
	sed -n '/^anon_tty_reset() {/,/^}/p' "$f" > "$tmp/helper.sh"
	[ -s "$tmp/helper.sh" ] || { echo "FAIL: $f 缺少 anon_tty_reset"; fail=1; continue; }
	cat > "$tmp/run.sh" <<EOS
. "$tmp/helper.sh"
anon_tty_reset
bash -c 'read -n 1 -s -r -p "PRESS"; echo "GOT"; read -n 1 -s -r; echo "DONE"'
EOS
	out=$(python3 - "$tmp/run.sh" <<'PY'
import pty,os,sys,time,select
pid,fd=pty.fork()
if pid==0: os.execvp("bash",["bash",sys.argv[1]])
def rd(t):
    o=b"";end=time.time()+t
    while time.time()<end:
        if select.select([fd],[],[],0.1)[0]:
            try: o+=os.read(fd,4096)
            except OSError: break
    return o
rd(0.8); os.write(fd,b"\x13"); rd(0.5); os.write(fd,b"a"); print(rd(1.0).decode(errors="replace"))
PY
)
	echo "$out" | grep -q DONE || { echo "FAIL: $f Ctrl+S 后按键无响应: $out"; fail=1; }
done
[ $fail -eq 0 ] && echo "PASS: tty flow control"
exit $fail
