# SEO + AI-SEO injector. Run from markase-site/:  python3 tools/seo.py
# One place for: page titles/descriptions, canonical, Open Graph, Twitter, robots meta,
# JSON-LD (Organization, WebSite, Service, WebPage, BreadcrumbList), sitemap.xml, robots.txt, llms.txt.
# build_work.py calls this at the end, so generated pages never lose their SEO.
# CHANGE SITE when the final domain is known, then rerun.
import os,re,json,html,datetime,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE=os.environ.get('SITE_URL','https://markase.in').rstrip('/')   # <- final domain, no trailing slash
BRAND='Markase'; EMAIL='markasehq@gmail.com'; PHONE='+91 8830376414'
SAME=['https://instagram.com/themarkase','https://linkedin.com/in/markasee','https://maps.app.goo.gl/4uub9ZC6PAaz3yH26']
OGIMG=SITE+'/og-image.png'
TODAY=os.environ.get('SEO_DATE',datetime.date.today().isoformat())
# Last real content edit of the site. Bump this when you change pages. Using today's date made sitemap.xml change daily
# (daily commits and a lastmod Google learns to ignore). Blog posts use their own publish date.
SITE_UPDATED=os.environ.get('SITE_UPDATED','2026-12-02')
META={}
CRUMB={}
# slug: (title, description, kind, extra)   kind: home|service|work|info|legal|noindex
P={
'index':('Markase | Web Design, AI Chatbots & Automation Agency','Markase builds fast websites with an AI assistant and automation that answer, qualify and book clients around the clock. Free 30-minute audit. US and India.','home',None),
'ai-development':('AI Chatbots & Assistants for Business | Markase','AI chatbots, assistants and lead bots that answer customers, qualify leads and book calls around the clock. Built by Markase for businesses in the US and India.','service','AI chatbot and assistant development'),
'automation':('Business Automation with n8n, Zapier & Make | Markase','Business automation by Markase: workflows, CRM and lead follow-up, reporting and booking, connected with n8n, Zapier or Make so nothing slips through.','service','Business workflow automation'),
'marketing':('SEO, Content & Funnel Marketing Services | Markase','Marketing by Markase: SEO, content, social media, email and WhatsApp, funnels and ads that turn attention into booked calls. No ranking guarantees, just honest work.','service','SEO and digital marketing'),
'web-development':('Website Design & Development: WordPress, Stores | Markase','Website design by Markase: business websites, WordPress, landing pages, WooCommerce stores, 3D and interactive sites, and websites with a built-in AI chatbot.','service','Website design and development'),
'consulting':('AI & Automation Consulting: Audit and Training | Markase','Consulting by Markase: a free 30-minute audit, hands-on team training in AI and automation, and monthly retainers that keep improving your results.','service','AI and automation consulting'),
'work':('Our Work: Website, Chatbot & Automation Projects | Markase','Real projects by Markase: what we built, how it was done and how it works. Live client sites.','info',None),
'process':('Our Process: Discover, Design, Build, Launch | Markase','From first call to launch in five steps: discover, design, build, launch and support. See what we do, what you do and what you get at each step.','info',None),
'plans':('Website, Starter, Growth & Custom Plans | Markase','Compare Markase plans: Website, Starter, Growth and Custom. Fixed quote after your free audit, so you only pay for what you need.','info',None),
'faq':('FAQ: Pricing, Websites, AI Assistants, Support | Markase','Answers to common questions about Markase: pricing, websites, AI assistants, automation, marketing, process and support.','info',None),
'book':('Book a Free Strategy Call | Markase','Book a free 30-minute strategy call with Markase. Pick a time that suits you, right here. Serving businesses in the US and India.','info',None),
'start':('Get Started with Markase | Free Checklist, Proposal or Call','Choose how to start with Markase: download the free website checklist, ask a question, get a written proposal or free audit, or book a free 30-minute call. No pressure.','info',None),
'careers':('Careers at Markase | Open Roles in Web, AI and Automation','Open roles at Markase: automation builder (full-time), AI chatbot, SEO and design interns, client outreach contract. Read the role, then apply.','info',None),
'contact':('Contact Markase | Book a Free 30-Minute Strategy Call','Book a free 30-minute audit with Markase. Email, WhatsApp, Instagram or send a short form. Serving businesses in the US and India.','info',None),
'portfolio':('Markase Portfolio: Websites, AI and Automation Work','The full Markase portfolio: live websites, our five-step process, services and tools.','work',None),
'work-saloni':('Saloni Ladies Garment: Shop Catalog Website | Markase','A family garment shop, trading since 1991, now with a catalog people can browse and a WhatsApp button on every product. A Markase live project.','work',None),
'work-portfoliopro':('PortfolioPro: Portfolio Sites for DevOps Engineers | Markase','Ready-made portfolio websites for DevOps engineers, ordered and paid online. A Markase live project with Razorpay payments.','work',None),
'work-rajlaxmi':('Rajlaxmi Jewellers: Jewellery Website | Markase','A story-first jewellery website: six collections, a Diwali 2026 festive edit and an enquiry on every design. A Markase client project.','work',None),
'work-oakline':('Oakline Realty Group: Real Estate Website | Markase','Custom real estate website with property listing categories and an AI assistant that qualifies buyer enquiries. A Markase client project.','work',None),
'work-everwell':('Everwell Family Clinic: Healthcare Website | Markase','Healthcare website with appointment requests and an AI assistant for common questions. A Markase client project.','work',None),
'work-threadtheory':('Thread & Theory: Online Fashion Store | Markase','E-commerce design with a clear product catalogue and a shopping assistant for a fashion brand. A Markase client project.','work',None),
'work-primefix':('PrimeFix Home Solutions: Home Services Website | Markase','Home services website with lead forms and an AI chatbot that keeps enquiries organised. A Markase client project.','work',None),
'work-clearpath':('ClearPath Financial Advisory: Advisory Website | Markase','Financial advisory website with landing pages and lead qualification before the first call. A Markase client project.','work',None),
'work-brightpath':('BrightPath Learning Academy: Education Website | Markase','Education website with course landing pages and an AI student assistant. A Markase client project.','work',None),
'privacy':(None,None,'legal',None),'terms':(None,None,'legal',None),'refund':(None,None,'legal',None),
'cookies':('Cookie Policy | Markase','What cookies and browser storage the Markase website uses: only a saved light or dark theme in your browser, no tracking cookies and no analytics.','legal',None),'disclaimer':(None,None,'legal',None),
'404':(None,None,'noindex',None),
}
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from blog_content import BL,DATE as BDATE
P['blog']=('Blog: Website, AI Chatbot & SEO Guides | Markase','Practical guides on website design, AI chatbots, automation and SEO for small businesses. Plain English, no hype, no invented numbers.','info',None)
BDATES={'blog-'+_a['slug']:_a.get('date',BDATE) for _a in BL}
for _a in BL:P['blog-'+_a['slug']]=(_a['st']+' | Markase',_a['desc'],'blog',_a['title'])
TFIX={
 'ai-chatbots':'AI Chatbots for Websites, WhatsApp & Instagram | Markase',
 'ai-assistants':'AI Assistants for Business: Answer, Qualify, Book | Markase',
 'ai-lead-bots':'AI Lead Bots: Capture and Qualify Leads 24/7 | Markase',
 'ai-integration':'AI Integration for Your Existing Tools & CRM | Markase',
 'automation-workflow':'Business Workflow Automation (n8n, Zapier, Make) | Markase',
 'automation-crm':'CRM & Lead Follow-Up Automation | Markase',
 'automation-reporting':'Automated Business Reporting & Dashboards | Markase',
 'automation-booking':'Booking & Appointment Reminder Automation | Markase',
 'marketing-seo':'SEO Services for Small Businesses: Local & AI Search | Markase',
 'marketing-content':'Content Marketing That Brings Enquiries | Markase',
 'marketing-social':'Social Media Marketing for Small Businesses | Markase',
 'marketing-email':'Email & WhatsApp Marketing for Lead Follow-Up | Markase',
 'marketing-funnels':'Sales Funnels & Ads That Book Calls | Markase',
 'websites-business':'Business Website Design for Small Companies | Markase',
 'websites-wordpress':'WordPress Website Design & Development | Markase',
 'websites-landing':'Landing Page Design That Gets Enquiries | Markase',
 'websites-woocommerce':'WooCommerce Store Development | Markase',
 'websites-3d':'3D & Interactive Website Design | Markase',
 'websites-ai-chatbot':'Website with a Built-In AI Chatbot | Markase',
 'consulting-audit':'Free 30-Minute Website, AI & Automation Audit | Markase',
 'consulting-training':'AI & Automation Team Training for Businesses | Markase',
 'consulting-retainers':'Monthly Website, AI & Automation Retainers | Markase',
'automations':'Business Automation: Workflows, CRM, Reporting | Markase','consultings':'AI & Automation Consulting: Audit, Training | Markase',
 'industry-clinics':'Clinic & Healthcare Websites with AI Assistants | Markase','industry-professional-services':'Professional Services Websites & AI Assistants | Markase'}
