"""Site layout: maps the flat page names the generators use to the real folder structure,
and rewrites links between them. Used by tools/build_all.py (do not run on its own).

Folder layout (final):  index start contact book plans faq process portfolio 404 at the root;
blog/ work/ ai/ automation/ marketing/ consulting/ websites/ legal/ assets/ sites/.
Each family folder has index.html (the landing hub) and, for the five service families, overview.html
(the older hand-written service page).
"""
import re,posixpath,os

ROOT_PAGES={'index','start','contact','book','plans','faq','process','portfolio','404','careers'}
LEGAL={'privacy','terms','refund','cookies','disclaimer'}
# family folder -> (hub flat name, overview flat name or None, prefix of sub pages)
FAM={'ai':('ai','ai-development','ai-'),
     'automation':('automations','automation','automation-'),
     'marketing':('marketings','marketing','marketing-'),
     'consulting':('consultings','consulting','consulting-'),
     'websites':('websites','web-development','websites-'),
     'industries':('industries',None,'industry-'),
     'blog':('blog',None,'blog-'),
     'work':('work',None,'work-')}
ASSETS={'og-image.png','markase-website-checklist.pdf'}

def dest(flat):
    """flat file name (e.g. 'ai-chatbots.html') -> final path relative to site root."""
    if flat in ASSETS:return 'assets/'+flat
    if not flat.endswith('.html'):return flat
    n=flat[:-5]
    if n in ROOT_PAGES:return flat
    if n in LEGAL:return 'legal/'+flat
    for d,(hub,ov,pre) in FAM.items():
        if n==hub:return d+'/index.html'
        if ov and n==ov:return d+'/overview.html'
    for d,(hub,ov,pre) in FAM.items():
        if n.startswith(pre):return d+'/'+n[len(pre):]+'.html'
    return flat

def flat_of(path):
    """final path -> flat name, or None if not a mapped page."""
    if path in ('og-image.png','markase-website-checklist.pdf'):return path
    if path.startswith('assets/'):return path[7:]
    if path.startswith('legal/'):return path[6:]
    if '/' not in path:return path
    d,f=path.split('/',1)
    if d in FAM and '/' not in f:
        hub,ov,pre=FAM[d]
        if f=='index.html':return hub+'.html'
        if f=='overview.html' and ov:return ov+'.html'
        return pre+f
    return None

# a quoted/parenthesised path-like token ending in .html / .png / .pdf
TOK=re.compile(r"""(?<=["'(])((?:\.\./)*(?:[\w-]+/)*[\w.-]+\.(?:html|png|pdf))(?=[#?"')\s\]])""")

def relink(html,page_flat):
    """flat links -> links valid from the page's final folder."""
    here=posixpath.dirname(dest(page_flat))
    def f(m):
        t=m.group(1)
        if t.startswith('.'):return t
        d=dest(t) if '/' not in t else t         # sites/x/index.html stays where it is
        if '/' in t and not t.startswith('sites/'):return t
        return posixpath.relpath(d,here or '.')
    return TOK.sub(f,html)

def unrelink(html,page_path):
    """inverse of relink: links in a page that lives at page_path -> flat names (for staging)."""
    here=posixpath.dirname(page_path)
    def f(m):
        t=m.group(1)
        p=posixpath.normpath(posixpath.join(here,t)) if here else posixpath.normpath(t)
        if p.startswith('sites/'):return p
        fl=flat_of(p)
        return fl if fl else t
    return TOK.sub(f,html)

def absolute(text,site):
    """https://site/<flat> -> https://site/<final path> (folder URLs end with /)."""
    names=set(re.findall(re.escape(site)+r"/([\w.-]+\.(?:html|png|pdf))",text))
    for n in sorted(names,key=len,reverse=True):
        d=dest(n)
        if d.endswith('/index.html'):d=d[:-10]
        text=re.sub(re.escape(site)+'/'+re.escape(n)+r'(?![\w.-])',site+'/'+d,text)
    return text
