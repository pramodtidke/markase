"""Plans page (plans.html) content, CSS, JS and renderer.
Imported by build_work.py (plans()). Flat link names only (build_all.py converts them).
No prices exist yet: every plan is a fixed quote after the free audit. When real prices exist,
add a 'from' line to each entry in PLANS (key 'price') and show it in cards().
Claims marked (confirm) in CONTEXT.md section 6h2 still need owner confirmation."""
import html,json
E=html.escape
def li(a):return ''.join('<li>%s</li>'%E(x) for x in a)

# ---------------------------------------------------------------- data
PLANS=[
dict(k='website',n='Website',tag='Plan 1',
 tl='A fast, premium website that turns visitors into calls.',
 best='Businesses with no site, or one that looks dated and does not bring enquiries.',
 notfor='You only need a chatbot or automation and your site is fine (see Starter).',
 time='About 1 week for a landing page, about 3 weeks for a business site. Confirmed in your plan.',
 hi=['Business website, WordPress site or landing page','Mobile-first design that matches your brand','Contact, booking and WhatsApp buttons where people act','Basic SEO setup so Google can read your pages','Tested on phone and desktop, then launch support'],
 groups=[('Design',['Custom design made for your brand, not a template swap','Mobile-first layouts that look sharp on every screen','Contact, booking and WhatsApp buttons placed where people act']),
  ('Build',['Business website, WordPress site (you can edit it yourself) or a focused landing page','Fast loading and clean code','Forms that reach your inbox','Basic SEO setup: titles, headings and structure Google can read']),
  ('Launch',['Every page tested on phone and desktop','Forms and buttons tested end to end','Domain connected and go live','A short walkthrough so you know how to use it','Launch support'])],
 ex='A clinic site with services, doctors, a booking button and reviews, built to feel credible and get a call.',
 out=['Chatbot and automation (available as an add-on)','Ongoing monthly marketing','Online store or 3D experience (quoted separately)'],
 need=['Logo, photos and brand colours if you have them','Your services, prices and common questions','Quick feedback at each review point'],
 get=['A private preview you can open on your phone','Your live, tested website','A walkthrough of how to edit and use it'],
 up='Add a chatbot, or move to Growth when enquiries start coming in faster than you can answer.',
 steps=[('Discover','Short call: goals, pages, content you already have.'),('Design','You approve the look and page plan.'),('Build','We build it and show progress at review points.'),('Test and launch','Every screen and form checked, then live.')],
 links=[('websites-business.html','Business websites'),('websites-wordpress.html','WordPress'),('websites-landing.html','Landing pages')],
 cta=('Get a quote','start.html?from=plans#proposal'),sv='websites.html'),
dict(k='starter',n='Starter',tag='Plan 2',
 tl='One chatbot or one automation, built and tested with you.',
 best='Businesses that want one clear win first, such as answering the same questions all day.',
 notfor='You already get steady leads and need a CRM and follow-ups connected (see Growth).',
 time='Often 1 to 3 weeks to launch. Confirmed in your plan.',
 hi=['One AI chatbot or one workflow, your pick','Built around your services, tone and tools','Tested with you before it goes live','Walkthrough and launch support'],
 groups=[('Pick one',['An AI chatbot that answers questions, shares details and books calls','Or one automation, such as form, instant reply and team task']),
  ('Build',['Trained on your own services, prices and policies','Clear limits: it says it does not know instead of guessing','Connected to the one tool it needs, such as your calendar or Google Sheets']),
  ('Launch',['Tested with you on real questions','Live on one channel','A walkthrough so you know how to use it','Launch support'])],
 ex='A chatbot on your website that answers pricing questions at midnight and puts a call on your calendar. Or: a form is submitted, the customer gets a reply and your team gets a task.',
 out=['Several channels at once','CRM sync and follow-up sequences','Monthly support'],
 need=['Your services, prices and the questions customers ask most','Where enquiries should go, and who replies','Access to the one tool we connect'],
 get=['A working chatbot or workflow, tested end to end','A walkthrough in simple language','Launch support'],
 up='Add WhatsApp, Instagram, CRM sync and follow-ups by moving to Growth.',
 steps=[('Discover','We pick the one thing worth fixing first.'),('Design','You approve the questions, answers or workflow.'),('Build and test','We build it and test with you.'),('Launch','Go live and walk you through it.')],
 links=[('ai-chatbots.html','Chatbots'),('automation-workflow.html','Workflow automation'),('automation-booking.html','Booking and reminders')],
 cta=('Get a quote','start.html?from=plans#proposal'),sv='ai-development.html'),
dict(k='growth',n='Growth',tag='Plan 3',
 tl='Chatbot, CRM and follow-ups working together.',
 best='Businesses that get steady enquiries and lose some, because replies are slow or follow-ups slip.',
 notfor='You still need a website first (start with Website, then add Growth).',
 time='Built in stages. The timeline is confirmed in your written plan.',
 hi=['Chatbot on your website, WhatsApp and Instagram','Every lead saved to your CRM, tagged by source','Automatic follow-ups that stop when they reply','Monthly support that keeps improving it'],
 groups=[('Channels',['Chatbot on your website, WhatsApp and Instagram','Answers questions, qualifies enquiries and books calls','Hands warm leads to you instead of cold names']),
  ('Leads and follow-up',['Every lead saved to your CRM and tagged by source and need','Automatic follow-ups by email and WhatsApp','Follow-ups stop the moment a lead replies','Reminders so nothing slips']),
  ('Support',['Monthly support: fixes and updates','We read real conversations and improve the answers','We suggest the next improvement that will matter'])],
 ex='An enquiry arrives at 11:47 PM. The reply goes out in seconds, the lead lands in your CRM, a follow-up is scheduled for 9:00 AM and the call is booked.',
 out=['A new website (add it from the Website plan)','SEO and content'],
 need=['Access to your CRM and the accounts we connect','Your services, offers and common questions','A heads-up when prices, offers or hours change'],
 get=['A connected system: chatbot, CRM and follow-ups','Monthly support after launch','A partner who keeps improving it'],
 up='Add a new website, SEO and content under one team with Custom.',
 steps=[('Discover','We map where enquiries come from and where they leak.'),('Design','You approve answers, pipeline stages and follow-ups.'),('Build and connect','Channels, CRM and follow-ups wired together.'),('Launch and improve','Live, then improved every month.')],
 links=[('ai-lead-bots.html','Lead bots'),('automation-crm.html','CRM and leads'),('ai-chatbots.html','Chatbots')],
 cta=('Get my free audit','start.html?from=plans#audit'),sv='automation.html'),
dict(k='custom',n='Custom',tag='Plan 4',
 tl='Website, AI and marketing in one team.',
 best='Businesses that want everything handled together, with one team and one plan.',
 notfor='You only need one thing done well (Website or Starter is simpler and smaller).',
 time='Agreed with you in writing, in phases.',
 hi=['WordPress or 3D website','Chatbot built in','SEO and content','Monthly retainer','One team, one written plan'],
 groups=[('Website',['WordPress or 3D and interactive website','Chatbot built in, so the site answers and books']),
  ('Marketing',['SEO: on-page, local and Google Business Profile','Content that answers real customer questions','Optional email, WhatsApp and social, quoted in the plan']),
  ('Partnership',['Monthly retainer with a plain-language report','Monthly review of results and real conversations','New pages and automations as your needs grow'])],
 ex='A new site, a chatbot that books calls, local SEO and a monthly review, all planned together and run by one team.',
 out=['Nothing is fixed: scope is agreed with you in writing'],
 need=['Your goals for the next 6 to 12 months','Your content, accounts and tools','A decision-maker for review points'],
 get=['A written plan and roadmap','One team across website, AI and marketing','A monthly report in plain language'],
 up='Nothing to upgrade to: we add or remove pieces as you grow.',
 steps=[('Audit','Free audit and a prioritised plan.'),('Scope','Phases, deliverables and fixed price in writing.'),('Build','Website, AI and marketing in the agreed order.'),('Retainer','Monthly review, fixes and new work.')],
 links=[('websites-3d.html','3D websites'),('marketing-seo.html','SEO'),('consulting-retainers.html','Monthly retainers')],
 cta=('Talk to us','contact.html'),sv='consulting.html'),
]