FAMS=[('ai-','ai','AI Development'),('automation-','automations','Automation'),('marketing-','marketings','Marketing'),('consulting-','consultings','Consulting'),('websites-','websites','Web Development')]
HUBS={'ai':'AI Development','automations':'Automation','marketings':'Marketing','consultings':'Consulting','websites':'Web Development'}
def discover():
    # hub, sub-service and industry pages come from their own generators and were missing schema, robots, Twitter and hreflang tags
    for f in sorted(os.listdir(R)):
        if not f.endswith('.html'):continue
        sl=f[:-5]
        if sl in P:continue
        if sl in HUBS:P[sl]=(None,None,'service',HUBS[sl]+' services');continue
        if sl.startswith('industry-'):P[sl]=(None,None,'service',None);CRUMB[sl]=(None,'Industries');continue
        for pre,hub,label in FAMS:
            if sl.startswith(pre):P[sl]=(None,None,'service',None);CRUMB[sl]=(hub,label);break
def url(slug):return SITE+'/' if slug=='index' else SITE+'/'+slug+'.html'
def esc(s):return html.escape(s,quote=True)
def ld(o):return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')+'</script>'
ORG={'@type':['Organization','ProfessionalService'],'@id':SITE+'/#org','name':BRAND,'url':SITE+'/','logo':{'@type':'ImageObject','@id':SITE+'/#logo','url':SITE+'/logo.png','contentUrl':SITE+'/logo.png','width':512,'height':512,'caption':BRAND},'image':[SITE+'/logo.png',OGIMG],'alternateName':'Markase.in','slogan':'Websites with AI assistants that book clients',
 'description':'Web design and AI automation agency. Fast websites with AI assistants and automation that answer, qualify and book clients.',
 'email':EMAIL,'telephone':PHONE,'areaServed':[{'@type':'Country','name':'United States'},{'@type':'Country','name':'India'}],
 'sameAs':SAME,'hasMap':'https://maps.app.goo.gl/4uub9ZC6PAaz3yH26','foundingDate':'2021','contactPoint':[{'@type':'ContactPoint','contactType':'sales','email':EMAIL,'telephone':PHONE,'availableLanguage':['English','Hindi']}],
 'knowsAbout':['Website design','AI chatbots','Business automation','SEO','WordPress','WooCommerce'],
 'hasOfferCatalog':{'@type':'OfferCatalog','name':'Markase services','itemListElement':[{'@type':'Offer','itemOffered':{'@type':'Service','name':n,'url':SITE+'/'+u}} for n,u in [('AI Development','ai-development.html'),('Automation','automation.html'),('Marketing','marketing.html'),('Web Development','web-development.html'),('Consulting','consulting.html')]]}}
