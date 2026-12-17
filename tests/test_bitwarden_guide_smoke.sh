#!/bin/bash
# 11 → 72 Bitwarden 引导式部署：域名拆分、解析教程、证书预检失败原因判断
ROOT=$(cd "$(dirname "$0")/.." && pwd)
S="$ROOT/anon-tool.sh"
for fn in anon_vw_doh_records anon_vw_shared_suffix anon_vw_detect_zone anon_vw_split_domain anon_vw_dns_guide anon_vw_acme_dry_run anon_vw_write_env; do
	eval "$(sed -n "/^$fn() {/,/^}/p" "$S")"
done
anon_line() { :; }
fail=0
t() { anon_vw_split_domain "$1"; [ "$anon_vw_host|$anon_vw_root" = "$2" ] || { echo "FAIL split $1 → $anon_vw_host|$anon_vw_root"; fail=1; }; }
t vault.example.com "vault|example.com"
t example.com "@|example.com"
t a.b.example.com "a.b|example.com"
t pw.example.com.cn "pw|example.com.cn"
t example.com.cn "@|example.com.cn"

anon_vw_domain=vault.example.com; anon_vw_split_domain $anon_vw_domain
for p in 1 2 3 4; do
	anon_vw_platform=$p
	out=$(anon_vw_dns_guide 1.2.3.4 "")
	echo "$out" | grep -q "1.2.3.4" && echo "$out" | grep -q "vault" || { echo "FAIL guide $p"; fail=1; }
done
anon_vw_platform=1; anon_vw_dns_guide 1.2.3.4 "" | grep -q "灰色云" || { echo "FAIL cf grey"; fail=1; }

# 区域识别（离线，模拟 DoH 返回）
z() {
	FAKE_DOH="$2"
	anon_vw_doh() { printf '%s' "$FAKE_DOH"; }
	anon_vw_detect_zone "$1"
	[ "$anon_vw_host|$anon_vw_root" = "$3" ] || { echo "FAIL zone $1 → $anon_vw_host|$anon_vw_root (want $3)"; fail=1; }
}
z vault.abc.us.kg '{"Status":3,"Authority":[{"name":"us.kg","type":6,"TTL":0,"data":"ns1.dpdns.org. x 1 2 3 4 5"}]}' "vault|abc.us.kg"
z vault.abc.us.kg '{"Status":3,"Authority":[{"name":"abc.us.kg.","TTL":600,"type":6,"data":"a.ns.cloudflare.com. x 1 2 3 4 5"}]}' "vault|abc.us.kg"
z abc.eu.org '{"Status":0,"Authority":[{"name":"eu.org","type":6,"data":"x"}]}' "@|abc.eu.org"
z abc.eu.org '{"Status":0,"Answer":[{"name":"abc.eu.org","type":6,"data":"x"}]}' "@|abc.eu.org"
z www.example.com '{"Status":0,"Authority":[{"name":"example.com.","TTL":600,"type":6,"data":"x"}]}' "www|example.com"
z pw.sub.example.com '{"Status":0,"Authority":[{"name":"sub.example.com","type":6,"data":"x"}]}' "pw|sub.example.com"
z vault.lan.us.ci '{"Status":3,"Question":[{"name":"vault.lan.us.ci","type":6}],"Authority":[{"name":"lan.us.ci","type":6,"TTL":1800,"data":"savanna.ns.cloudflare.com. x 1 2 3 4 5"}]}' "vault|lan.us.ci"
z lan.us.ci '' "@|lan.us.ci"
z vault.abc.dpdns.org '' "vault|abc.dpdns.org"
z vault.example.com '' "vault|example.com"
r=$(anon_vw_doh_records '{"Answer":[{"name":"www.github.com","type":5,"TTL":3534,"data":"github.com."},{"name":"github.com","type":1,"TTL":60,"data":"57.166.80.144"}]}' 1)
[ "$r" = "github.com 57.166.80.144" ] || { echo "FAIL records: $r"; fail=1; }

install_docker() { :; }
diag() {
	FAKE_LOG="$1"
	docker() { [ "$1" = run ] && { printf '%s\n' "$FAKE_LOG"; return "$FAKE_RC"; }; return 0; }
	FAKE_RC=${2:-1} anon_vw_acme_dry_run 2>&1
}
chk() { diag "$1" "$3" | grep -q "$2" || { echo "FAIL diag: $2"; diag "$1" "$3"; fail=1; }; }
chk "The dry run was successful." "预检通过" 0
chk "Digest: sha256:aa403404521 
requests.exceptions.ConnectionError: Max retries exceeded with url: /directory (Caused by NameResolutionError" "本机连不上"
chk "Detail: DNS problem: NXDOMAIN looking up A for vault.example.com" "DNS 还没生效"
chk "Detail: 1.2.3.4: Timeout during connect (likely firewall problem)" "安全组"
chk "Detail: 104.21.1.1: Invalid response from http://vault.example.com/.well-known/acme-challenge/x: 404" "别的服务器"
chk "Problem binding to port 80: Could not bind to IPv4 or IPv6. address already in use" "80 端口被"

tmp=$(mktemp -d); anon_vw_dir=$tmp; anon_vw_env=$tmp/e
anon_vw_write_env vault.example.com true 'TOK$argon2id$v=19' && anon_vw_write_env vault.example.com false
grep -qx 'SIGNUPS_ALLOWED=false' $tmp/e && grep -qx 'ADMIN_TOKEN=TOK$argon2id$v=19' $tmp/e && grep -qx 'DOMAIN=https://vault.example.com' $tmp/e || { echo "FAIL env"; cat $tmp/e; fail=1; }
rm -rf "$tmp"
grep -q 'anon_vw_menu' <(sed -n '/^\t  72|bitwarden)/,/;;/p' "$S") || { echo "FAIL 72 not wired"; fail=1; }
[ $fail = 0 ] && echo "PASS: bitwarden guided install"
exit $fail