# rows: (label, website, starter, growth, custom); values: 'Y' included, 'A' add-on, '' none, or custom text
GROUPS=[('Website',[
 ('Business site, WordPress site or landing page','Y','','A','Y'),
 ('3D or interactive website','','','','Y'),
 ('Mobile-first design that matches your brand','Y','','A','Y'),
 ('Basic SEO setup','Y','','A','Y'),
 ('Contact, booking and WhatsApp buttons','Y','','A','Y')]),
 ('AI and automation',[
 ('AI chatbot','A','One chatbot or workflow','Y','Y'),
 ('Website, WhatsApp and Instagram channels','','','Y','Y'),
 ('Leads saved to your CRM','','','Y','Y'),
 ('Automatic follow-ups','','','Y','Y')]),
 ('Marketing',[
 ('Ongoing SEO and content','A','','','Y')]),
 ('Support',[
 ('Launch support and walkthrough','Y','Y','Y','Y'),
 ('Monthly support','A','','Y','Y'),
 ('Monthly report and review','','','','Y')]),
 ('How we work (every plan)',[
 ('Free audit first, you keep the report','Y','Y','Y','Y'),
 ('Fixed price in writing before work starts','Y','Y','Y','Y'),
 ('Written scope','Y','Y','Y','Y'),
 ('Review points as we build','Y','Y','Y','Y')])]

