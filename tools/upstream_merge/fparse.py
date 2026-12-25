import re,sys
START=re.compile(r'^(?:function\s+)?([A-Za-z_][\w:.-]*)\s*\(\)\s*([{(])(.*)$')
def parse(text):
    """returns list of ('glue',lines) / ('fn',name,lines) in order"""
    L=text.split('\n'); out=[]; i=0; glue=[]
    while i<len(L):
        m=START.match(L[i])
        if m:
            rest=m.group(3).strip(); close='}' if m.group(2)=='{' else ')'
            # one-liner
            if close=='}' and re.search(r';\s*\}\s*$|^\}$',rest):
                if glue: out.append(('glue',glue)); glue=[]
                out.append(('fn',m.group(1),[L[i]])); i+=1; continue
            j=i+1
            while j<len(L) and L[j]!=close and not L[j].startswith(close+' '): j+=1
            if glue: out.append(('glue',glue)); glue=[]
            out.append(('fn',m.group(1),L[i:j+1])); i=j+1; continue
        glue.append(L[i]); i+=1
    if glue: out.append(('glue',glue))
    return out
def fnmap(parts):
    d={}
    for p in parts:
        if p[0]=='fn': d[p[1]]='\n'.join(p[2])  # last def wins
    return d
