#!/usr/bin/env python3
"""Builds the whole site into its folder structure. Run from anywhere:  python3 tools/build_all.py

How it works: the generators (build_*.py, seo.py, link_start.py) still think in flat page names. This script
runs them in a temporary .stage/ copy, then writes every page to its final folder (see tools/layout.py) with links
rewritten to relative paths from that folder and absolute URLs (canonical, sitemap, schema) pointing at the new URLs.
Hand-written pages (home, service pages, portfolio) are edited in place in their folders: they are converted to flat
names when staged and back again when written, so edit them directly with normal relative links.
Do not run the individual build_*.py scripts on their own: they would drop flat files in the site root."""
import os,sys,shutil,subprocess,glob
HERE=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(HERE);sys.path.insert(0,HERE)
import layout as L
STAGE=os.path.join(R,'.stage')
SITE=os.environ.get('SITE_URL','https://markase.in').rstrip('/')
HAND=['index.html','ai-development.html','automation.html','marketing.html','consulting.html','web-development.html','portfolio.html','404.html']
STEPS=['build_work','build_ai','build_automation','build_marketing','build_websites','build_consulting','build_industries','seo','build_clients','build_assistant','build_checklist','link_start']
OUTDIRS=['industries','blog','work','ai','automation','marketing','consulting','websites','legal','sites']

shutil.rmtree(STAGE,ignore_errors=True);os.makedirs(STAGE)
shutil.copytree(os.path.join(HERE),os.path.join(STAGE,'tools'),ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
for h in HAND:                                  # hand-written sources: final location (or legacy flat root) -> flat names
    p=L.dest(h)
    src=os.path.join(R,p) if os.path.exists(os.path.join(R,p)) else os.path.join(R,h)
    rel=p if os.path.exists(os.path.join(R,p)) else h
    t=open(src,encoding='utf8').read()
    open(os.path.join(STAGE,h),'w',encoding='utf8').write(L.unrelink(t,rel))
og=os.path.join(R,'assets','og-image.png')
if os.path.exists(og):shutil.copy(og,os.path.join(STAGE,'og-image.png'))
elif os.path.exists(os.path.join(R,'og-image.png')):shutil.copy(os.path.join(R,'og-image.png'),STAGE)

env=dict(os.environ,SITE_URL=SITE,REPORTLAB_INVARIANT='1')   # invariant PDF: no daily diff
for s in STEPS:
    r=subprocess.run([sys.executable,'-B',os.path.join(STAGE,'tools',s+'.py')],cwd=STAGE,env=env,capture_output=True,text=True)
    if r.returncode:print('FAILED',s);print(r.stdout[-1500:]);print(r.stderr[-2500:]);shutil.rmtree(STAGE,ignore_errors=True);sys.exit(1)

for f in glob.glob(os.path.join(R,'*.html'))+[os.path.join(R,x) for x in('og-image.png','markase-website-checklist.pdf')]:
    if os.path.exists(f):os.remove(f)           # clear old outputs, keep README, docs, tools, .github
for d in OUTDIRS+['assets']:shutil.rmtree(os.path.join(R,d),ignore_errors=True)
n=0
for root,dirs,files in os.walk(STAGE):
    if os.path.relpath(root,STAGE).split(os.sep)[0]=='tools':continue
    for f in files:
        sp=os.path.join(root,f);rel=os.path.relpath(sp,STAGE).replace(os.sep,'/')
        if rel.startswith('sites/'):dp=rel;txt=None
        else:dp=L.dest(rel);txt=None
        out=os.path.join(R,dp);os.makedirs(os.path.dirname(out) or R,exist_ok=True)
        if f.endswith('.html') and not rel.startswith('sites/'):
            txt=L.absolute(L.relink(open(sp,encoding='utf8').read(),rel),SITE)
        elif f in('sitemap.xml','llms.txt','llms-full.txt','feed.xml','robots.txt'):
            txt=L.absolute(open(sp,encoding='utf8').read(),SITE)
        if txt is None:shutil.copy(sp,out)
        else:open(out,'w',encoding='utf8').write(txt)
        n+=1
shutil.rmtree(STAGE,ignore_errors=True)
print('site built: %d files'%n)