ADDONS=[('AI chatbot','Add a chatbot that answers questions and books calls to a new site.','Website','websites-ai-chatbot.html'),
 ('Monthly support','Fixes, updates and improvements every month after launch.','Website, Starter','consulting-retainers.html'),
 ('SEO and content','Get found on Google with on-page, local SEO and useful articles.','Website, Growth, Starter','marketing-seo.html'),
 ('Another channel','Put the same assistant on WhatsApp or Instagram as well.','Starter','ai-chatbots.html'),
 ('CRM and follow-ups','Save every lead and follow up automatically.','Starter','automation-crm.html'),
 ('Booking and reminders','Booking links tied to your calendar, with reminders that cut no-shows.','Any plan','automation-booking.html'),
 ('Online store','A WooCommerce shop with products, checkout and payments.','Website, Custom','websites-woocommerce.html'),
 ('3D and interactive site','A memorable site with 3D and motion, built to stay fast.','Website, Custom','websites-3d.html'),
 ('Team training','A hands-on workshop so your team can use AI and automation.','Any plan','consulting-training.html')]

IND=[('Real estate','industry-real-estate.html','Growth','Website','Instant replies to portal and ad enquiries, then site visits booked.'),
 ('E-commerce','industry-ecommerce.html','Website','Growth','A store that converts, then a bot for product questions and order follow-ups.'),
 ('Clinics','industry-clinics.html','Starter','Growth','Start with a booking chatbot, then connect your CRM and reminders.'),
 ('Home services','industry-home-services.html','Growth','Website','Fast quote requests answered, then a site that wins more local jobs.'),
 ('Professional services','industry-professional-services.html','Growth','Website','Qualify enquiries and book consultations, then upgrade the site.')]

QUOTE=[('Scope','What you need','Number of pages, features, and how much we build.'),
 ('Channels','Where customers reach you','Website, WhatsApp, Instagram and your CRM.'),
 ('Content','What you already have','Logo, photos, services and common questions. More ready content means less to write.'),
 ('Support','What happens after launch','Launch support only, or a monthly plan that keeps improving it.')]
INQUOTE=['What we will build, page by page or feature by feature','What is included, and what is not','The timeline and review points','What we need from you, and when','One fixed price in USD, or INR on request','Payment terms, so you know what is due and when','Any third-party tool costs, listed up front. Ad spend is never included.']
PROMISE=[('Free audit','You keep the report','Even if you never hire us. Not happy after the audit? You owe nothing.'),
 ('Fixed price','No surprise bills','The price is agreed in writing before work starts.'),
 ('Written scope','Everyone knows what is included','If it is not in the plan, it is not a surprise later.'),
 ('Plain language','No jargon','Clear updates at every step.')]
LADDER=[('Start','Website or Starter','One clear win, quick to launch.'),('Add','Chatbot, CRM, follow-ups','Connect what you already have.'),('Grow','Growth','Every lead answered and followed up.'),('Scale','Custom','Website, AI and marketing in one team.')]
STEPS4=[('Free audit','A 30-minute look at your site, enquiries and follow-ups. You get a one-page report and fix list. Keep it either way.'),
 ('Fixed quote, in writing','We recommend the smallest plan that solves your problem and agree scope and price before anything starts.'),
 ('Build with review points','We build in stages and show you progress on your phone, not only at the end.'),
 ('Launch and support','We test everything, go live and walk you through it. Monthly support if your plan includes it.')]