def graph(slug,title,desc,kind,extra):
    g=[]
    if slug=='index':
        g.append(ORG);g.append({'@type':'WebSite','@id':SITE+'/#site','url':SITE+'/','name':BRAND,'alternateName':['Markase.in','Markase web design and AI automation'],'description':'Web design, AI chatbots and automation agency for businesses in the US and India.','publisher':{'@id':SITE+'/#org'},'inLanguage':'en'})
        g.append({'@type':'ItemList','@id':SITE+'/#nav','name':'Markase main pages','itemListElement':[{'@type':'SiteNavigationElement','position':i+1,'name':n,'url':url(sl)} for i,(n,sl) in enumerate([('Websites','websites'),('AI Development','ai'),('Automation','automations'),('Marketing','marketings'),('Consulting','consultings'),('Our Work','work'),('Plans','plans'),('Process','process'),('FAQ','faq'),('Blog','blog'),('Contact','contact')])]})
    if kind!='home':
        pg={'@type':'ContactPage' if slug=='contact' else 'WebPage','@id':url(slug)+'#page','url':url(slug),'name':title,'description':desc,'isPartOf':{'@id':SITE+'/#site'},'inLanguage':'en'}
        g.append(pg)
        items=[('Home',SITE+'/')]
        if slug.startswith('work-'):items.append(('Work',url('work')))
        if slug.startswith('blog-'):items.append(('Blog',url('blog')))
        if slug in CRUMB and CRUMB[slug][0]:items.append((CRUMB[slug][1],url(CRUMB[slug][0])))
        items.append((title.split(' | ')[0],url(slug)))
        g.append({'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':i+1,'name':n,'item':u} for i,(n,u) in enumerate(items)]})
    if kind=='blog':
        g.append({'@type':'Article','@id':url(slug)+'#article','headline':extra,'description':desc,'url':url(slug),'mainEntityOfPage':url(slug),'datePublished':BDATES[slug],'dateModified':BDATES[slug],'inLanguage':'en','image':OGIMG,'author':{'@id':SITE+'/#org'},'publisher':{'@id':SITE+'/#org'}})
    if kind=='service':
        g.append({'@type':'Service','@id':url(slug)+'#service','name':title.split(' | ')[0],'serviceType':extra or title.split(' | ')[0],'description':desc,'url':url(slug),'provider':{'@id':SITE+'/#org'},'areaServed':[{'@type':'Country','name':'United States'},{'@type':'Country','name':'India'}]})
    return {'@context':'https://schema.org','@graph':g}
