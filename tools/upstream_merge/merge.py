#!/usr/bin/env python3
"""Function-level 3-way merge of upstream kejilion/sh into monolithic anon-tool.sh.

Usage: merge.py <upstream_git_dir> <old_sha> <new_sha> <ours.sh> <out.sh>
- upstream is flattened (lib/*.sh inlined, loader stubs removed) for both shas
- each function changed upstream is merged with `git merge-file` against ours
- SKIP functions are anon-tool rewrites (self-update, main loop, app market, prefs): never auto-merged
- new upstream functions and glue (top-level code) are NOT added: listed in the report for manual review
Exit 0 = clean (no conflicts, no manual items); 1 = needs manual review (out.sh still written, conflicts keep ours).
"""
import sys, os, subprocess, tempfile, json
sys.path.insert(0, os.path.dirname(__file__))
from fparse import parse, fnmap
from flatten import flatten

SKIP = {'linux_panel', 'kejilion_sh', 'kejilion_update', 'canshu_v6', 'CheckFirstRun_true',
        'CheckFirstRun_false', 'yinsiyuanquan2', 'UserLicenseAgreement', 'linux_Settings'}

def at(updir, sha):
    d = tempfile.mkdtemp()
    subprocess.run(f'git -C {updir} archive {sha} kejilion.sh lib 2>/dev/null | tar -x -C {d} || git -C {updir} archive {sha} kejilion.sh | tar -x -C {d}', shell=True, check=True)
    return flatten(d) if os.path.isdir(f'{d}/lib') else open(f'{d}/kejilion.sh').read()

def main(updir, old, new, ours_p, out_p):
    B, N = fnmap(parse(at(updir, old))), fnmap(parse(at(updir, new)))
    parts = parse(open(ours_p).read()); O = fnmap(parts)
    rep = {'merged': [], 'conflict_kept_ours': [], 'skipped': [], 'new_functions': [k for k in N if k not in B and not k.startswith('kj_')],
           'removed_functions': [k for k in B if k not in N]}
    merged = {}
    for k in B:
        if k not in N or B[k] == N[k]: continue
        if k in SKIP or k not in O: rep['skipped'].append(k); continue
        d = tempfile.mkdtemp()
        for n, v in (('o', O[k]), ('b', B[k]), ('n', N[k])): open(f'{d}/{n}', 'w').write(v + '\n')
        r = subprocess.run(['git', 'merge-file', '-p', f'{d}/o', f'{d}/b', f'{d}/n'], capture_output=True, text=True)
        if r.returncode: rep['conflict_kept_ours'].append(k)
        else: merged[k] = r.stdout.rstrip('\n'); rep['merged'].append(k)
    out = []
    for p in parts:
        out.append(merged[p[1]] if p[0] == 'fn' and p[1] in merged else '\n'.join(p[1] if p[0] == 'glue' else p[2]))
    open(out_p, 'w').write('\n'.join(out))
    print(json.dumps(rep, ensure_ascii=False, indent=1))
    return 1 if (rep['conflict_kept_ours'] or rep['new_functions'] or rep['removed_functions']) else 0

if __name__ == '__main__':
    sys.exit(main(*sys.argv[1:6]))