TOOLS=['WordPress','WooCommerce','n8n','Zapier','Make','WhatsApp','Instagram','Google Sheets','Google Calendar','Stripe','Razorpay','Your CRM']
FAQ=[('Pricing',[
 ('How much does each plan cost?','Every plan gets a fixed quote after your free audit, agreed in writing before we start. You only pay for what you need.'),
 ('Why are there no prices on this page?','Every business needs something different, so we quote after the audit. You get one fixed price, not a range.'),
 ('What decides my quote?','The number of pages, the channels you want connected (website, WhatsApp, Instagram), your CRM and tools, and how much content you already have.'),
 ('Which currency do you quote in?','USD by default, with an INR option.'),
 ('Are ad budgets or tool subscriptions included?','Ad spend is not included in marketing quotes. Third-party tool costs, if any, are listed in your quote so nothing is a surprise.')]),
 ('Choosing a plan',[
 ('What if I am not sure which plan fits?','Use the chooser at the top of this page or book the free audit. We will recommend the smallest plan that solves your problem.'),
 ('Can I start small and upgrade?','Yes. Many businesses begin with Website or Starter and add more later.'),
 ('Can I combine two plans?','Yes. For example, a new website plus a chatbot. We write it as one scope and one fixed price.'),
 ('What is the difference between Growth and Custom?','Growth connects the chatbot, CRM and follow-ups you need to stop losing enquiries. Custom adds a website and marketing with one team, and the scope is agreed with you in writing.')]),
 ('Working with us',[
 ('Is there a contract?','We agree the scope in writing before work starts, so you know exactly what is included.'),
 ('How long does a project take?','A simple chatbot or automation can often go live within a couple of weeks. A landing page takes about a week and a business site about three. We confirm the timeline in your plan.'),
 ('What do you need from me?','Your business details, your content (logo, photos, services) and quick feedback at each review point.'),
 ('What happens after launch?','Launch support is included in every plan. Growth and Custom include monthly support, and you can add it to Website or Starter.'),
 ('Is the free audit really free?','Yes. You keep the one-page report and fix list even if you never hire us.')])]