ICONS=('<link rel="icon" href="%s/favicon.ico" sizes="48x48"><link rel="icon" type="image/svg+xml" href="%s/favicon.svg"><link rel="icon" type="image/png" sizes="192x192" href="%s/favicon-192.png">'
       '<link rel="apple-touch-icon" href="%s/apple-touch-icon.png"><link rel="manifest" href="%s/site.webmanifest">')%((SITE,)*5)
# Mobile fix (audit 29 Nov): off-canvas drawer/marquee widened the phone layout viewport, pushing the menu button off screen.
FIX='<style>html,body{overflow-x:clip;max-width:100%}:root{--ort:#b5441a}:root[data-theme=dark]{--ort:#ff9a5c}@media(prefers-color-scheme:dark){:root:not([data-theme=light]){--ort:#ff9a5c}}body:has(.nv) :is(.k,p>a:not(.btn),li>a:not(.btn),aside h3,.dg h3,.fh,.tsw,.ic2,.in small,.in em,.bgc small,.bgc em,button[data-p] small,.bgrel a,main nav a,main span>a):not(footer *):not(.hero *):not(.dk *):not(.btn):not(.on){color:var(--ort)}body:has(.nv) :is(.nv .dd>button.on,.nv a.on){color:var(--ort)}@media(max-width:900px){footer a,footer nav a,.lgl a,.ftc a{display:inline-flex;align-items:center;min-height:40px}.toc a,.tc a,li>a[href^="#"]{display:block;padding-block:9px}details>summary{min-height:44px;box-sizing:border-box;padding-block:10px}.gsx{display:inline-block;padding:12px 4px}.sa,.exp,.bgrel a{display:inline-flex;align-items:center;min-height:40px}a.m,a.lg{min-height:40px;display:inline-flex;align-items:center}header a.b,.rt a.btn{min-height:40px;display:inline-flex;align-items:center}}</style>'

