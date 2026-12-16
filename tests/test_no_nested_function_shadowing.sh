#!/bin/bash
# 函数内部定义的嵌套函数不能与顶层函数同名，否则进入该菜单后会覆盖全局函数（例如 Docker 迁移覆盖系统备份的 list_backups/delete_backup）
ROOT=$(cd "$(dirname "$0")/.." && pwd)
f="$ROOT/anon-tool.sh"
top=$(grep -oE '^[A-Za-z_][A-Za-z0-9_]*\(\)' "$f" | tr -d '()' | sort -u)
nest=$(grep -oE '^[[:space:]]+[A-Za-z_][A-Za-z0-9_]*\(\)[[:space:]]*\{' "$f" | sed -E 's/^[[:space:]]+//; s/\(\).*//' | sort -u)
dup=$(comm -12 <(echo "$top") <(echo "$nest"))
[ -z "$dup" ] || { echo "FAIL: 嵌套函数与顶层函数同名: $dup"; exit 1; }
echo "PASS: no nested function shadows a top-level function"