# ---------------------------------------------------------------- css / js
CSS='''<style>
.ch{display:flex;gap:10px;flex-wrap:wrap;margin-top:6px}.ch button{font:600 15px "Plus Jakarta Sans";padding:13px 22px;border-radius:999px;border:1px solid var(--ln);background:var(--card);color:var(--tx);cursor:pointer}.ch button.on{background:var(--or);border-color:var(--or);color:#1F2024}.chm{margin-top:16px;color:var(--mu);min-height:28px}.chm b{color:var(--or)}
.pg4{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;align-items:stretch}.pl{background:var(--card);border:1px solid var(--ln);border-radius:28px;padding:28px 24px;display:flex;flex-direction:column;transition:.35s}.pl.hl{border-color:var(--or);box-shadow:0 0 0 3px rgba(231,107,56,.25);transform:translateY(-6px)}.pl h3{font-size:26px}.pl .bf{color:var(--mu);margin:6px 0 14px;font-size:15px}.pl small{color:var(--or);font:700 12px "Plus Jakarta Sans";text-transform:uppercase;letter-spacing:.08em}.pl ul{margin:12px 0 18px;padding:0;list-style:none}.pl li{padding:7px 0 7px 24px;position:relative;font-size:15px;border-top:1px solid var(--ln)}.pl li:before{content:"\\2713";position:absolute;left:0;color:var(--or);font-weight:800}.pl .no li{color:var(--mu)}.pl .no li:before{content:"\\2013";color:var(--mu)}.pl .btn{margin-top:auto;text-align:center}.pl .sv{display:block;margin:12px 0 0;text-align:center;font:600 14px "Plus Jakarta Sans";color:var(--or);text-decoration:none}
.tw{overflow-x:auto;border:1px solid var(--ln);border-radius:22px;background:var(--card)}.tw table{width:100%;border-collapse:collapse;min-width:640px}.tw th,.tw td{padding:16px 18px;text-align:center;border-bottom:1px solid var(--ln);font-size:15px}.tw th{font:700 15px "Plus Jakarta Sans"}.tw td:first-child,.tw th:first-child{text-align:left;font-weight:600}.tw td{color:var(--mu)}.tw td.y{color:var(--or);font-weight:800}.tw tr:last-child td{border-bottom:0}
@media(max-width:1000px){.pg4{grid-template-columns:1fr 1fr}.pl.hl{transform:none}}@media(max-width:600px){.pg4{grid-template-columns:1fr}}
.fa4{margin-top:44px}
.hcta{display:flex;flex-wrap:wrap;gap:12px}
.ft .w>div:last-child a{display:inline-block;margin-bottom:8px}
.sn{top:calc(66px + env(safe-area-inset-top,0px))}
.ps{padding:60px 0}
.pcs{display:flex;flex-direction:column;gap:8px}.pl .tm{font-size:13.5px;color:var(--mu);border-top:1px solid var(--ln);padding:12px 0 0;margin:0 0 16px}.pl .tm b{color:var(--tx)}.pl .dl{display:block;margin:10px 0 0;text-align:center;font:600 14px "Plus Jakarta Sans";color:var(--or);text-decoration:none}
.dv{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:28px;padding:48px 0;border-top:1px solid var(--ln)}.dv:first-of-type{border-top:0}
.dv .hd small{font:700 12px "Plus Jakarta Sans";letter-spacing:.1em;text-transform:uppercase;color:var(--or)}.dv h2{margin:6px 0 8px;font-size:clamp(28px,4vw,40px)}.dv .lead{font-size:19px;color:var(--mu);margin:0 0 24px;max-width:640px}
.dg{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}.dg>div{background:var(--card);border:1px solid var(--ln);border-radius:20px;padding:20px}.dg h3{font-size:13px;color:var(--or);text-transform:uppercase;letter-spacing:.08em;margin-bottom:8px}.dg ul{margin:0;padding:0;list-style:none}.dg li{padding:7px 0 7px 24px;position:relative;font-size:15px;border-top:1px solid var(--ln)}.dg li:first-child{border-top:0}.dg li:before{content:"\\2713";position:absolute;left:0;color:var(--or);font-weight:800}
.dv .pr{margin:18px 0}.dv .no{margin:0 0 20px;padding:0;list-style:none;display:flex;flex-wrap:wrap;gap:8px}.dv .no li{border:1px solid var(--ln);background:var(--card);border-radius:999px;padding:7px 14px;font-size:14px;color:var(--mu)}.dv .no li:before{content:"\\2013  ";color:var(--mu)}
.dv h4{font:700 13px "Plus Jakarta Sans";letter-spacing:.08em;text-transform:uppercase;margin:22px 0 8px;color:var(--tx)}
.ms{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin:0;padding:0;list-style:none;counter-reset:ms}.ms li{counter-increment:ms;background:var(--tint);border-radius:16px;padding:14px 14px 14px;font-size:13.5px;color:var(--mu)}.ms li:before{content:counter(ms);display:grid;place-items:center;width:26px;height:26px;border-radius:50%;background:var(--or);color:#1F2024;font:800 13px "Plus Jakarta Sans";margin-bottom:8px}.ms b{display:block;color:var(--tx);font:700 15px "Plus Jakarta Sans";margin-bottom:2px}
.sd{position:sticky;top:140px;align-self:start;background:var(--card);border:1.5px solid var(--ln);border-radius:26px;padding:24px;display:flex;flex-direction:column;gap:4px}.sd h3{font-size:13px;color:var(--or);text-transform:uppercase;letter-spacing:.08em;margin:14px 0 4px}.sd h3:first-child{margin-top:0}.sd p{margin:0;font-size:15px;color:var(--mu)}.sd ul{margin:0;padding-left:18px;font-size:15px;color:var(--mu)}.sd li{padding:2px 0}.sd .btn{margin-top:16px;text-align:center}.sd .sl{display:flex;flex-wrap:wrap;gap:6px 14px;margin-top:12px}.sd .sl a{font:600 13.5px "Plus Jakarta Sans";color:var(--or);text-decoration:none}
.tw th.hl2,.tw td.hl2{background:color-mix(in srgb,var(--tint) 70%,transparent)}.tw .gr td{background:var(--tint);text-align:left;font:700 12px "Plus Jakarta Sans";letter-spacing:.1em;text-transform:uppercase;color:var(--or);padding:10px 18px}.tw td:first-child{position:sticky;left:0;background:var(--card);min-width:210px}.tw .gr td:first-child{background:var(--tint)}.tw td.a{color:var(--tx);font-weight:600}.tw td.n{color:var(--mu)}.tw table{min-width:760px}
.tsw{display:none}
.ao{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.ao .fc{display:flex;flex-direction:column}.ao .fc a.l{margin-top:auto;padding-top:14px;font:600 14px "Plus Jakarta Sans";color:var(--or);text-decoration:none}.ao .wk{font-size:13px;color:var(--mu);margin-top:10px}.ao .wk b{color:var(--tx)}
.ix{display:grid;grid-template-columns:repeat(5,1fr);gap:14px}.ix a{display:flex;flex-direction:column;gap:8px;text-decoration:none;background:var(--card);border:1px solid var(--ln);border-radius:22px;padding:20px;transition:.3s}.ix a:hover{border-color:var(--or);transform:translateY(-4px)}.ix h3{font-size:18px}.ix p{margin:0;font-size:14px;color:var(--mu)}.ix .rt2{display:flex;flex-wrap:wrap;gap:6px;align-items:center;font:700 12px "Plus Jakarta Sans";color:var(--or)}.ix .rt2 span{background:var(--tint);border-radius:999px;padding:4px 10px}.ix .rt2 i{font-style:normal;color:var(--mu)}
.lad{display:grid;grid-template-columns:repeat(4,1fr);gap:0;margin-top:6px}.lad>div{position:relative;background:var(--card);border:1px solid var(--ln);padding:22px 22px 22px 26px}.lad>div:first-child{border-radius:22px 0 0 22px}.lad>div:last-child{border-radius:0 22px 22px 0}.lad>div+div{margin-left:-1px}.lad small{font:700 12px "Plus Jakarta Sans";letter-spacing:.1em;text-transform:uppercase;color:var(--or)}.lad h3{font-size:18px;margin:4px 0 6px}.lad p{margin:0;font-size:14.5px;color:var(--mu)}.lad>div:nth-child(2n){background:color-mix(in srgb,var(--tint) 55%,var(--card))}
.qb{align-items:start;display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:16px}.qb>div{background:var(--card);border:1px solid var(--ln);border-radius:26px;padding:28px}.qb h3{font-size:19px;margin-bottom:12px}.qb ul{margin:0;padding:0;list-style:none}.qb li{padding:9px 0 9px 28px;position:relative;border-top:1px solid var(--ln);color:var(--mu)}.qb li:before{content:"\\2713";position:absolute;left:4px;color:var(--or);font-weight:800}.qb .al{background:linear-gradient(160deg,var(--tint),var(--card));border-color:var(--or)}.qb .al p{color:var(--mu);margin:0 0 10px}
.fg4{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.fh{font:700 13px "Plus Jakarta Sans";letter-spacing:.1em;text-transform:uppercase;color:var(--or);margin:30px 0 12px}.fh:first-of-type{margin-top:0}
.tl2{margin-top:6px}
@media(max-width:1100px){.dv{grid-template-columns:1fr}.sd{position:static}.ix{grid-template-columns:repeat(3,1fr)}}
@media(max-width:900px){.dg,.ao,.qb{grid-template-columns:1fr}.ms{grid-template-columns:1fr 1fr}.lad{grid-template-columns:1fr 1fr;gap:10px}.lad>div,.lad>div:first-child,.lad>div:last-child{border-radius:20px;margin-left:0}.fg4{grid-template-columns:1fr 1fr}.ix{grid-template-columns:1fr 1fr}}
@media(max-width:560px){.ms,.lad,.fg4,.ix{grid-template-columns:1fr}.ps{padding:44px 0}}
@media(max-width:700px){.tw table{min-width:520px}.tw td:first-child{min-width:128px;max-width:128px;font-size:13px;line-height:1.35}.tw th,.tw td{padding:10px 8px;font-size:13px}.tw th:first-child{min-width:128px}.tw td.a{font-size:12px;white-space:normal;min-width:96px}.tsw{display:block;margin:0 0 10px;font:600 13px 'Plus Jakarta Sans',sans-serif;color:var(--or)}}
</style>'''