# Mobile menu for inner pages (audit 29 Nov): header nav is hidden under 900px and these pages had no menu at all. Home has its own drawer.
MENU_CSS="<style>.mbx{display:none}@media(max-width:900px){.mbx{display:inline-grid;place-items:center;width:40px;height:40px;padding:0;border-radius:50%;border:1px solid var(--ln,#ddd);background:var(--card,#fff);color:var(--tx,#111);cursor:pointer}.mbx svg{width:18px;height:18px}}.mbp{display:none;position:fixed;left:12px;right:12px;top:calc(70px + env(safe-area-inset-top,0px));max-height:calc(100vh - 96px);overflow:auto;background:var(--card,#fff);border:1px solid var(--ln,#ddd);border-radius:22px;padding:10px;box-shadow:0 24px 60px -20px rgba(0,0,0,.45);z-index:80}.mbp.on{display:block}@media(min-width:901px){.mbp.on{display:none}}.mbp small{display:block;padding:12px 14px 4px;font:700 12px/1.2 inherit;letter-spacing:.08em;text-transform:uppercase;color:var(--mu,#666)}.mbp a{display:flex;align-items:center;min-height:46px;padding:0 14px;border-radius:14px;color:var(--tx,#111);text-decoration:none;font-weight:600;font-size:16px}.mbp a:hover,.mbp a.on,.mbp a:focus-visible{background:var(--tint,#fdeee4);color:var(--or,#c2410c)}</style>"
MENU_JS="""<script>function mkMenu(){var h=document.querySelector('header.top'),n=h&&h.querySelector('nav');if(!n||document.getElementById('mb'))return;var rt=h.querySelector('.rt')||h,tg=rt.querySelector('.tg,#tg,#tgl');
var b=document.createElement('button');b.type='button';b.className='mbx';b.id='mbx';b.setAttribute('aria-label','Open menu');b.setAttribute('aria-expanded','false');b.setAttribute('aria-controls','mbp');b.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>';
var p=document.createElement('nav');p.id='mbp';p.className='mbp';p.setAttribute('aria-label','Site menu');
function a(t,href,on){var x=document.createElement('a');x.href=href;x.textContent=t;if(on)x.className='on';p.appendChild(x)}
function lab(t){var s=document.createElement('small');s.textContent=t;p.appendChild(s)}
a('Home','index.html',false);
[].forEach.call(n.children,function(c){if(c.classList.contains('dd')){var l=c.firstElementChild;lab(l.textContent);[].forEach.call(c.querySelectorAll('.dm a'),function(k){a(k.textContent,k.getAttribute('href'),k.classList.contains('on'))})}else if(c.tagName==='A'){a(c.textContent,c.getAttribute('href'),c.classList.contains('on'))}});
if(tg&&tg.parentNode)tg.parentNode.insertBefore(b,tg);else rt.insertBefore(b,rt.firstChild);document.body.appendChild(p);
function set(o){p.classList.toggle('on',o);b.setAttribute('aria-expanded',o?'true':'false');b.setAttribute('aria-label',o?'Close menu':'Open menu')}
b.addEventListener('click',function(e){e.stopPropagation();set(!p.classList.contains('on'))});
document.addEventListener('click',function(e){if(!p.contains(e.target))set(false)});
document.addEventListener('keydown',function(e){if(e.key==='Escape')set(false)});
p.addEventListener('click',function(e){if(e.target.tagName==='A')set(false)});}if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',mkMenu);else mkMenu();</script>"""
def block(slug,title,desc,kind,extra):
    if kind=='noindex':
        return FIX+ICONS+'<meta name="robots" content="noindex,follow">'
    b=[FIX,ICONS,'<link rel="canonical" href="%s">'%url(slug),
       '<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">',
       '<meta name="theme-color" content="#0A0706">','<meta name="author" content="Markase">',
       '<meta property="og:site_name" content="Markase">','<meta property="og:locale" content="en_US">','<meta property="og:locale:alternate" content="en_IN">',
       '<link rel="alternate" hreflang="en" href="%s">'%url(slug),'<link rel="alternate" hreflang="x-default" href="%s">'%url(slug),
       '<link rel="alternate" type="application/rss+xml" title="Markase blog" href="%s/feed.xml">'%SITE,'<meta property="og:type" content="%s">'%('website' if kind=='home' else 'article' if False else 'website'),
       '<meta property="og:title" content="%s">'%esc(title),'<meta property="og:description" content="%s">'%esc(desc),'<meta property="og:url" content="%s">'%url(slug),
       '<meta property="og:image" content="%s">'%OGIMG,'<meta property="og:image:width" content="1200">','<meta property="og:image:height" content="630">',
       '<meta property="og:image:alt" content="Markase: websites with AI assistants that book clients">',
       '<meta name="twitter:card" content="summary_large_image">','<meta name="twitter:title" content="%s">'%esc(title),'<meta name="twitter:description" content="%s">'%esc(desc),'<meta name="twitter:image" content="%s">'%OGIMG,
       '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>',
       ld(graph(slug,title,desc,kind,extra))]
    if slug!='index':b+= [MENU_CSS,MENU_JS]
    return ''.join(b)
