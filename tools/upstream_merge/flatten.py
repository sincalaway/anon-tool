import re,sys,os
def flatten(root):
    t=open(os.path.join(root,'kejilion.sh')).read()
    mods=re.search(r"kj_mod_list\(\) \{\n\tprintf '%s\\n' ([^\n]*)\n",t).group(1).split()
    L=t.split('\n'); out=[]; inserted=False
    stub=re.compile(r'^[A-Za-z_][\w-]*\(\) \{ kj_require [^;]*&& [A-Za-z_][\w-]* "\$@"; \}$')
    for l in L:
        if stub.match(l):
            if not inserted:
                out.append('kj_require() { :; }')
                for m in mods:
                    out.append(f'# ===== lib/{m}.sh =====')
                    out.append(open(os.path.join(root,'lib',m+'.sh')).read().rstrip('\n'))
                inserted=True
            continue
        out.append(l)
    return '\n'.join(out)
if __name__=='__main__':
    sys.stdout.write(flatten(sys.argv[1]))