JS='''<script>(function(){
var M={site:["website","You need a website that books clients."],reply:["starter","A single chatbot or automation is the quickest win."],lead:["growth","You get enquiries and need them answered and followed up."],all:["custom","Website, AI and marketing handled together."]};
var b=document.querySelectorAll('.ch button'),m=document.getElementById('chm');
b.forEach(function(x){x.onclick=function(){var r=M[x.dataset.k],n=r[0].charAt(0).toUpperCase()+r[0].slice(1);b.forEach(function(y){y.classList.toggle('on',y===x)});document.querySelectorAll('.pl').forEach(function(p){p.classList.toggle('hl',p.id===r[0])});m.innerHTML=r[1]+' We suggest the <b>'+n+'</b> plan. <a href="#d-'+r[0]+'" style="color:var(--or);font-weight:600">See everything it includes</a>. The free audit confirms it.';document.getElementById(r[0]).scrollIntoView({block:'center',behavior:'smooth'})}})})()</script>'''

# ---------------------------------------------------------------- render
def cell(v):
    if v=='Y':return '<td class="y">✓</td>'
    if v=='A':return '<td class="a">Add-on</td>'
    if v=='':return '<td class="n">&ndash;</td>'
    return '<td class="a">%s</td>'%E(v)

def cards():
    o='<div class="pg4">'
    for p in PLANS:
        o+='<div class="pl rv" id="%s"><small>%s</small><h3>%s</h3><p class="bf">%s</p><p class="bf" style="margin-top:-6px"><b>Best for:</b> %s</p><p class="tm"><b>Typical timeline:</b> %s</p><ul>%s</ul><a class="btn" href="%s">%s</a><a class="dl" href="#d-%s">See everything included &darr;</a></div>'%(p['k'],E(p['tag']),p['n'],E(p['tl']),E(p['best']),E(p['time']),li(p['hi']),p['cta'][1],p['cta'][0],p['k'])
    return o+'</div>'