def main():
    warns=[];pages=[]
    discover();print('discovered',len([k for k in P if k in CRUMB or k in HUBS]),'family pages')
    for slug,(t,d,kind,extra) in P.items():
        f=os.path.join(R,slug+'.html')
        if not os.path.exists(f):warns.append('missing '+f);continue
        s=open(f,encoding='utf8').read()
        if t is None:  # keep existing title/description (legal pages, 404)
            m=re.search(r'<title>(.*?)</title>',s,re.S);t=html.unescape(m.group(1)) if m else BRAND
            m=re.search(r'<meta name="description" content="([^"]*)"',s);d=html.unescape(m.group(1)) if m else ''
        s=re.sub(r'<!--SEO-->.*?<!--/SEO-->','',s,flags=re.S)
        s=re.sub(r'<link rel="canonical" href="[^"]*">','',s);s=re.sub(r'<meta (?:property="og:[^"]*"|name="twitter:[^"]*") content="[^"]*">','',s)
        s=re.sub(r'<link rel="icon" href="data:[^"]*">','',s)
        if slug in TFIX:t=TFIX[slug]
        META[slug]=(t,d)
        s=re.sub(r'<title>.*?</title>','<title>%s</title>'%esc(t).replace('&#x27;',"'"),s,count=1,flags=re.S)
        if re.search(r'<meta name="description"',s):s=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="%s">'%esc(d),s,count=1)
        elif d:s=s.replace('</title>','</title><meta name="description" content="%s">'%esc(d),1)
        s=re.sub(r'<!--SEO-->.*?<!--/SEO-->','',s,flags=re.S)
        s=s.replace('</head>','<!--SEO-->'+block(slug,t,d,kind,extra)+'<!--/SEO--></head>',1)
        open(f,'w',encoding='utf8').write(s)
        if len(t)>62:warns.append('title %d chars: %s'%(len(t),slug))
        if kind!='noindex' and not 70<=len(d)<=165:warns.append('desc %d chars: %s'%(len(d),slug))
        if kind!='noindex':pages.append((slug,kind))
    # sitemap
    pr={'home':'1.0','service':'0.9','info':'0.8','blog':'0.7','work':'0.6','legal':'0.3'}
    sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    def lm(slug):
        if slug=='blog':return max(BDATES.values())
        return BDATES.get(slug,SITE_UPDATED)
    for slug,kind in pages:sm+='  <url><loc>%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>\n'%(url(slug),lm(slug),pr.get(kind,'0.7'))
    open(os.path.join(R,'sitemap.xml'),'w',encoding='utf8').write(sm+'</urlset>\n')
    # robots (AI crawlers explicitly welcome; build/dev files hidden)
    bots=['GPTBot','OAI-SearchBot','ChatGPT-User','ClaudeBot','Claude-SearchBot','Claude-User','PerplexityBot','Perplexity-User','Google-Extended','Applebot-Extended','Bingbot','Googlebot']
    rb='# Markase: all search and AI crawlers are welcome on public pages.\nUser-agent: *\nAllow: /\nDisallow: /tools/\nDisallow: /docs/\nDisallow: /next-chat-prompt.md\nDisallow: /README.md\n\n'
    for b in bots:rb+='User-agent: %s\nAllow: /\n\n'%b
    open(os.path.join(R,'robots.txt'),'w',encoding='utf8').write(rb+'Sitemap: %s/sitemap.xml\n'%SITE)
    # llms.txt
    L='# Markase\n\n> Markase is a web design and AI automation agency serving businesses in the US and India. We build fast websites, add an AI assistant that answers, qualifies and books calls around the clock, and connect automation (n8n, Zapier, Make, CRM follow-ups). Every project starts with a free 30-minute audit and a fixed quote.\n\nContact: %s, WhatsApp %s, Instagram @themarkase, LinkedIn markasee.\n\n## Services\n'%(EMAIL,PHONE)
    for slug,n,dsc in [('web-development','Web Development','Business websites, WordPress, landing pages, WooCommerce stores, 3D and interactive sites, websites with a built-in AI chatbot'),('ai-development','AI Development','Chatbots, AI assistants, lead bots and AI integration'),('automation','Automation','Workflows, CRM and lead follow-up, reporting, booking and reminders'),('marketing','Marketing','SEO, content, social media, email and WhatsApp, funnels and ads'),('consulting','Consulting','Free audit, team training, monthly retainers')]:L+='- [%s](%s): %s\n'%(n,url(slug),dsc)
    L+='\n## Services in detail\n'+''.join('- [%s](%s): %s\n'%(META[k][0].split(' | ')[0],url(k),META[k][1]) for k in P if k in META and (k in HUBS or any(k.startswith(x[0]) for x in FAMS)))
    L+='\n## Industries\n'+''.join('- [%s](%s): %s\n'%(META[k][0].split(' | ')[0],url(k),META[k][1]) for k in P if k.startswith('industry-') and k in META)
    L+='\n## Case studies\n'+''.join('- [%s](%s): %s\n'%(META[k][0].split(' | ')[0],url(k),META[k][1]) for k in P if k.startswith('work-') and k in META)
    L+='\n## Guides\n'+''.join('- [%s](%s): %s\n'%(a['title'],url('blog-'+a['slug']),a['desc']) for a in BL)
    L+='\n## Key pages\n- [Get started](%s): choose how to start: free checklist, ask a question, written proposal or audit, or a free 30-minute call\n- [Plans](%s): Website, Starter, Growth and Custom; fixed quote after the free audit, no public prices yet\n- [Process](%s): Discover, Design, Build, Launch, Support\n- [Work](%s): live client projects\n- [FAQ](%s): 52 answers on pricing, websites, AI assistants, automation, marketing and support\n- [Contact](%s): book a free strategy call\n- [Blog](%s): practical guides on websites, AI chatbots, automation and SEO\n- [Careers](%s): open roles: automation builder (full-time), AI chatbot, SEO and design internships, client outreach (contract)\n\n## Policies\n'%tuple(url(x) for x in ['start','plans','process','work','faq','contact','blog','careers'])
    for x,n in [('privacy','Privacy'),('terms','Terms'),('refund','Refunds'),('cookies','Cookies'),('disclaimer','Disclaimer')]:L+='- [%s](%s)\n'%(n,url(x))
    open(os.path.join(R,'llms.txt'),'w',encoding='utf8').write(L)
    # RSS feed for the blog
    def x(t):return html.escape(t,quote=False)
    items=''.join('<item><title>%s</title><link>%s</link><guid>%s</guid><pubDate>%s</pubDate><description>%s</description></item>'%(x(a['title']),url('blog-'+a['slug']),url('blog-'+a['slug']),datetime.date.fromisoformat(a.get('date',BDATE)).strftime('%a, %d %b %Y 00:00:00 +0000'),x(a['desc'])) for a in BL)
    open(os.path.join(R,'feed.xml'),'w',encoding='utf8').write('<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>Markase Blog</title><link>%s</link><description>Practical guides on websites, AI chatbots, automation and SEO for small businesses.</description><language>en</language>%s</channel></rss>\n'%(url('blog'),items))
    # llms-full.txt: readable text of every public page, for AI assistants and answer engines
    def txt(h):
        h=re.sub(r'(?is)<(script|style|svg|nav|header|footer|form|noscript)\b.*?</\1>','',h);h=re.sub(r'(?i)</(p|h\d|li|div|section|tr)>','\n',h);h=html.unescape(re.sub(r'<[^>]+>',' ',h))
        return '\n'.join(l for l in (re.sub(r'\s+',' ',x).strip() for x in h.split('\n')) if len(l)>1)
    F='# Markase: full text of public pages\n\n> Plain-text copy of Markase pages for AI assistants. Source of truth is the live site at %s/\n\n'%SITE
    for slug,kind in pages:
        if kind=='legal':continue
        h=open(os.path.join(R,slug+'.html'),encoding='utf8').read();m=re.search(r'(?is)<main\b.*?</main>',h);b=txt(m.group(0) if m else h[h.find('<body'):])
        F+='\n\n---\n## %s\nURL: %s\n\n%s\n'%(META.get(slug,(slug,))[0],url(slug),b[:3500])
    open(os.path.join(R,'llms-full.txt'),'w',encoding='utf8').write(F)
    print('seo done:',len(pages),'pages, site =',SITE)
    for w in warns:print('WARN',w)
main()
