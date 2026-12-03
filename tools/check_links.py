#!/usr/bin/env python3
"""Link check: every relative href/src and every quoted page path in JS must exist, and every #anchor must exist in its target.
Run:  python3 tools/check_links.py   (exit code 1 if anything is broken)"""
import os,re,sys,glob,posixpath
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOK=re.compile(r"""(?<=["'(])((?:\.\./)*(?:[\w-]+/)*[\w.-]+\.(?:html|png|pdf))(?=[#?"')\s\]])""")
ATTR=re.compile(r'(?:href|src)="([^"]+)"')
pages=[os.path.relpath(p,R).replace(os.sep,'/') for p in glob.glob(R+'/**/*.html',recursive=True) if '/.stage/' not in p and '/tools/' not in p]
ids={}
def idsof(p):
    if p not in ids:ids[p]=set(re.findall(r'\b(?:id|name)="([^"]+)"',open(os.path.join(R,p),encoding='utf8').read()))
    return ids[p]
JSHASH={'checklist','question','written','proposal','audit','call'}   # start.html opens these tabs from the hash
bad=[];checked=0
for p in sorted(pages):
    s=open(os.path.join(R,p),encoding='utf8').read();here=posixpath.dirname(p)
    refs=set(ATTR.findall(s))|set(TOK.findall(s))
    for r in refs:
        if re.match(r'^(https?:|mailto:|tel:|data:|javascript:|sms:|//)',r) or r in('#',''):continue
        if '+' in r:continue                      # link built in JS at runtime
        path,_,anchor=r.partition('#');path=path.split('?')[0]
        t=p if not path else posixpath.normpath(posixpath.join(here,path))
        if not path and anchor:pass
        checked+=1
        if not os.path.exists(os.path.join(R,t)):bad.append((p,r,'missing file'));continue
        if anchor and t.endswith('.html') and anchor not in idsof(t) and not (t=='start.html' and anchor in JSHASH):bad.append((p,r,'missing #anchor'))
print('pages: %d, references checked: %d, broken: %d'%(len(pages),checked,len(bad)))
for b in bad[:60]:print('  ',*b)
sys.exit(1 if bad else 0)