def detail(p):
    g=''.join('<div><h3>%s</h3><ul>%s</ul></div>'%(E(h),li(x)) for h,x in p['groups'])
    st=''.join('<li><b>%s</b>%s</li>'%(E(a),E(b)) for a,b in p['steps'])
    lk=''.join('<a href="%s">%s &rarr;</a>'%(h,E(t)) for h,t in p['links'])
    return ('<article class="dv" id="d-%s"><div><div class="hd"><small>%s</small><h2>%s</h2><p class="lead">%s</p></div>'
     '<div class="dg">%s</div><div class="pr"><b>What it looks like</b><p>%s</p></div>'
     '<h4>Not included</h4><ul class="no">%s</ul><h4>How it runs</h4><ol class="ms">%s</ol></div>'
     '<aside class="sd"><h3>Best for</h3><p>%s</p><h3>Probably not for you if</h3><p>%s</p><h3>Typical timeline</h3><p>%s</p><h3>You provide</h3><ul>%s</ul><h3>You get</h3><ul>%s</ul><h3>Where next</h3><p>%s</p><a class="btn" href="%s">%s</a><div class="sl">%s</div></aside></article>'
     )%(p['k'],E(p['tag']),p['n'],E(p['tl']),g,E(p['ex']),li(p['out']),st,E(p['best']),E(p['notfor']),E(p['time']),li(p['need']),li(p['get']),E(p['up']),p['cta'][1],p['cta'][0],lk)

def table():
    o='<div class="tw rv"><table><thead><tr><th>What you get</th><th>Website</th><th>Starter</th><th>Growth</th><th>Custom</th></tr></thead><tbody>'
    for g,rows in GROUPS:
        o+='<tr class="gr"><td colspan="5">%s</td></tr>'%E(g)
        for r in rows:o+='<tr><td>%s</td>%s</tr>'%(E(r[0]),''.join(cell(c) for c in r[1:]))
    return o+'</tbody></table></div><p style="color:var(--mu);margin-top:14px;font-size:14.5px">Add-on means we can include it for an extra quote. The audit tells you exactly what you need.</p>'

def faq_ld():
    qs=[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for _,l in FAQ for q,a in l]
    return '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":qs},ensure_ascii=False)+'</script>'

