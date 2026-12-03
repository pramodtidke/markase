# Connects every page to start.html (the Get started page). Idempotent post-processor: run LAST, after build_*.py, build_assistant.py and seo.py.
#   python3 tools/link_start.py
# 1) wraps the closing "Book a free ..." button of each page with a quiet "Not ready for a call? Start in writing" link
# 2) points "Get a quote" and "Get my free audit" buttons to start.html (#proposal / #audit)
# 4) every Cal.com booking link now opens book.html (the embedded calendar); only book.html keeps the cal.com fallback link
# 3) adds "Get started" to the More menu, mobile drawer and footers
import os,re,glob
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
CSS='<style id="gs-css">.gsw{display:inline-flex;flex-direction:column;align-items:center;gap:10px;max-width:100%}.gsw .gsx{font:600 14.5px/1.3 "Plus Jakarta Sans",Inter,sans-serif;color:inherit;text-decoration:underline;text-decoration-color:var(--or,#e76b38);text-decoration-thickness:2px;text-underline-offset:4px;text-align:center}.fin .gsw .gsx,.nx .gsw .gsx{color:#1F2024;text-decoration-color:#1F2024}.gsw .gsx:hover{opacity:.8}</style>'
CALS=['https://cal.com/markase/30min','https://cal.com/markase/call']
CALP=r'https://cal\.com/markase/(?:30min|call)'
def in_nav(s,i):return s.rfind('<nav',0,i)>s.rfind('</nav>',0,i)
def fix(f):
    slug=os.path.basename(f)[:-5]
    if slug=='404':return 0
    s=open(f,encoding='utf8').read();o=s
    # 1 closing CTA
    if 'class="gsw"' not in s:
        c=[m for m in re.finditer(r'<a class="btn"[^>]*href="(?:'+CALP+r'|book\.html)"[^>]*>(Book (?:a|my) free[^<]*)</a>',s) if not in_nav(s,m.start())]
        if c:
            m=c[-1]
            s=s[:m.start()]+'<span class="gsw">'+m.group(0)+'<a class="gsx" href="start.html?from=%s">Not ready for a call? Start in writing</a></span>'%slug+s[m.end():]
    # 2 quote/audit buttons
    def q(m):
        return m.group(1)+'start.html?from=%s#%s'%(slug,'proposal' if 'quote' in m.group(3).lower() else 'audit')+m.group(2)+m.group(3)+'</a>'
    H='(?:contact\\.html(?:\\?[^"#]*)?(?:#[^"]*)?'+('|#contact|plans\\.html' if slug=='index' else '')+')'
    s=re.sub(r'(<a [^>]*href=")'+H+r'("[^>]*>\s*)(Get a quote|Get my free audit)</a>',q,s)
    # 3 menus and footers
    def ins(m):
        before=s_[max(0,m.start()-160):m.start()]
        return m.group(0) if 'start.html">Get started' in before else '<a href="start.html">Get started</a>'+m.group(0)
    s_=s
    s=re.sub(r'<a href="contact\.html">Contact</a>',ins,s)
    s_=s
    s=re.sub(r'<a href="contact\.html">Contact</a>',lambda m:m.group(0) if 'careers.html">Careers' in s_[max(0,m.start()-200):m.start()] else '<a href="careers.html">Careers</a>'+m.group(0),s)
    if slug=='index':
        for a,b in [('<a href="process.html">Process</a><a href="plans.html">Plans</a>','<a href="start.html">Get started</a><a href="process.html">Process</a><a href="plans.html">Plans</a>'),
                    ("pan.innerHTML='<ul class=\\\"mgx one\\\"><li><a class=\\\"mgh\\\" href=\\\"process.html\\\">","pan.innerHTML='<ul class=\\\"mgx one\\\"><li><a class=\\\"mgh\\\" href=\\\"start.html\\\">Get started</a><small>Free checklist, a question, a written proposal or a call.</small></li><li><a class=\\\"mgh\\\" href=\\\"process.html\\\">")]:
            if b not in s and a in s:s=s.replace(a,b)
        # drawer: Process link in the mobile drawer
        d=re.search(r'<a href="work\.html">Work</a><a href="process\.html">Process</a>',s)
        if d and 'start.html">Get started</a><a href="work.html">Work' not in s:
            s=s.replace(d.group(0),'<a href="start.html">Get started</a>'+d.group(0),1)
    if 'id="gs-css"' not in s and ('gsw' in s):
        s=s.replace('</head>',CSS+'</head>',1)
    if slug=='book':  # only the header button; the fallback links below the calendar keep cal.com
        h,m,r=s.partition('<main')
        h=re.sub(r'href="'+CALP+r'"\s+target="_blank"\s+rel="noopener"','href="book.html"',h);s=h+m+r
    else:
        s=re.sub(r'href=(\\?")'+CALP+r'\1(?:\s+target=\\?"_blank\\?"\s+rel=\\?"noopener\\?")?',r'href=\1book.html\1',s)
        for u in CALS:s=s.replace("'"+u+"'","'book.html'").replace('"'+u+'"','"book.html"')
    if s!=o:open(f,'w',encoding='utf8').write(s);return 1
    return 0
n=sum(fix(f) for f in sorted(glob.glob(os.path.join(R,'*.html'))))
print('link_start: updated',n,'pages')