def render(head,nav,FOOT,JSBASE,PCSS=''):
    o=head('Website, Starter, Growth & Custom Plans | Markase','Compare Markase plans in detail: Website, Starter, Growth and Custom. See what is included, timelines, add-ons and how your fixed quote is built after a free audit.').replace('</head>',PCSS+CSS+faq_ld()+'</head>')+nav('plans')
    o+=('<main><section class="hero"><div class="w"><span class="bd"><i></i>Plans</span><h1>Pick a starting point. <em class="s">Pay for what you need.</em></h1>'
     '<p class="l">Four plans, one simple rule: a free audit first, then one fixed quote agreed in writing before we start. No surprise bills.</p>'
     '<div class="hcta"><a class="btn" href="contact.html">Get my free audit</a><a class="btn gh" href="#compare">Compare plans</a></div>'
     '<div class="fa fa4"><div><small>Audit</small><b>Free 30 minutes. Keep the report.</b></div><div><small>Price</small><b>Fixed quote, agreed in writing</b></div><div><small>Currency</small><b>USD by default, INR option</b></div><div><small>Serving</small><b>Businesses in the US and India</b></div></div></div></section>')
    o+='<nav class="sn" aria-label="On this page"><div class="w">'+''.join('<a href="#%s">%s</a>'%x for x in [('choose','Find my plan'),('plans','Plans'),('details','Full details'),('compare','Compare'),('addons','Add-ons'),('industries','By industry'),('quote','Your quote'),('faq','FAQ')])+'</div></nav>'
    o+='<section id="choose" style="padding-bottom:20px"><div class="w"><span class="k">Not sure which?</span><h2 style="margin-bottom:18px">What do you need most?</h2><div class="ch"><button type="button" data-k="site">A website</button><button type="button" data-k="reply">Faster replies</button><button type="button" data-k="lead">Enquiries and follow-ups</button><button type="button" data-k="all">Everything together</button></div><p class="chm" id="chm">Tap an option and we will point you to a plan.</p></div></section>'
    o+='<section id="plans" style="padding-top:30px"><div class="w">'+cards()+'</div></section>'
    # ladder
    o+='<section style="padding-top:0"><div class="w"><span class="k">Grow at your pace</span><h2>Start small. Add more when it pays off.</h2><div class="lad rv">'+''.join('<div><small>%s</small><h3>%s</h3><p>%s</p></div>'%x for x in LADDER)+'</div></div></section>'
    o+='<section id="details" style="background:var(--tint);padding:70px 0 30px"><div class="w"><span class="k">Full details</span><h2 style="margin-bottom:6px">Exactly what is in each plan</h2><p style="color:var(--mu);max-width:640px;margin:0 0 6px;font-size:18px">What we build, what you provide, what you get, and what is not included, so nothing is a surprise.</p>'+''.join(detail(p) for p in PLANS)+'</div></section>'
    o+='<section id="compare"><div class="w"><span class="k">Side by side</span><h2>Compare the plans</h2><p class="tsw">Swipe the table sideways to see every plan &rarr;</p>'+table()+'</div></section>'
    o+='<section id="addons" style="background:var(--tint)"><div class="w"><span class="k">Mix and match</span><h2>Add-ons for any plan</h2><p style="color:var(--mu);max-width:640px;margin:-14px 0 28px;font-size:18px">Need a bit more than your plan includes? Add one piece. It goes into the same written scope and the same fixed price.</p><div class="ao">'+''.join('<div class="fc rv"><u>Add-on</u><h3>%s</h3><p>%s</p><div class="wk"><b>Works with:</b> %s</div><a class="l" href="%s">Learn more &rarr;</a></div>'%(E(a),E(b),E(c),d) for a,b,c,d in ADDONS)+'</div></div></section>'
    o+='<section id="industries"><div class="w"><span class="k">By industry</span><h2>Where businesses like yours usually start</h2><div class="ix">'+''.join('<a class="rv" href="%s"><h3>%s</h3><div class="rt2"><span>%s</span><i>then</i><span>%s</span></div><p>%s</p></a>'%(h,E(n),E(s),E(t),E(d)) for n,h,s,t,d in IND)+'</div><p style="color:var(--mu);margin-top:14px;font-size:14.5px">A starting suggestion only. The free audit confirms what fits your business.</p></div></section>'
    # quote
    o+='<section id="quote" style="background:var(--tint)"><div class="w"><span class="k">How your quote is built</span><h2>No guessing, no surprises</h2><div class="fg">'+''.join('<div class="fc rv"><u>%s</u><h3>%s</h3><p>%s</p></div>'%x for x in QUOTE)+'</div><div class="qb"><div class="rv"><h3>What is in your written quote</h3><ul>'+li(INQUOTE)+'</ul></div><div class="al rv"><h3>From audit to launch</h3><div class="tl tl2" style="margin-top:20px"><div class="fl"></div>'+''.join('<div class="st" data-n="%d"><h3>%s</h3><p>%s</p></div>'%(i+1,E(a),E(b)) for i,(a,b) in enumerate(STEPS4))+'</div><p><a href="process.html" style="color:var(--or);font-weight:600">See the full process &rarr;</a></p></div></div><div class="fg4" style="margin-top:16px">'+''.join('<div class="fc rv"><u>%s</u><h3>%s</h3><p>%s</p></div>'%x for x in PROMISE)+'</div></div></section>'
    o+='<section><div class="w"><span class="k">Tools we work with</span><h2 style="margin-bottom:6px">Built on tools you already know</h2><div class="sk">'+''.join('<span>%s</span>'%E(t) for t in TOOLS)+'</div><p style="color:var(--mu);font-size:14.5px;margin:0">We pick the tools that fit your business. Third-party tool costs, if any, are listed in your quote.</p></div></section>'
    o+='<section id="faq" style="padding-top:0"><div class="w"><span class="k">Questions about plans</span><h2>Good to know</h2>'
    for g,l in FAQ:
        o+='<div class="fh">%s</div>'%E(g)+''.join('<details class="dt rv"><summary>%s</summary><p>%s</p></details>'%(E(q),E(a)) for q,a in l)
    o+='<p style="color:var(--mu);margin-top:18px">More answers in the <a href="faq.html" style="color:var(--or);font-weight:600">full FAQ</a>.</p></div></section>'
    o+='<section style="padding-top:0"><div class="w"><div class="nx rv"><div><span class="k" style="color:#1F2024">Step one is free</span><h2>Get your fixed quote after a free audit</h2></div><a class="btn" href="https://cal.com/markase/30min" target="_blank" rel="noopener">Book a free strategy call</a></div></div></section></main>'
    return o+FOOT+JSBASE+JS+'</body></html>'
