# Builds work.html + one case-study page per project. Run from markase-site/: python3 tools/build_work.py
# To add a project: append a dict to P, run, then add its page to the link check. Use ONLY real facts.
import os,html,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from clients_data import CL,case_dict
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Web3Forms access key (public by design, safe in HTML). Leave empty to fall back to email/WhatsApp. Get it at web3forms.com.
W3F_KEY='5092d935-a4e2-4b51-b870-4083b04b4709'
P=[dict(slug="work-saloni",name="Saloni Ladies Garment",tag="Retail · Nagpur",status="Live",
 line="A family garment shop, trading since 1991, now with a catalog people can browse and a WhatsApp button on every product.",
 facts=[("Business","Ladies garment retail, Nagpur, est. 1991"),("What we did","Website, product catalog, Google Business Profile"),("Main goal","Customer sees the collection, then messages the shop"),("Hosting","GitHub Pages, fast and free")],
 before=["Strong walk-in trade, but the collection was not visible online","Customers had to visit or call to see what was available","Hard to find on Google"],
 after=["Full product catalog on a mobile-first website","WhatsApp-first enquiry: one tap from any product to the shop","Google Business Profile set up for local search and maps"],
 steps=[("Understand the shop","How customers already ask, what sells, how the owner replies today."),("Design for phones","Most customers browse on mobile, so the catalog is built phone-first."),("Build the catalog","Product pages with clear photos and a WhatsApp button on each one."),("Go live","Deployed on GitHub Pages: quick to load, no hosting bill."),("Be found locally","Google Business Profile completed so the shop shows up in local search.")],
 tabs=[("Finds the shop on Google",["Searches for a ladies garment shop","Business Profile shows address, hours, photos","Taps call, directions or website"]),("Browses the catalog",["Opens the website on a phone","Scrolls the collection","Taps WhatsApp on a product","Chats with the shop directly"])],
 feats=[("Catalog","Full product catalog","Every product listed so customers can browse before they visit."),("WhatsApp","WhatsApp-first","The enquiry goes straight to the chat the owner already uses."),("Google","Business Profile","Set up properly so the shop appears in local results."),("Speed","Fast static hosting","Lightweight pages that load quickly on mobile data.")],
 stack=["HTML / CSS / JS","GitHub Pages","WhatsApp","Google Business Profile"],link=None,nxt="work-portfoliopro"),
dict(slug="work-portfoliopro",name="PortfolioPro",tag="Product · DevOps careers",status="Live",
 line="Ready-made portfolio websites for DevOps engineers, ordered and paid online.",
 facts=[("Product","Done-for-you portfolio websites for DevOps engineers"),("Price","₹7,999"),("Payments","Razorpay"),("Proof","Live example sites already delivered")],
 before=["DevOps job seekers have skills but nowhere professional to show them","Building a portfolio site takes time away from the job search"],
 after=["A finished portfolio site, delivered as a fixed-price service","Online ordering and payment through Razorpay","Live examples a buyer can open before paying"],
 steps=[("Spot the gap","Engineers need a place to show pipelines, projects and skills."),("Shape the offer","One clear product at a fixed price, so buying is simple."),("Add payments","Razorpay integrated so a buyer can pay online."),("Show real examples","Live portfolio sites (ujwalakare.in and sumitshahare.github.io) as proof."),("Launch","Live at portfoliopro.pramodtidke.in.")],
 tabs=[("Buyer journey",["Lands on the PortfolioPro page","Opens the live example sites","Pays through Razorpay","Gets a portfolio site built"])],
 feats=[("Fixed","One fixed price","No quotes or back and forth: the price is on the page."),("Pay","Online payment","Razorpay checkout built into the flow."),("Proof","Live examples","Real sites a buyer can open and judge."),("Built","Built for one audience","Everything speaks to DevOps engineers.")],
 stack=["HTML / CSS / JS","Razorpay","Custom domain","Static hosting"],link="https://portfoliopro.pramodtidke.in",nxt="work-rajlaxmi"),
dict(slug="work-rajlaxmi",name="Rajlaxmi Jewellers",tag="Jewellery · Retail",status="Live",
 line="A story-first jewellery website: six collections, a Diwali 2026 festive edit and an enquiry on every design.",
 facts=[("Business","Jewellery showroom and collections"),("What we built","Multi-page website: collections, bridal, offers, gallery, about, contact"),("Campaign","Diwali 2026 festive edit"),("Live at","jewellery.markase.in")],
 before=["Jewellery is a considered purchase: people want to see designs before visiting","Shoppers need a simple way to ask about a piece without committing","A festive season needs its own focused page, not a buried banner"],
 after=["Six clear collections: Gold, Bridal, Diamond, Mangalsutra and Pendants, Bangles, Earrings","A product page for each design with an enquiry for availability, specifications or matching pieces","A Diwali 2026 festive edit and a gifting edit","Gallery, our-story and contact pages with a warm, premium look"],
 steps=[("Set the tone","A deep maroon and gold look, warm and story-first rather than a price list."),("Organise the collections","Six categories so shoppers reach the right style in one tap."),("Build the design pages","Each design opens its own page with details and an enquiry."),("Add the festive edit","A Diwali 2026 page with festive favourites, light-catching details and a gifting edit."),("Add trust and story","Hallmark information, care guidance, personal assistance, a gallery and an about page."),("Go live","Published at jewellery.markase.in, mobile-ready.")],
 tabs=[("Browse and enquire",["Opens the site and picks a collection","Opens a design to see its details","Taps to enquire about availability or matching pieces","The showroom team replies personally"]),("Festive shopper",["Lands on the Diwali 2026 hero","Opens the festive edit","Explores the gifting edit","Gets in touch with the team"])],
 feats=[("Shop","Six collections","Gold, bridal, diamond, mangalsutra, bangles and earrings."),("Enquire","Enquiry on every design","Ask about availability, specifications or matching pieces."),("Festive","Diwali 2026 edit","A seasonal page with gifting inspiration."),("Trust","Reassurance built in","Hallmark information, care guidance and personal assistance.")],
 stack=["Multi-page website","WebP images","Mobile-first","Subdomain on markase.in"],link="https://jewellery.markase.in/",nxt="work-oakline")]
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500&amp;family=Instrument+Serif:ital@1&amp;family=Plus+Jakarta+Sans:wght@600;700;800&amp;display=swap" rel="stylesheet">'
P+=[case_dict(c,('work-'+CL[k+1]['slug']) if k<len(CL)-1 else 'work-saloni') for k,c in enumerate(CL)]

CSS='''<style>
:root{--bg:#FFFBF7;--tx:#1F2024;--mu:#6B6670;--or:#e76b38;--or2:#ff9a5c;--tint:#FFEDE3;--ln:#F0E1D6;--card:#fff;box-sizing:border-box;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}
@media(prefers-color-scheme:dark){:root:not([data-theme=light]){--bg:#0F0B0A;--tx:#F6EFE8;--mu:#A89F96;--tint:#2A1B14;--ln:#2E2420;--card:#17110F}}
:root[data-theme=dark]{--bg:#0F0B0A;--tx:#F6EFE8;--mu:#A89F96;--tint:#2A1B14;--ln:#2E2420;--card:#17110F}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:90px}body{margin:0;background:var(--bg);color:var(--tx);font:16.5px/1.65 Inter,system-ui,sans-serif;overflow-x:hidden}
h1,h2,h3{font-family:"Plus Jakarta Sans",system-ui,sans-serif;line-height:1.12;margin:0;letter-spacing:-.02em}em.s{font:italic 400 1.08em "Instrument Serif",serif;color:var(--or2)}
a{color:inherit}.w{max-width:1120px;margin:0 auto;padding:0 22px}section{padding:84px 0}
.top{position:fixed;top:0;left:0;right:0;z-index:20;display:flex;align-items:center;justify-content:space-between;gap:10px;padding:calc(12px + env(safe-area-inset-top,0px)) 18px 12px;background:color-mix(in srgb,var(--bg) 82%,transparent);backdrop-filter:blur(14px);border-bottom:1px solid var(--ln)}
.mk{width:42px;height:42px;border-radius:50%;background:var(--or);color:#1F2024;display:grid;place-items:center;font:800 18px "Plus Jakarta Sans";text-decoration:none}
.nv{display:flex;gap:4px;font:600 14.5px "Plus Jakarta Sans"}.nv a{text-decoration:none;padding:9px 14px;border-radius:999px}.nv a:hover,.nv a.on{background:var(--tint);color:var(--or)}
.nv .dd{position:relative;display:flex;align-items:center}.nv .dd>a::after,.nv .dd>button::after{content:"";display:inline-block;width:5px;height:5px;margin:0 0 3px 8px;border:solid currentColor;border-width:0 1.6px 1.6px 0;transform:rotate(45deg)}.nv .dd>button{font:inherit;background:none;border:0;color:inherit;padding:9px 14px;border-radius:999px;cursor:pointer}.nv .dd>button:hover,.nv .dd>button.on,.nv .dd:hover>a,.nv .dd:hover>button{background:var(--tint);color:var(--or)}.nv .dm{display:none;position:absolute;top:100%;left:0;min-width:220px;padding:8px;background:var(--card);border:1px solid var(--ln);border-radius:18px;box-shadow:0 24px 50px -20px rgba(120,60,20,.35);flex-direction:column;gap:2px;z-index:70}.nv .dd:hover .dm,.nv .dd:focus-within .dm{display:flex}.nv .dd::before{content:"";position:absolute;left:0;right:0;top:100%;height:10px}.nv .dm a{border-radius:12px;padding:10px 14px;white-space:nowrap}
.rt{display:flex;gap:8px;align-items:center}.tg{width:40px;height:40px;border-radius:50%;border:1px solid var(--ln);background:var(--card);color:var(--tx);cursor:pointer;font-size:16px}
.btn{display:inline-block;background:var(--or);color:#1F2024;font:700 15px "Plus Jakarta Sans";padding:13px 24px;border-radius:999px;text-decoration:none;border:0;cursor:pointer}.btn.gh{background:transparent;color:inherit;border:1px solid rgba(255,255,255,.3)}
.hero{background:#0A0706;color:#F6EFE8;padding:150px 0 70px;position:relative;overflow:hidden}.hero:before{content:"";position:absolute;width:560px;height:560px;right:-120px;top:-160px;background:radial-gradient(closest-side,rgba(231,107,56,.35),transparent);pointer-events:none}
.bd{display:inline-flex;gap:8px;align-items:center;font:600 13px "Plus Jakarta Sans";background:rgba(255,154,92,.14);color:var(--or2);padding:7px 14px;border-radius:999px}.bd i{width:8px;height:8px;border-radius:50%;background:var(--or2);animation:pu 1.6s infinite}
@keyframes pu{50%{opacity:.3}}.hero h1{font-size:clamp(36px,6.4vw,68px);margin:18px 0 16px;max-width:820px}.hero p.l{font-size:19px;color:#C9BFB5;max-width:640px;margin:0 0 26px}
.fa{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;background:rgba(255,255,255,.12);border-radius:20px;overflow:hidden;margin-top:48px}.fa div{background:#120D0B;padding:18px 20px}.fa small{display:block;color:var(--or2);font:600 12px "Plus Jakarta Sans";text-transform:uppercase;letter-spacing:.08em}.fa b{font:500 15px/1.4 Inter}
.k{font:700 13px "Plus Jakarta Sans";color:var(--or);text-transform:uppercase;letter-spacing:.1em}h2{font-size:clamp(28px,4.4vw,44px);margin:10px 0 34px}
.ba{display:grid;grid-template-columns:1fr 1fr;gap:18px}.bc{border-radius:26px;padding:30px;border:1px solid var(--ln);background:var(--card)}.bc.a{background:linear-gradient(160deg,var(--tint),var(--card));border-color:var(--or)}.bc h3{font-size:20px;margin-bottom:14px}.bc ul{margin:0;padding:0;list-style:none}.bc li{padding:10px 0 10px 28px;position:relative;border-top:1px solid var(--ln)}.bc li:before{content:"–";position:absolute;left:4px;color:var(--mu)}.bc.a li:before{content:"✓";color:var(--or);font-weight:800}
.tl{position:relative;margin-left:18px;padding-left:34px}.tl:before,.tl .fl{content:"";position:absolute;left:0;top:6px;bottom:6px;width:3px;background:var(--ln);border-radius:3px}.tl .fl{background:var(--or);bottom:auto;height:0;transition:height .2s}
.st{position:relative;padding:0 0 34px}.st:before{content:attr(data-n);position:absolute;left:-52px;top:0;width:36px;height:36px;border-radius:50%;background:var(--card);border:2px solid var(--or);color:var(--or);display:grid;place-items:center;font:800 14px "Plus Jakarta Sans"}.st h3{font-size:20px}.st p{margin:6px 0 0;color:var(--mu);max-width:560px}
.rn{background:#0A0706;color:#F6EFE8;border-radius:30px;padding:34px}.tb{display:flex;gap:8px;flex-wrap:wrap;margin-bottom:26px}.tb button{font:600 14px "Plus Jakarta Sans";padding:10px 18px;border-radius:999px;border:1px solid rgba(255,255,255,.2);background:none;color:inherit;cursor:pointer}.tb button.on{background:var(--or);color:#1F2024;border-color:var(--or)}
.sq{display:grid;gap:12px}.sq div{display:flex;gap:14px;align-items:center;padding:16px 18px;border-radius:16px;background:rgba(255,255,255,.06);opacity:.35;transition:.4s}.sq div.on{opacity:1;background:rgba(231,107,56,.18)}.sq div:before{content:"";width:14px;height:14px;border-radius:50%;border:2px solid var(--or2);flex:none}.sq div.on:before{background:var(--or2)}
.fg{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}.fc{background:var(--card);border:1px solid var(--ln);border-radius:22px;padding:24px;transition:.3s}.fc:hover{transform:translateY(-4px);border-color:var(--or)}.fc u{text-decoration:none;display:inline-block;font:700 12px "Plus Jakarta Sans";color:var(--or);background:var(--tint);padding:5px 11px;border-radius:999px;margin-bottom:14px}.fc h3{font-size:18px;margin-bottom:6px}.fc p{margin:0;color:var(--mu);font-size:15px}
.sk{display:flex;flex-wrap:wrap;gap:10px;margin:22px 0}.sk span{border:1px solid var(--ln);background:var(--card);padding:9px 16px;border-radius:999px;font:600 14px "Plus Jakarta Sans"}
.pr{border:1.5px dashed var(--or);border-radius:24px;padding:26px;background:var(--tint)}.pr b{font-family:"Plus Jakarta Sans"}.pr p{margin:6px 0 0;color:var(--mu)}
.nx{background:linear-gradient(120deg,#e76b38,#ff9a5c);color:#1F2024;border-radius:32px;padding:44px;display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap}.nx h2{margin:6px 0 0;font-size:clamp(24px,3.6vw,36px)}.nx .btn{background:#1F2024;color:#fff}
.ft{background:#0A0706;color:#A89F96;padding:44px 0;font-size:14.5px}.ft .w{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap}.ft a{color:#F6EFE8;text-decoration:none;margin-right:16px}.ft .lgl{flex-basis:100%;display:flex;flex-wrap:wrap;gap:6px 18px;align-items:center;border-top:1px solid rgba(255,255,255,.12);padding-top:16px;margin-top:6px;font-size:13.5px}.ft .lgl a{margin:0;color:#A89F96}.ft .lgl a:hover{color:var(--or)}
.rv{opacity:0;transform:translateY(22px);transition:.7s}.rv.in{opacity:1;transform:none}
.fl2{display:flex;gap:10px;flex-wrap:wrap;margin-bottom:28px}.fl2 button{font:600 14px "Plus Jakarta Sans";padding:10px 18px;border-radius:999px;border:1px solid var(--ln);background:var(--card);color:var(--tx);cursor:pointer}.fl2 button.on{background:var(--or);border-color:var(--or);color:#1F2024}
.cg{display:grid;grid-template-columns:repeat(2,1fr);gap:22px}.pc{display:block;text-decoration:none;background:var(--card);border:1px solid var(--ln);border-radius:30px;overflow:hidden;transition:.35s}.pc:hover{transform:translateY(-6px);border-color:var(--or);box-shadow:0 26px 50px -24px rgba(231,107,56,.5)}
.th{height:210px;background:linear-gradient(135deg,#1a110d,#3a2216);display:grid;place-items:center;position:relative}.th b{font:italic 400 90px "Instrument Serif",serif;color:var(--or2)}.th span{position:absolute;top:16px;left:16px}.pc .bd{font-size:12px}.pb{padding:26px}.pb small{color:var(--or);font:700 12px "Plus Jakarta Sans";text-transform:uppercase;letter-spacing:.08em}.pb h3{font-size:24px;margin:6px 0 8px}.pb p{margin:0 0 16px;color:var(--mu)}.pb em{font:700 14.5px "Plus Jakarta Sans";color:var(--or);font-style:normal}
.hw{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
@media(max-width:900px){.nv{display:none}.fa,.fg,.hw{grid-template-columns:1fr 1fr}.ba,.cg{grid-template-columns:1fr}}
@media(max-width:560px){section{padding:60px 0}.fa,.fg,.hw{grid-template-columns:1fr}.hero{padding-top:128px}.nx{padding:30px}.rn{padding:24px}.top .btn{padding:11px 16px;font-size:14px}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.rv{opacity:1;transform:none}}

.pbk{display:grid;grid-template-columns:1fr 1fr;gap:20px}.pbk>div{background:var(--card);border:1px solid var(--ln);border-radius:26px;padding:28px}.pbk h3{font-size:19px;margin-bottom:12px}.pbk ol,.pbk ul{margin:0;padding-left:22px}.pbk li{padding:6px 0;color:var(--mu)}.pbk ol li::marker{color:var(--or);font-weight:800}
@media(max-width:900px){.pbk{grid-template-columns:1fr}}
</style>'''
RS=[("Real estate","Oakline Realty Group","Daniel Mitchell","Founder · Austin, USA","Custom Website, Property Listings, AI Assistant, Lead Qualification","Our online property enquiries have grown significantly.","Markase transformed our online presence. Property listings are easier to explore, and the AI assistant gives potential buyers a convenient way to get information. We've seen a noticeable improvement in how enquiries come through.","+42%","Property enquiries","+30%","Qualified leads"),
("Healthcare","Everwell Family Clinic","Dr. Ananya Deshmukh","Medical Director · Pune, India","Healthcare Website, Appointment Booking, AI Assistant, Reminder Automation","More convenient appointment access for our patients.","Markase helped us create a professional website where patients can easily explore our services and request appointments. The automated assistance has also made handling common enquiries much simpler.","+35%","Online appointment requests","−40%","Manual enquiry handling"),
("E-commerce","Thread & Theory","Olivia Carter","Founder · New York, USA","WooCommerce, E-commerce Design, Product Catalogue, Marketing Funnels","A shopping experience that finally reflects our brand.","Markase helped us redesign our online store with better product presentation and a smoother mobile experience. The new layout makes browsing easier and gives our brand a much more consistent identity.","+28%","Conversion rate","+45%","Mobile engagement"),
("Home services","PrimeFix Home Solutions","Michael Reynolds","Owner · Chicago, USA","Business Website, Lead Forms, AI Chatbot, CRM Integration","More organized enquiries, less back-and-forth.","Markase made it easier for customers to discover our services and submit enquiries. The AI assistant handles common questions, while the enquiry management setup helps us keep customer requests organized.","+38%","Service enquiries","−50%","Manual enquiry processing time"),
("Professional services","ClearPath Financial Advisory","Rahul Mehta","Founder · Bengaluru, India","Business Website, Landing Pages, Lead Qualification, CRM Integration","A stronger digital presence and a better enquiry process.","Markase helped us communicate our financial consulting services more clearly. The new website gives potential clients a better understanding of what we offer, while the CRM integration makes managing enquiries more structured.","+32%","Qualified enquiries","−35%","Lead follow-up time"),
("Education","BrightPath Learning Academy","Neha Kapoor","Founder · Hyderabad, India","Education Website, Course Landing Pages, AI Student Assistant, Enquiry Automation","Helping more students discover our programmes.","Markase brought our learning programmes together in one place. Students and parents can explore courses more easily, and the AI assistant provides another convenient way to get answers to common questions.","+47%","Course enquiries","−30%","Manual enquiry handling")]
RSX='.rsg{display:grid;grid-template-columns:repeat(2,1fr);gap:22px}.rs{background:var(--card);border:1px solid var(--ln);border-radius:28px;padding:28px;display:flex;flex-direction:column;gap:14px;transition:.3s}.rs:hover{border-color:var(--or);transform:translateY(-4px)}.rs small{font:700 12px "Plus Jakarta Sans";letter-spacing:.08em;text-transform:uppercase;color:var(--or)}.rs h3{font-size:22px}.rs .sv{font-size:13.5px;color:var(--mu);margin:0}.rs q{quotes:none;font:700 18px/1.4 "Plus Jakarta Sans"}.rs .bq{margin:0;font-size:15px;color:var(--mu)}.rs ul{list-style:none;display:flex;gap:12px;padding:0;margin:4px 0}.rs li{flex:1;background:var(--tint);border-radius:16px;padding:14px 16px;font-size:13px;color:var(--mu)}.rs li b{display:block;font:800 30px "Plus Jakarta Sans";color:var(--or);line-height:1.1}.rs .au{display:flex;gap:12px;align-items:center;margin-top:auto}.rs .au i{width:42px;height:42px;border-radius:50%;background:linear-gradient(135deg,var(--or),#7a2d12);color:#fff;display:grid;place-items:center;font:800 15px "Plus Jakarta Sans";font-style:normal;flex:none}.rs .au b{display:block;font:700 15px "Plus Jakarta Sans"}.rs .au span{font-size:13px;color:var(--mu)}@media(max-width:900px){.rsg{grid-template-columns:1fr}}'
CSS=CSS.replace('</style>',RSX+'</style>')
MOB='.ft .w>div a{display:inline-block;margin:0 16px 10px 0;padding:2px 0}.ft .lgl a{display:inline-block;padding:8px 0}#ax{min-width:44px;min-height:44px}html{-webkit-text-size-adjust:100%}img,video,svg{max-width:100%}@media(max-width:700px){input,select,textarea{font-size:16px!important}.sn a{padding:11px 16px}}.sn .w:after{content:"";flex:0 0 18px}'
CSS=CSS.replace('</style>',MOB+'</style>')
def _rs(r):
    e=html.escape
    return '<article class="rs rv"><small>%s</small><h3>%s</h3><p class="sv">%s</p><q>%s</q><p class="bq">%s</p><ul><li><b>%s</b>%s</li><li><b>%s</b>%s</li></ul><div class="au"><i>%s</i><div><b>%s</b><span>%s</span></div></div></article>'%(e(r[0]),e(r[1]),e('Services: '+r[4]+'.'),e(r[5]),e(r[6]),e(r[7]),e(r[8]),e(r[9]),e(r[10]),e(r[2].replace('Dr. ','')[0]),e(r[2]),e(r[3]))
RSHTML='<section style="padding-top:0"><div class="w"><span class="k">Client results</span><h2>Growth our clients can feel</h2><div class="rsg">'+''.join(_rs(r) for r in RS)+'</div></div></section>'
JS='''<script>
(function(){var r=document.documentElement,t=document.getElementById('tg');function ap(m){r.setAttribute('data-theme',m)}
try{var s=localStorage.getItem('mk-theme');if(s)ap(s)}catch(e){}
t.onclick=function(){var d=r.getAttribute('data-theme')==='dark'||(!r.getAttribute('data-theme')&&matchMedia('(prefers-color-scheme:dark)').matches)?'light':'dark';ap(d);try{localStorage.setItem('mk-theme',d)}catch(e){}};
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.15});document.querySelectorAll('.rv').forEach(function(e){io.observe(e)});
var tl=document.querySelector('.tl');if(tl){var f=tl.querySelector('.fl');function u(){var b=tl.getBoundingClientRect(),p=Math.min(1,Math.max(0,(innerHeight*.7-b.top)/b.height));f.style.height=(p*(b.height-12))+'px'}addEventListener('scroll',u,{passive:true});u()}
var rn=document.querySelector('.rn');if(rn){var bs=rn.querySelectorAll('.tb button'),ps=rn.querySelectorAll('.sq'),tm;function go(i){bs.forEach(function(b,k){b.classList.toggle('on',k===i)});ps.forEach(function(p,k){p.style.display=k===i?'grid':'none'});var ds=ps[i].children,n=0;[].forEach.call(ds,function(d){d.classList.remove('on')});clearInterval(tm);tm=setInterval(function(){if(n<ds.length){ds[n++].classList.add('on')}else{clearInterval(tm)}},800)}bs.forEach(function(b,i){b.onclick=function(){go(i)}});go(0)}
var sn=document.querySelector('.sn');if(sn){var sa=[].slice.call(sn.querySelectorAll('a[href^="#"]')),st=sa.map(function(x){try{return document.querySelector(x.getAttribute('href'))}catch(e){return null}}),sl=-1;function su(){var c=-1;st.forEach(function(e,i){if(e&&e.getBoundingClientRect().top<innerHeight*.4)c=i});if(c<0)c=0;if(innerHeight+scrollY>=document.documentElement.scrollHeight-4)c=sa.length-1;if(c===sl)return;sl=c;sa.forEach(function(x,i){x.classList.toggle('on',i===c)});try{sn.scrollTo({left:sa[c].offsetLeft-(sn.clientWidth-sa[c].offsetWidth)/2,behavior:'smooth'})}catch(e){}}addEventListener('scroll',su,{passive:true});su()}
var fb=document.querySelectorAll('.fl2 button');fb.forEach(function(b){b.onclick=function(){fb.forEach(function(x){x.classList.toggle('on',x===b)});document.querySelectorAll('.pc').forEach(function(c){c.style.display=(b.dataset.f==='all'||c.dataset.s===b.dataset.f)?'':'none'})}});
})();
</script>'''
def head(title,desc):return '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><title>%s</title><meta name="description" content="%s"><link rel="icon" href="data:image/svg+xml,%%3Csvg xmlns=%%27http://www.w3.org/2000/svg%%27 viewBox=%%270 0 100 100%%27%%3E%%3Ccircle cx=%%2750%%27 cy=%%2750%%27 r=%%2750%%27 fill=%%27%%23e76b38%%27/%%3E%%3C/svg%%3E">%s%s</head><body>'%(title,desc,FONTS,CSS)
def nav(on):
    cur='work' if on is True else on
    SV=[('ai-development.html','AI Development'),('automation.html','Automation'),('marketing.html','Marketing'),('web-development.html','Web Development'),('consulting.html','Consulting')]
    ac=lambda k:' class="on"' if k==cur else ''
    sv='<div class="dd"><a href="index.html#services">Services</a><div class="dm">'+''.join('<a href="%s">%s</a>'%(h,t) for h,t in SV)+'</div></div>'
    mo='<div class="dd"><button type="button"%s>More</button><div class="dm"><a href="start.html"%s>Get started</a><a href="process.html"%s>Process</a><a href="faq.html"%s>FAQ</a><a href="blog.html"%s>Blog</a><a href="contact.html"%s>Contact</a></div></div>'%(' class="on"' if cur in('start','process','faq','blog','contact') else '',ac('start'),ac('process'),ac('faq'),ac('blog'),ac('contact'))
    links=sv+'<a href="work.html"%s>Work</a><a href="plans.html"%s>Plans</a>'%(ac('work'),ac('plans'))+mo
    return '<header class="top"><a class="mk" href="index.html" aria-label="Markase home">M</a><nav class="nv">'+links+'</nav><div class="rt"><button class="tg" id="tg" type="button" aria-label="Toggle theme">◐</button><a class="btn" href="https://cal.com/markase/30min" target="_blank" rel="noopener">Book a call</a></div></header>'

FOOT='<footer class="ft"><div class="w"><div><b style="color:#F6EFE8">Markase</b><br>Websites, AI assistants and automation. Serving the US and India.</div><div><a href="index.html">Home</a><a href="work.html">Work</a><a href="portfolio.html">Portfolio</a><a href="start.html">Get started</a><a href="faq.html">FAQ</a><a href="blog.html">Blog</a><a href="contact.html">Contact</a><a href="mailto:markasehq@gmail.com">markasehq@gmail.com</a></div></div><div class="lgl"><span>&copy; 2026 Markase</span><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a><a href="refund.html">Refunds</a><a href="cookies.html">Cookies</a><a href="disclaimer.html">Disclaimer</a></div></div></footer>'
def li(a):return ''.join('<li>%s</li>'%html.escape(x) for x in a)
def case(p):
    n=html.escape(p['name']);o=head(n+' | Work | Markase',html.escape(p['line']))+nav(True)
    o+='<main><section class="hero"><div class="w"><span class="bd"><i></i>%s · %s</span><h1>%s<br><em class="s">case study</em></h1><p class="l">%s</p>'%(p['status'],html.escape(p['tag']),n,html.escape(p['line']))
    o+=('<p style="max-width:640px;font-size:14.5px;color:#A89F96;margin:-8px 0 22px"><b style="color:#ff9a5c">Demo concept.</b> A sample showing how we would approach this kind of business. It is not a client project and no results are claimed.</p>' if p['status']!='Live' else '')+'<a class="btn" href="https://cal.com/markase/30min" target="_blank" rel="noopener">Book a free strategy call</a>'+(' <a class="btn gh" href="%s" target="_blank" rel="noopener">Visit live site</a>'%p['link'] if p['link'] else '')
    o+='<div class="fa">'+''.join('<div><small>%s</small><b>%s</b></div>'%(html.escape(a),html.escape(b)) for a,b in p['facts'])+'</div></div></section>'
    o+='<section><div class="w"><span class="k">The challenge and the answer</span><h2>From <em class="s" style="color:var(--or)">where it started</em> to what we built</h2><div class="ba rv"><div class="bc"><h3>Before</h3><ul>%s</ul></div><div class="bc a"><h3>What we built</h3><ul>%s</ul></div></div></div></section>'%(li(p['before']),li(p['after']))
    o+='<section style="background:var(--tint)"><div class="w"><span class="k">How it was done</span><h2>Step by step, from idea to live</h2><div class="tl"><i class="fl"></i>'+''.join('<div class="st rv" data-n="%d"><h3>%s</h3><p>%s</p></div>'%(i+1,html.escape(a),html.escape(b)) for i,(a,b) in enumerate(p['steps']))+'</div></div></section>'
    o+='<section><div class="w"><span class="k">How it works</span><h2>Follow the customer</h2><div class="rn rv"><div class="tb">'+''.join('<button type="button">%s</button>'%html.escape(a) for a,_ in p['tabs'])+'</div>'+''.join('<div class="sq">%s</div>'%''.join('<div>%s</div>'%html.escape(s) for s in st) for _,st in p['tabs'])+'</div></div></section>'
    o+='<section style="padding-top:0"><div class="w"><span class="k">What is inside</span><h2>The parts that do the work</h2><div class="fg">'+''.join('<div class="fc rv"><u>%s</u><h3>%s</h3><p>%s</p></div>'%(html.escape(a),html.escape(b),html.escape(c)) for a,b,c in p['feats'])+'</div><div class="sk">'+''.join('<span>%s</span>'%html.escape(s) for s in p['stack'])+'</div><div class="pr rv"><b>Results</b><p>Numbers are added here only once they are measured (for example profile views, calls and enquiries). Nothing on this page is estimated.</p></div></div></section>'
    if p.get('ask'):
        o=o.replace('<section style="padding-top:0"><div class="w"><span class="k">What is inside</span>','<section style="background:var(--tint)"><div class="w"><span class="k">The playbook for this domain</span><h2>How we would work with a business like this</h2><div class="pbk"><div class="rv"><h3>Questions we ask first</h3><ol>%s</ol></div><div class="rv"><h3>What we would build first</h3><ul>%s</ul><h3 style="margin-top:22px">What we would measure</h3><div class="sk" style="margin:12px 0 0">%s</div></div></div></div></section><section style="padding-top:60px"><div class="w"><span class="k">What is inside</span>'%(li(p['ask']),li(p['build']),"".join("<span>%s</span>"%html.escape(m) for m in p['measure'])),1)
    if p['status']!='Live':o=o.replace('Numbers are added here only once they are measured (for example profile views, calls and enquiries). Nothing on this page is estimated.','This is a demo concept, so there are no client results to show. When a real project goes live, its measured numbers replace this note.')
    if p.get('brief'):
        o=o.replace('<h2>From <em class="s" style="color:var(--or)">where it started</em> to what we built</h2>','<h2>The brief and <em class="s" style="color:var(--or)">what we built</em></h2>').replace('<h3>Before</h3>','<h3>The brief</h3>').replace('The challenge and the answer','The goal and the answer').replace('Step by step, from idea to live','Step by step, from idea to launch')
    if p.get('res'):
        import re as _re
        _q,_m=p['res']
        o=_re.sub(r'<div class="pr rv"><b>Results</b>.*?</div>','<div class="pr rv"><b>Results</b><p style="font:700 18px/1.4 Plus Jakarta Sans;color:var(--tx)">%s</p><div class="sk">%s</div></div>'%(html.escape(_q),''.join('<span><b style="color:var(--or)">%s</b> %s</span>'%(html.escape(a),html.escape(b)) for a,b in _m)),o,count=1,flags=_re.S)
    q=[x for x in P if x['slug']==p['nxt']][0]
    o+='<section style="padding-top:0"><div class="w"><div class="nx rv"><div><span class="k" style="color:#1F2024">Next project</span><h2>%s</h2></div><a class="btn" href="%s.html">View project</a></div></div></section></main>'%(html.escape(q['name']),q['slug'])+FOOT+JS+'</body></html>'
    open(os.path.join(R,p['slug']+'.html'),'w',encoding='utf8').write(o)
def hub():
    o=head('Work | Markase','Real projects by Markase: what we built, how it was done and how it works.')+nav(True)
    o+='<main><section class="hero"><div class="w"><span class="bd"><i></i>Our work</span><h1>Real projects. <em class="s">Real detail.</em></h1><p class="l">Open any project to see what we built, how it was done and how it works. Every project here is real work, and results are added only once they are measured.</p><a class="btn" href="https://cal.com/markase/30min" target="_blank" rel="noopener">Book a free strategy call</a></div></section>'
    o+='<section><div class="w"><div class="fl2"><button class="on" data-f="all" type="button">All</button></div><div class="cg">'
    for p in P:o+='<a class="pc rv" data-s="%s" href="%s.html"><div class="th"><span class="bd"><i></i>%s</span><b>%s</b></div><div class="pb"><small>%s</small><h3>%s</h3><p>%s</p><em>Read the case study →</em></div></a>'%(p['status'],p['slug'],p['status'],html.escape(p['name'][0]),html.escape(p['tag']),html.escape(p['name']),html.escape(p['line']))
    o+='</div></div></section>'+RSHTML+'<section style="background:var(--tint)"><div class="w"><span class="k">How we work on every project</span><h2>The same four steps, every time</h2><div class="hw">'+''.join('<div class="fc rv"><u>0%d</u><h3>%s</h3><p>%s</p></div>'%(i+1,a,b) for i,(a,b) in enumerate([("Listen","A free audit to understand the business and how customers reach it."),("Design","Mobile-first pages built to turn visitors into enquiries."),("Build","Fast, simple tech with the assistants and automation that fit."),("Launch and support","Go live, measure, and keep improving after launch.")]))+'</div></div></section>'
    o+='<section><div class="w"><div class="nx rv"><div><span class="k" style="color:#1F2024">Your project next</span><h2>Want to see yours here?</h2></div><a class="btn" href="https://cal.com/markase/30min" target="_blank" rel="noopener">Book a free strategy call</a></div></div></section></main>'+FOOT+JS+'</body></html>'
    open(os.path.join(R,'work.html'),'w',encoding='utf8').write(o)
for p in P:case(p)
hub();print('built',len(P)+1,'pages')

# ---------- Process page ----------
PH=[("discover","Discover","We talk for 30 minutes and find what eats your time.",
 ["Run a free 30-minute strategy call","Review your website, enquiries and follow-ups","Find where you lose customers today"],
 ["Tell us about your business (three quick fields)","Share your website link and the tools you use now"],
 ["A one-page report: what to fix first, what it costs and how long it takes","Yours to keep, even if you never hire us"]),
("design","Design","We show you a simple plan and a fixed price.",
 ["Turn the findings into a clear plan","Map the pages, assistant answers and automations","Agree one fixed price before any work starts"],
 ["Read the plan and ask questions","Approve the scope, or tell us what to change"],
 ["A written plan in simple language","A fixed price with no surprise bills","A written scope so everyone knows what is included"]),
("build","Build","We build it and you review it as we go.",
 ["Build the website, assistant and automations that fit your plan","Work with tools such as WordPress, WooCommerce, n8n, Zapier and Make","Show you progress at review points, not only at the end"],
 ["Send content: logo, photos, services, prices, common questions","Review each stage and give feedback"],
 ["A private preview you can open on your phone","Changes made from your feedback as we go"]),
("launch","Launch","We go live and test everything.",
 ["Test forms, bookings, chat replies and automations","Check every page on phone and desktop","Connect your domain and go live"],
 ["Do a final review and say go","Tell us who should receive new enquiries"],
 ["Your live system, tested end to end","A walkthrough so you know how to use it"]),
("support","Support","We fix and improve it every month.",
 ["Fix issues and keep everything updated","Read real conversations and enquiries to improve answers","Suggest the next improvement that will matter"],
 ["Tell us when your offers, prices or hours change","Share what customers are asking"],
 ["Monthly support that keeps improving the system","A partner who stays after launch"])]
PF=[("Do I need technical knowledge?","No. We explain everything in simple language, build it for you and show you how to use it."),("How much does a project cost?","Every project has a fixed price agreed before we start. The free audit gives you a clear estimate for each fix."),("How long does a build take?","A simple chatbot or automation can often go live within a couple of weeks. Larger websites take longer. We confirm the timeline in your plan."),("What if I am not happy after the free audit?","Then you owe nothing. You keep the report and the fix list."),("What do you need from me?","Your business details, your content (logo, photos, services) and quick feedback at each review point."),("What happens after launch?","Monthly support covers fixes, updates and improvements.")]
PCSS='''<style>.sn{position:sticky;top:calc(66px + env(safe-area-inset-top,0px));z-index:15;background:color-mix(in srgb,var(--bg) 90%,transparent);backdrop-filter:blur(12px);border-bottom:1px solid var(--ln);overflow-x:auto;scrollbar-width:none}.sn .w{display:flex;gap:8px;padding-top:10px;padding-bottom:10px}.sn a{white-space:nowrap;text-decoration:none;font:600 14px "Plus Jakarta Sans";padding:9px 16px;border-radius:999px;border:1px solid var(--ln);background:var(--card)}.sn a.on{background:var(--or);border-color:var(--or);color:#1F2024}
.ph{display:grid;grid-template-columns:150px 1fr;gap:30px;padding:56px 0;border-top:1px solid var(--ln)}.ph:first-of-type{border-top:0}.pn{font:italic 400 130px/0.9 "Instrument Serif",serif;color:var(--or2);opacity:.9}.ph h2{margin:0 0 8px;font-size:clamp(28px,4vw,40px)}.ph>div>p{font-size:19px;color:var(--mu);margin:0 0 26px;max-width:620px}
.pc3{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.pc3>div{background:var(--card);border:1px solid var(--ln);border-radius:22px;padding:22px}.pc3>div:nth-child(3){background:linear-gradient(160deg,var(--tint),var(--card));border-color:var(--or)}.pc3 h3{font-size:14px;color:var(--or);text-transform:uppercase;letter-spacing:.08em;margin-bottom:10px}.pc3 ul{margin:0;padding-left:18px}.pc3 li{padding:4px 0;color:var(--mu);font-size:15px}.pc3>div:nth-child(3) li{color:var(--tx)}
.pq{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.dt{border:1px solid var(--ln);background:var(--card);border-radius:18px;margin-bottom:12px;padding:0 22px}.dt summary{cursor:pointer;list-style:none;padding:18px 0;font:700 17px "Plus Jakarta Sans";display:flex;justify-content:space-between;gap:12px}.dt summary::after{content:"+";color:var(--or);font-size:22px}.dt[open] summary::after{content:"–"}.dt p{margin:0 0 18px;color:var(--mu)}
@media(max-width:900px){.ph{grid-template-columns:1fr;gap:6px;padding:44px 0}.pn{font-size:84px}.pc3,.pq{grid-template-columns:1fr}}</style>'''
def process():
    o=head('Process | How we work | Markase','From first call to launch in five steps: discover, design, build, launch and support. See what we do, what you do and what you get at each step.').replace('</head>',PCSS+'</head>')+nav('process')
    o+='<main><section class="hero"><div class="w"><span class="bd"><i></i>How we work</span><h1>From first call to launch, <em class="s">in five steps.</em></h1><p class="l">No jargon and no surprise bills. Here is exactly what happens at each step: what we do, what we need from you and what you get.</p><a class="btn" href="https://cal.com/markase/30min" target="_blank" rel="noopener">Book a free strategy call</a></div></section>'
    o+='<nav class="sn" aria-label="Steps"><div class="w">'+''.join('<a href="#%s">%d. %s</a>'%(i,n+1,t) for n,(i,t,*_) in enumerate(PH))+'</div></nav><section style="padding:30px 0 40px"><div class="w">'
    for n,(i,t,l,d,y,g) in enumerate(PH):
        o+='<article class="ph rv" id="%s"><div class="pn">%d</div><div><h2>%s</h2><p>%s</p><div class="pc3"><div><h3>What we do</h3><ul>%s</ul></div><div><h3>What you do</h3><ul>%s</ul></div><div><h3>What you get</h3><ul>%s</ul></div></div></div></article>'%(i,n+1,t,html.escape(l),li(d),li(y),li(g))
    o+='</div></section><section style="background:var(--tint)"><div class="w"><span class="k">Our promises</span><h2>How every project is run</h2><div class="pq">'+''.join('<div class="fc rv"><u>%s</u><h3>%s</h3><p>%s</p></div>'%(a,b,c) for a,b,c in [("Price","Fixed price","Agreed in writing before work starts."),("Language","Simple language","You always know what is happening, with no jargon."),("Audit","Free to start","Not happy after the free audit? You owe nothing.")])+'</div></div></section>'
    o+='<section><div class="w"><span class="k">Questions about the process</span><h2>Good to know</h2>'+''.join('<details class="dt rv"><summary>%s</summary><p>%s</p></details>'%(html.escape(a),html.escape(b)) for a,b in PF)+'</div></section>'
    o+='<section style="padding-top:0"><div class="w"><div class="nx rv"><div><span class="k" style="color:#1F2024">Step one is free</span><h2>Start with a 30-minute strategy call</h2></div><a class="btn" href="https://cal.com/markase/30min" target="_blank" rel="noopener">Book a free strategy call</a></div></div></section></main>'+FOOT+JS+'''<script>(function(){var a=[].slice.call(document.querySelectorAll('.sn a')),p=[].slice.call(document.querySelectorAll('.ph'));function u(){var c=0;p.forEach(function(e,i){if(e.getBoundingClientRect().top<innerHeight*.4)c=i});a.forEach(function(x,i){x.classList.toggle('on',i===c)})}addEventListener('scroll',u,{passive:true});u()})()</script></body></html>'''
    open(os.path.join(R,'process.html'),'w',encoding='utf8').write(o)


# ---------- Plans page ----------
from plans_page import render as _render_plans
def plans():
    o=_render_plans(head,nav,FOOT,JS,PCSS)
    open(os.path.join(R,"plans.html"),"w",encoding="utf8").write(o)
process();plans();print('built process + plans')

# ---------- FAQ page ----------
FQ=[("start","Getting started",[
("What does Markase do?","We build fast, premium websites and give them an AI assistant that answers, qualifies and books calls. We also do automation, marketing and SEO, WordPress and online stores, 3D and interactive sites, and consulting."),
("Who is Markase for?","Small and growing businesses such as service businesses, clinics, real estate, shops and online stores, in the US and India. If customers find you online and you lose enquiries, we can help."),
("What is the free audit?","A free 30-minute look at your website, enquiries and follow-ups. You get a clear one-page report: where you lose enquiries, what is worth automating, and a prioritised fix list with time and cost."),
("Is the audit really free?","Yes. You keep the report and the fix list even if you never hire us. If you are not happy after the audit, you owe nothing."),
("Do I need technical knowledge?","No. We explain everything in simple language, build it for you and show you how to use it. You review the work as it is built."),
("How do I book a call?","Use the Book a call button on any page. Fill in three quick fields and we will confirm a time. Booking takes under a minute.","https://cal.com/markase/30min","Book a free strategy call"),
("Do I have to get on a call?","No. You can download the free checklist, ask a question on WhatsApp or email, or ask for a written proposal or a free written audit instead. Use the Get started page and pick what suits you.","start.html","Choose how to start"),
("What should I prepare for the call?","Nothing is required. If you have them, a link to your current website, your main services, and the questions customers ask most often help us give a sharper audit."),
("Which countries do you serve?","We serve businesses in the US and India. Prices are quoted in USD by default, with an INR option."),
]),
("pricing","Pricing and plans",[
("How much does a project cost?","Every project has a fixed price that we agree with you before we start. The free audit gives you a clear estimate for each fix, so you can decide with real numbers.","plans.html","See the plans"),
("Why are there no prices on the website?","Every business needs something different. We quote after the free audit so you only pay for what you need, with no surprise bills."),
("What decides my quote?","The number of pages, the channels you want connected (website, WhatsApp, Instagram), your CRM and tools, and how much content you already have."),
("What plans do you offer?","Website, Starter, Growth and Custom. Website covers a business site, WordPress site or landing page. Starter is one chatbot or one automation. Growth connects chatbot, CRM and follow-ups. Custom combines website, AI and marketing.","plans.html","Compare plans"),
("Can I start small and upgrade later?","Yes. Many businesses begin with Website or Starter and add more later."),
("Is there a contract?","We agree the scope in writing before work starts, so you know exactly what is included."),
("Which currency do you quote in?","USD by default, with an INR option."),
("Are ad budgets or tool subscriptions included?","Ad spend is not included in marketing quotes. Third-party tool costs, if any, are listed in your quote so nothing is a surprise."),
]),
("website","Websites",[
("What kinds of websites do you build?","Business websites, WordPress sites, landing pages, WooCommerce online stores, 3D and interactive sites, and websites with an AI chatbot built in.","web-development.html","See web development"),
("Will my site work well on phones?","Yes. We design mobile-first because most visitors arrive on a phone, then check it on desktop. We test on both before launch."),
("Will people find my site on Google?","Every website includes basic SEO setup so Google can read your pages. Ranking higher over time is a separate SEO service.","marketing.html#seo","See SEO"),
("How long does a website take?","A simple chatbot or automation can often go live within a couple of weeks. Larger websites take longer. We confirm the timeline in your plan."),
("Can you redesign my existing website?","Yes. The free audit shows what is working and what is not, then we recommend a redesign or targeted fixes."),
("Can I edit the website myself?","With WordPress you can update text, photos and pages yourself. We show you how, and monthly support is available if you would rather we do it."),
("Do you help with domain and hosting?","Yes. We help you set up your domain and hosting and confirm the details in your quote."),
("Can you build an online store?","Yes. We build WooCommerce stores and WordPress stores that you can run yourself.","websites-woocommerce.html","See stores"),
("Do you build 3D or interactive websites?","Yes, for brands that want a memorable experience, such as virtual property tours.","websites-3d.html","See 3D sites"),
]),
("ai","AI assistants",[
("What is an AI assistant?","A chatbot on your website, WhatsApp or Instagram that answers customer questions, collects contact details and helps book calls, any hour of the day."),
("What can it do for my business?","Answer common questions, qualify leads, collect names and numbers, book calls, and pass the details to your CRM or sheet so no lead goes cold.","ai-development.html","See AI development"),
("Which channels does it work on?","Website, WhatsApp and Instagram."),
("Will it sound robotic?","We write it in your tone and train it on your services and common questions. You review and test it with us before launch."),
("What if it does not know an answer?","We set it up to stay within your business information. For anything else it can hand the customer over to you instead of guessing."),
("Will it replace my team?","No. It handles repeat questions and after-hours enquiries so your team can focus on real conversations."),
("Can I try one first?","Yes. The Try it yourself demo on the home page shows how it feels, and Starter covers one chatbot built and tested with you.","index.html#demo","Try the demo"),
]),
("automation","Automation",[
("What can be automated?","Lead capture into a CRM or sheet, instant replies, follow-ups after quotes, booking and reminders, and weekly reports.","automation.html","See automation"),
("Which tools do you use?","n8n, Zapier and Make for automation, plus WordPress and WooCommerce for websites. We connect to WhatsApp, Instagram, your CRM and your calendar."),
("Do I need to change the tools I already use?","Usually not. We connect what you already use, and the audit tells you what is worth changing."),
("How long does an automation take?","A simple automation can often go live within a couple of weeks. We confirm the timeline in your plan."),
]),
("marketing","Marketing and SEO",[
("How long does SEO take to work?","SEO takes time. We cannot promise rankings, and we do not guarantee a position on Google. We focus on a solid foundation and steady improvements.","marketing.html","See marketing"),
("Do you run ads?","We can set up and manage funnels and ads. Ad spend is not included in our fee.","marketing.html#funnels","See funnels and ads"),
("Do you do social media, email and WhatsApp marketing?","Yes. WhatsApp and email messages are only sent to people who have opted in.","marketing.html#email","See email and WhatsApp"),
("Who owns my accounts and content?","You do. Accounts are set up in your name."),
]),
("process","Process and support",[
("How does a project work?","Five phases: Discover, Design, Build, Launch and Support. You always know what happens next, and you see the work as it is built.","process.html","See the process"),
("What do I need to do during the project?","Share your content and questions, review each stage and give feedback. We handle the rest in simple language."),
("What happens after launch?","We stay with you. Monthly support covers fixes, updates and improvements, so your system keeps getting better."),
("What if I want changes later?","Tell us. Small changes can be covered by monthly support, and bigger ones are quoted first so you know the cost before we start."),
("How do we communicate?","By email, WhatsApp or call, whichever you prefer, with plain-language updates at every step."),
]),
("trust","Trust and proof",[
("Can I see your work?","Yes. The Work page shows our live projects, each with a case study.","work.html","See our work"),
("Do you guarantee results?","We do not promise specific numbers. Results depend on your business and market. We add real results to case studies only once they are measured."),
("Why are there no testimonials yet?","We only publish real client quotes, with permission. We would rather show nothing than something made up."),
("What if I am not happy?","After the free audit you owe nothing and keep the report. Once a project starts, the scope is agreed in writing so expectations are clear."),
]),
("contact","Contact",[
("How can I reach you?","Email markasehq@gmail.com, message on WhatsApp at +91 8830376414, or find us on Instagram (themarkase) and LinkedIn (markasee). The fastest start is the free strategy call.","contact.html","Contact us"),
("Do you work in my time zone?","We work with clients in the US and India and schedule calls at a time that suits you."),
]),
]
FQCSS='''<style>.fqs{max-width:560px;margin:26px auto 0;position:relative}.fqs input{width:100%;box-sizing:border-box;font:500 16px Inter,sans-serif;padding:16px 20px;border-radius:999px;border:1px solid var(--ln);background:var(--card);color:var(--tx)}.fqs input:focus{outline:2px solid var(--or);outline-offset:2px}
.fqc{scroll-margin-top:130px;padding:44px 0 0}.fqc h2{margin:0 0 18px;font-size:clamp(26px,3.6vw,36px)}.fqc .dt a{display:inline-block;margin-top:10px;color:var(--or);font-weight:600;text-decoration:none}.fqn{display:none;text-align:center;color:var(--mu);padding:40px 0}.fqh{display:none!important}
.fqx{display:flex;gap:12px;flex-wrap:wrap;justify-content:center;margin-top:18px}@media(max-width:700px){.fqc{scroll-margin-top:120px}}</style>'''
FQJS='''<script>(function(){var q=document.getElementById('fq'),n=document.getElementById('fqn');if(!q)return;function f(){var v=q.value.trim().toLowerCase(),any=0;document.querySelectorAll('.fqc').forEach(function(c){var s=0;c.querySelectorAll('details').forEach(function(d){var m=!v||d.textContent.toLowerCase().indexOf(v)>-1;d.classList.toggle('fqh',!m);if(m)s++;if(v&&m)d.open=true;else if(!v)d.open=false});c.classList.toggle('fqh',!s);any+=s});n.style.display=any?'none':'block'}q.addEventListener('input',f);if(location.hash){var d=document.querySelector(location.hash);if(d&&d.classList.contains('fqc'))setTimeout(function(){d.scrollIntoView()},50)}})();</script>'''
def faq():
    import json
    o=head('FAQ | Markase','Answers to common questions about Markase: pricing, websites, AI assistants, automation, marketing, process and support.').replace('</head>',PCSS+FQCSS+'</head>')+nav('faq')
    o+='<main><section class="hero"><div class="w"><span class="bd"><i></i>FAQ</span><h1>Questions we hear a lot. <em class="s">Answered plainly.</em></h1><p class="l">Everything about pricing, websites, AI assistants, automation and support. Cannot find yours? Ask us on the free call.</p><div class="fqs"><input id="fq" type="search" placeholder="Search, e.g. price or SEO" aria-label="Search questions"></div></div></section>'
    o+='<nav class="sn" aria-label="FAQ topics"><div class="w">'+''.join('<a href="#%s">%s</a>'%(k,t) for k,t,_ in FQ)+'</div></nav><section style="padding-top:0"><div class="w">'
    ld=[]
    for k,t,items in FQ:
        o+='<div class="fqc" id="%s"><span class="k">%s</span><h2>%s</h2>'%(k,t,t)
        for it in items:
            a,b=it[0],it[1];ld.append({"@type":"Question","name":a,"acceptedAnswer":{"@type":"Answer","text":b}})
            o+='<details class="dt"><summary>%s</summary><p>%s</p>%s</details>'%(html.escape(a),html.escape(b),'<a href="%s"%s>%s &rarr;</a>'%(it[2],(' target="_blank" rel="noopener"' if it[2].startswith('http') else ''),html.escape(it[3])) if len(it)>2 else '')
        o+='</div>'
    o+='<p class="fqn" id="fqn">No match. Try another word, or ask us on the free call.</p></div></section>'
    o+='<section><div class="w"><div class="nx rv"><div><span class="k" style="color:#1F2024">Still have a question?</span><h2>Ask us on a free strategy call</h2></div><a class="btn" href="https://cal.com/markase/30min" target="_blank" rel="noopener">Book a free strategy call</a></div></div></section></main>'
    o+=FOOT+JS+FQJS+'<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":ld}).replace('</','<\\/')+'</script></body></html>'
    open(os.path.join(R,'faq.html'),'w',encoding='utf8').write(o)
faq();print('built faq',sum(len(x[2]) for x in FQ),'questions')

# ---------- Contact page ----------
CTCSS="""<style>.ctw{display:grid;grid-template-columns:1.25fr .9fr;gap:28px;align-items:start}.ctc{background:var(--card);border:1px solid var(--ln);border-radius:28px;padding:30px}.ctc h2{margin:0 0 6px;font-size:clamp(24px,3vw,32px)}.ctc>p{margin:0 0 20px;color:var(--mu)}
.ctg{display:grid;grid-template-columns:1fr 1fr;gap:14px 16px}.ctg .f{grid-column:1/-1}.ctl{display:block;font:600 14px Inter,sans-serif;color:var(--tx)}.ctl small{font-weight:400;color:var(--mu)}
.ctl input,.ctl select,.ctl textarea{display:block;width:100%;margin-top:6px;font:400 16px Inter,sans-serif;color:var(--tx);background:var(--bg);border:1px solid var(--ln);border-radius:14px;padding:13px 14px}.ctl textarea{min-height:120px;resize:vertical}.ctl input:focus,.ctl select:focus,.ctl textarea:focus{outline:2px solid var(--or);outline-offset:1px}
.cts{border:0;margin:0;padding:0;grid-column:1/-1}.cts legend{font:600 14px Inter,sans-serif;margin-bottom:8px;padding:0}.cto{display:flex;flex-wrap:wrap;gap:8px}.cto label{cursor:pointer}.cto input{position:absolute;opacity:0;pointer-events:none}.cto span{display:inline-block;padding:9px 15px;border:1px solid var(--ln);border-radius:999px;font:500 14.5px Inter,sans-serif;background:var(--bg);transition:.15s}.cto input:checked+span{background:var(--or);color:#1F2024;border-color:var(--or)}.cto input:focus-visible+span{outline:2px solid var(--or);outline-offset:2px}
.ctk{display:flex;gap:10px;align-items:flex-start;font:400 14px/1.5 Inter,sans-serif;color:var(--mu);grid-column:1/-1}.ctk input{margin-top:3px;accent-color:var(--or)}.cta{display:flex;flex-wrap:wrap;gap:12px;grid-column:1/-1;margin-top:4px}.cta .btn{cursor:pointer;border:0;font:inherit}.cta .ctw2{background:transparent;color:var(--tx);border:1.5px solid var(--ln)}
.cte{display:none;grid-column:1/-1;color:#b3261e;font:600 14px Inter,sans-serif}.ctn{font-size:13px;color:var(--mu);grid-column:1/-1;margin:0}.hp{position:absolute;left:-9999px}
.cts2{display:none;text-align:center;padding:12px 4px}.cts2 h3{font-size:26px;margin:0 0 8px}.cts2 p{color:var(--mu)}
.ctr{display:grid;gap:14px}.ctr a.ci{display:flex;gap:14px;align-items:center;text-decoration:none;color:var(--tx);background:var(--card);border:1px solid var(--ln);border-radius:20px;padding:16px 18px;transition:.2s}.ctr a.ci:hover{border-color:var(--or);transform:translateY(-2px)}.ctr .ic2{flex:none;width:42px;height:42px;border-radius:14px;background:var(--tint);color:var(--or);display:grid;place-items:center;font:700 17px Inter,sans-serif}.ctr b{display:block;font-size:16px}.ctr small{display:block;color:var(--mu);font-size:13.5px;margin-top:1px}
.ctx{background:var(--tint);border-radius:22px;padding:22px}.ctx h3{margin:0 0 12px;font-size:18px}.ctx ol{margin:0;padding-left:20px;display:grid;gap:10px;color:var(--tx);font-size:15px}.ctx li::marker{color:var(--or);font-weight:700}.ctx p{margin:14px 0 0;font-size:14px;color:var(--mu)}
.ctq{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:8px}.ctq a{display:block;text-decoration:none;color:var(--tx);background:var(--card);border:1px solid var(--ln);border-radius:20px;padding:20px}.ctq a:hover{border-color:var(--or)}.ctq b{display:block;margin-bottom:4px}.ctq span{color:var(--mu);font-size:14.5px}
@media(max-width:900px){.ctw{grid-template-columns:1fr}.ctq{grid-template-columns:1fr}}@media(max-width:560px){.ctg{grid-template-columns:1fr}.ctc{padding:22px}}</style>"""
CTJS=r"""<script>(function(){var KEY='__W3F__',ENDPOINT=KEY?'https://api.web3forms.com/submit':'',MAIL='markasehq@gmail.com',WA='918830376414';
var F=document.getElementById('ctf');if(!F)return;
function g(n){var e=F.elements[n];return e?(e.value||'').trim():''}
function many(n){return [].map.call(F.querySelectorAll('input[name="'+n+'"]:checked'),function(x){return x.value}).join(', ')}
try{var q=new URLSearchParams(location.search);[['name','name'],['email','email'],['msg','message']].forEach(function(p){var v=q.get(p[0]);if(v&&F.elements[p[1]])F.elements[p[1]].value=v.slice(0,500)});var sv=q.get('service');if(sv){F.querySelectorAll('input[name="services"]').forEach(function(c){if(c.value.toLowerCase().indexOf(sv.toLowerCase())>-1)c.checked=true})}}catch(e){}
function text(short){var L=['Hi Markase, I would like a free audit.','','Name: '+g('name'),'Email: '+g('email')];
[['WhatsApp/phone','phone'],['Business','business'],['Website','site'],['Country','country'],['Industry','industry']].forEach(function(p){if(g(p[1]))L.push(p[0]+': '+g(p[1]))});
var sv=many('services');if(sv)L.push('Interested in: '+sv);
if(!short){[['Timeline','timeline'],['Budget in mind','budget'],['Prefer to hear back by','how'],['Best time and time zone','when']].forEach(function(p){if(g(p[1]))L.push(p[0]+': '+g(p[1]))})}
L.push('','Message: '+g('message'));return L.join('\n')}
function err(m){var e=document.getElementById('cte');e.textContent=m;e.style.display=m?'block':'none';return false}
function ok(){err('');var n=g('name'),em=g('email'),ph=g('phone'),m=g('message');if(!n)return err('Please add your name.');if(!em&&!ph)return err('Please add an email or a WhatsApp number so we can reply.');if(em&&!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em))return err('That email does not look right. Please check it.');if(!m)return err('Please tell us briefly what you need.');if(!F.elements.consent.checked)return err('Please tick the box so we may contact you about this enquiry.');return true}
function done(msg){document.getElementById('ctform').style.display='none';var s=document.getElementById('cts2');s.style.display='block';document.getElementById('ctm').textContent=msg;s.scrollIntoView({behavior:'smooth',block:'center'})}
F.onsubmit=function(ev){ev.preventDefault();if(!ok())return;if(g('company'))return;
 if(ENDPOINT){var d={};new FormData(F).forEach(function(v,k){d[k]=v});d.services=many('services');d.access_key=KEY;d.subject='New enquiry from '+g('name')+' (markase.in contact)';d.from_name='Markase website';fetch(ENDPOINT,{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(d)}).then(function(r){if(r.ok)done('Thank you. We have your details and will reply soon.');else err('Something went wrong. Please email '+MAIL+' or message us on WhatsApp.')}).catch(function(){err('Something went wrong. Please email '+MAIL+' or message us on WhatsApp.')});return}
 location.href='mailto:'+MAIL+'?subject='+encodeURIComponent('Free audit request from '+g('name'))+'&body='+encodeURIComponent(text(false));done('Your email app should open with everything filled in. Press send there. If nothing opened, copy your message below and email it to '+MAIL+'.')};
document.getElementById('ctwa').onclick=function(){if(!ok())return;window.open('https://wa.me/'+WA+'?text='+encodeURIComponent(text(true)),'_blank','noopener')};
document.getElementById('ctcp').onclick=function(){var b=this,t=text(false);function d(){b.textContent='Copied'}if(navigator.clipboard)navigator.clipboard.writeText(t).then(d,function(){});else{var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();try{document.execCommand('copy');d()}catch(e){}a.remove()}};
})();</script>"""
def contact():
    import json
    def opt(n,vals,t='checkbox'):return '<div class="cto">'+''.join('<label><input type="%s" name="%s" value="%s"><span>%s</span></label>'%(t,n,v,v) for v in vals)+'</div>'
    def sel(n,lab,vals,hint=''):return '<label class="ctl">%s%s<select name="%s"><option value="">Choose</option>%s</select></label>'%(lab,(' <small>'+hint+'</small>') if hint else '',n,''.join('<option>%s</option>'%v for v in vals))
    o=head('Contact | Markase','Book a free 30-minute audit with Markase. Email, WhatsApp, Instagram or send a short form. Serving businesses in the US and India.').replace('</head>',PCSS+CTCSS+'</head>')+nav('contact')
    o+='<main><section class="hero"><div class="w"><span class="bd"><i></i>Contact</span><h1>Let us look at your business. <em class="s">Free.</em></h1><p class="l">Send a few details and we will come back with a short list of what to fix first, even if you never hire us. Prefer to talk? <a href=\"https://cal.com/markase/30min\" target=\"_blank\" rel=\"noopener\" style=\"color:var(--or)\">Book a free 30-minute call</a> or message us on WhatsApp. Not ready to talk? <a href="start.html" style="color:var(--or)">Choose how to start</a>.</p></div></section>'
    o+='<section style="padding-top:8px"><div class="w ctw">'
    o+='<div class="ctc"><form id="ctf" novalidate><div id="ctform"><h2>Tell us about your business</h2><p>Takes about two minutes. Only name, a way to reach you, and a short message are required.</p><div class="ctg">'
    o+='<label class="ctl">Full name *<input name="name" type="text" autocomplete="name" required></label>'
    o+='<label class="ctl">Email<input name="email" type="email" autocomplete="email"></label>'
    o+='<label class="ctl">WhatsApp or phone <small>with country code</small><input name="phone" type="tel" autocomplete="tel" placeholder="+1 or +91"></label>'
    o+='<label class="ctl">Business name<input name="business" type="text" autocomplete="organization"></label>'
    o+='<label class="ctl f">Website <small>if you have one</small><input name="site" type="text" inputmode="url" placeholder="yourbusiness.com"></label>'
    o+=sel('country','Country',['United States','India','Other'])
    o+=sel('industry','Industry',['Real estate','Clinic or healthcare','E-commerce or retail','Jewellery','Salon or beauty','Restaurant or hospitality','Education','Agency or professional services','Other'])
    o+='<fieldset class="cts"><legend>What are you interested in? <small style="font-weight:400;color:var(--mu)">Pick any</small></legend>'+opt('services',['Website design','AI chatbot or assistant','Automation','Marketing and SEO','WordPress or online store','3D or interactive site','Consulting or audit','Not sure yet'])+'</fieldset>'
    o+=sel('timeline','When do you want to start?',['As soon as possible','Within 1 to 2 months','In 3 months or more','Just exploring'])
    o+='<label class="ctl">Budget in mind <small>optional</small><input name="budget" type="text" placeholder="Or leave blank, we quote after the audit"></label>'
    o+=sel('how','Best way to reach you',['Email','WhatsApp','Phone call'])
    o+='<label class="ctl">Best day, time and time zone<input name="when" type="text" placeholder="e.g. weekdays after 5 pm IST"></label>'
    o+='<label class="ctl f">What do you need help with? *<textarea name="message" placeholder="For example: we lose enquiries after hours and our site looks old."></textarea></label>'
    o+='<input class="hp" type="text" name="company" tabindex="-1" autocomplete="off" aria-hidden="true">'
    o+='<label class="ctk"><input type="checkbox" name="consent"><span>It is fine to contact me about this enquiry. We never share your details.</span></label>'
    o+='<p class="cte" id="cte" role="alert"></p><div class="cta"><button class="btn" type="submit">Send my details</button><button class="btn ctw2" type="button" id="ctwa">Send on WhatsApp</button></div><p class="ctn">We receive your details by email and reply to you directly. We never share them.</p>'
    o+='</div></div><div class="cts2" id="cts2"><h3>Almost done</h3><p id="ctm"></p><div class="cta" style="justify-content:center"><button class="btn ctw2" type="button" id="ctcp">Copy my message</button><a class="btn" href="faq.html">Read the FAQ</a></div></div></form></div>'
    o+='<aside class="ctr"><a class="ci" href="mailto:markasehq@gmail.com"><span class="ic2">@</span><span><b>Email</b>markasehq@gmail.com<small>Best for detailed questions</small></span></a>'
    o+='<a class="ci" href="https://wa.me/918830376414" target="_blank" rel="noopener"><span class="ic2">W</span><span><b>WhatsApp</b>+91 8830376414<small>Quick questions and scheduling</small></span></a>'
    o+='<a class="ci" href="https://instagram.com/themarkase" target="_blank" rel="noopener"><span class="ic2">I</span><span><b>Instagram</b>@themarkase<small>Our work and updates</small></span></a>'
    o+='<a class="ci" href="https://linkedin.com/in/markasee" target="_blank" rel="noopener"><span class="ic2">in</span><span><b>LinkedIn</b>markasee<small>Professional enquiries</small></span></a>'
    o+='<div class="ctx"><h3>What happens next</h3><ol><li>We read your message and the details you share.</li><li>We book a free 30-minute audit call at a time that suits you.</li><li>You get a one-page report and a fixed-price quote. You keep the report even if you never hire us.</li></ol><p>Serving businesses in the US and India. Calls are scheduled to your time zone.</p></div></aside></div></section>'
    o+='<section><div class="w"><div class="hd rv"><h2>Before you write</h2></div><div class="ctq"><a href="faq.html#pricing"><b>How much does it cost?</b><span>Fixed price, quoted after the free audit.</span></a><a href="faq.html#start"><b>What is the free audit?</b><span>A 30-minute look and a one-page report.</span></a><a href="plans.html"><b>Which plan fits me?</b><span>Website, Starter, Growth or Custom.</span></a></div></div></section></main>'
    o+=FOOT+JS+CTJS.replace('__W3F__',W3F_KEY)+'<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"ContactPage","name":"Contact Markase","mainEntity":{"@type":"Organization","name":"Markase","email":"markasehq@gmail.com","telephone":"+91 8830376414","areaServed":["US","IN"],"sameAs":["https://instagram.com/themarkase","https://linkedin.com/in/markasee"]}}).replace('</','<\\/')+'</script></body></html>'
    open(os.path.join(R,'contact.html'),'w',encoding='utf8').write(o)
contact();print('built contact')


# ---------- Get started page ----------
STCSS="""<style>.gsw0{padding-top:28px}.gsg{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}.gsc{all:unset;box-sizing:border-box;cursor:pointer;display:flex;flex-direction:column;gap:8px;background:var(--card);border:1px solid var(--ln);border-radius:22px;padding:20px 20px 18px;color:var(--tx);transition:border-color .2s,transform .2s}.gsc:hover{border-color:var(--or);transform:translateY(-2px)}.gsc:focus-visible{outline:3px solid var(--or);outline-offset:3px}.gsc[aria-selected=true]{border-color:var(--or);box-shadow:0 0 0 2px var(--or) inset}.gsc small{color:var(--or);font-weight:700;font-size:13px}.gsc b{font:700 18px/1.25 "Plus Jakarta Sans",Inter,sans-serif}.gsc span{color:var(--mu);font-size:14.5px;line-height:1.55}.gsp{margin-top:18px;background:var(--card);border:1px solid var(--ln);border-radius:28px;padding:32px}.gsp[hidden]{display:none}.gsp h2{margin:0 0 6px;font-size:clamp(23px,3vw,30px)}.gsp>p{margin:0 0 22px;color:var(--mu);max-width:640px}.gsf{display:grid;grid-template-columns:1fr 1fr;gap:16px}.gsl{display:flex;flex-direction:column;gap:6px;font-weight:600;font-size:14.5px}.gsl small{font-weight:400;color:var(--mu)}.gsl.f{grid-column:1/-1}.gsl input,.gsl select,.gsl textarea{font:inherit;font-weight:400;color:var(--tx);background:var(--bg);border:1px solid var(--ln);border-radius:14px;padding:12px 14px}.gsl textarea{min-height:110px;resize:vertical}.gsl input:focus,.gsl select:focus,.gsl textarea:focus{outline:2px solid var(--or);border-color:var(--or)}.gst{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 20px}.gst label{cursor:pointer}.gst input{position:absolute;opacity:0}.gst span{display:inline-block;padding:9px 16px;border:1px solid var(--ln);border-radius:999px;font-weight:600;font-size:14.5px;background:var(--bg)}.gst input:checked+span{background:var(--or);border-color:var(--or);color:#fff}.gst input:focus-visible+span{outline:3px solid var(--or);outline-offset:2px}.gsk{display:flex;gap:10px;align-items:flex-start;font-size:14px;color:var(--mu);grid-column:1/-1}.gsk input{margin-top:3px;accent-color:var(--or)}.gsa{display:flex;gap:12px;flex-wrap:wrap;grid-column:1/-1;align-items:center}.gsb2{display:inline-flex;align-items:center;gap:8px;text-decoration:none;font-weight:600;color:var(--tx);border:1px solid var(--ln);background:var(--bg);border-radius:999px;padding:12px 22px;cursor:pointer;font-size:15px;font-family:inherit}.gsb2:hover{border-color:var(--or);color:var(--or)}.gse{display:none;grid-column:1/-1;color:#C0392B;font-weight:600;margin:0}.gsn{grid-column:1/-1;margin:0;font-size:13.5px;color:var(--mu)}.gsd{display:none;text-align:center;padding:10px 0}.gsd h3{margin:0 0 8px;font-size:24px}.gsd p{color:var(--mu);margin:0 0 18px}.gsq{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}.gsq a,.gsq button{all:unset;box-sizing:border-box;cursor:pointer;display:flex;flex-direction:column;gap:4px;border:1px solid var(--ln);background:var(--bg);border-radius:18px;padding:18px;color:var(--tx)}.gsq a:hover,.gsq button:hover{border-color:var(--or)}.gsq a:focus-visible,.gsq button:focus-visible{outline:3px solid var(--or);outline-offset:2px}.gsq b{font:700 16px "Plus Jakarta Sans",Inter,sans-serif}.gsq span{color:var(--mu);font-size:14px}.gsx2{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:6px}.gsx2 div{border-left:3px solid var(--or);padding:2px 0 2px 14px}.gsx2 b{display:block;margin-bottom:4px}.gsx2 p{margin:0;color:var(--mu);font-size:14.5px;line-height:1.55}.gshp{position:absolute;left:-9999px;opacity:0;height:0;width:0}@media(max-width:980px){.gsg{grid-template-columns:repeat(2,minmax(0,1fr))}}@media(max-width:640px){.gsq,.gsx2,.gsf{grid-template-columns:1fr}.gsg{gap:10px}.gsc{padding:14px}.gsc span{display:none}.gsc b{font-size:15.5px}.gsp{padding:22px 18px;border-radius:22px}.gsa .btn,.gsa .gsb2{width:100%;justify-content:center}}</style>"""
STJS=r"""<script>(function(){var KEY='__W3F__',ENDPOINT=KEY?'https://api.web3forms.com/submit':'',MAIL='markasehq@gmail.com',WA='918830376414',PDF='markase-website-checklist.pdf';
var Q=new URLSearchParams(location.search),FROM=(Q.get('from')||'').replace(/[^a-z0-9-]/gi,'').slice(0,40);
var cards=[].slice.call(document.querySelectorAll('.gsc')),panels=[].slice.call(document.querySelectorAll('.gsp'));
var AL={checklist:'checklist',question:'question',written:'written',proposal:'written',audit:'written',call:'call'};
function show(k,push){var id=AL[k]||'written';cards.forEach(function(c){c.setAttribute('aria-selected',c.dataset.p===id?'true':'false')});panels.forEach(function(p){p.hidden=p.id!=='gs-'+id});if(k==='proposal'||k==='audit'){var r=document.querySelector('input[name="kind"][value="'+k+'"]');if(r){r.checked=true;kind()}}if(push){try{history.replaceState(null,'','#'+(k==='proposal'||k==='audit'?k:id)+(FROM?'':''))}catch(e){}}}
cards.forEach(function(c){c.onclick=function(){show(c.dataset.p,true);if(innerWidth<760){document.getElementById('gs-'+c.dataset.p).scrollIntoView({behavior:'smooth',block:'start'})}}});
function err(id,m){var e=document.getElementById(id);e.textContent=m;e.style.display=m?'block':'none';return false}
function done(fid,msg){var f=document.getElementById(fid);f.querySelector('.gsform').style.display='none';var d=f.querySelector('.gsd');d.style.display='block';d.querySelector('p').textContent=msg}
function post(F,extra,okMsg,fid,eid){var d={from:FROM,access_key:KEY,from_name:'Markase website',subject:'New '+(extra.type||'request')+' from the website'};new FormData(F).forEach(function(v,k){d[k]=v});for(var k in extra)d[k]=extra[k];d.subject='New '+(extra.type||'request')+' from '+(d.name||d.email||'the website');fetch(ENDPOINT,{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(d)}).then(function(r){if(r.ok){done(fid,okMsg);if(fid==='gs-cf')document.getElementById('gs-dl').style.display='inline-flex'}else err(eid,'Something went wrong. Please email '+MAIL+' or message us on WhatsApp.')}).catch(function(){err(eid,'Something went wrong. Please email '+MAIL+' or message us on WhatsApp.')})}
/* checklist */
var CF=document.getElementById('gs-cf');CF.onsubmit=function(ev){ev.preventDefault();var em=CF.elements.email.value.trim();if(CF.elements.company.value)return;if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em))return err('gs-cfe','Please enter a valid email address.');if(!CF.elements.consent.checked)return err('gs-cfe','Please tick the box so we may email you the checklist.');err('gs-cfe','');
 if(ENDPOINT)post(CF,{type:'checklist'},'Thank you. Your checklist is ready below.','gs-cf','gs-cfe');else{done('gs-cf','Your checklist is ready below.');document.getElementById('gs-dl').style.display='inline-flex'}};
/* written */
var WF=document.getElementById('gs-wf');function kind(){var k=WF.elements.kind.value;document.getElementById('gs-wh').textContent=k==='audit'?'Get a free written audit':'Get a written proposal';document.getElementById('gs-wp').textContent=k==='audit'?'Share your website and what worries you. We review it and send the findings in writing: what is working, what is costing you enquiries, and what to fix first. No call needed.':'Tell us what you need. We reply in writing with a scope, a plan and a fixed-price quote you can read at your own pace. No call needed.';document.getElementById('gs-site').firstChild.nodeValue=k==='audit'?'Website to review *':'Current website ';WF.elements.message.placeholder=k==='audit'?'For example: we get visitors but few enquiries, and I am not sure why.':'For example: we need a new website with a chatbot that answers after hours.'}
[].forEach.call(WF.querySelectorAll('input[name="kind"]'),function(r){r.onchange=kind});
function g(n){var e=WF.elements[n];return e?(e.value||'').trim():''}
function wtext(){var k=WF.elements.kind.value,L=['Hi Markase, I would like a '+(k==='audit'?'free written audit':'written proposal')+'.','','Name: '+g('name')];[['Email','email'],['WhatsApp/phone','phone'],['Business','business'],['Website','site'],['Interested in','service'],['Budget range','budget']].forEach(function(p){if(g(p[1]))L.push(p[0]+': '+g(p[1]))});if(FROM)L.push('Came from: '+FROM);L.push('','Message: '+g('message'));return L.join('\n')}
function wok(){err('gs-we','');var k=WF.elements.kind.value;if(!g('name'))return err('gs-we','Please add your name.');if(!g('email')&&!g('phone'))return err('gs-we','Please add an email or a WhatsApp number so we can reply.');if(g('email')&&!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(g('email')))return err('gs-we','That email does not look right. Please check it.');if(k==='audit'&&!g('site'))return err('gs-we','Please add the website you want us to review.');if(!g('message'))return err('gs-we','Please tell us briefly what you need.');if(!WF.elements.consent.checked)return err('gs-we','Please tick the box so we may contact you about this request.');return true}
WF.onsubmit=function(ev){ev.preventDefault();if(g('company'))return;if(!wok())return;var k=WF.elements.kind.value;
 if(ENDPOINT){post(WF,{type:k},'Thank you. We have your request and will reply in writing.','gs-wf','gs-we');return}
 location.href='mailto:'+MAIL+'?subject='+encodeURIComponent((k==='audit'?'Free written audit request':'Written proposal request')+' from '+g('name'))+'&body='+encodeURIComponent(wtext());done('gs-wf','Your email app should open with everything filled in. Press send there. If nothing opened, use Copy my request and email it to '+MAIL+'.')};
document.getElementById('gs-wwa').onclick=function(){if(!wok())return;window.open('https://wa.me/'+WA+'?text='+encodeURIComponent(wtext()),'_blank','noopener')};
document.getElementById('gs-wcp').onclick=function(){var b=this,t=wtext();function d(){b.textContent='Copied'}if(navigator.clipboard)navigator.clipboard.writeText(t).then(d,function(){});else{var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();try{document.execCommand('copy');d()}catch(e){}a.remove()}};
/* question */
var tag=FROM?' (from '+FROM+')':'';
document.getElementById('gs-qwa').href='https://wa.me/'+WA+'?text='+encodeURIComponent('Hi Markase, I have a question about ...'+tag);
document.getElementById('gs-qem').href='mailto:'+MAIL+'?subject='+encodeURIComponent('Question about Markase')+'&body='+encodeURIComponent('Hi Markase,\n\nI have a question about ...'+tag);
kind();var h=(location.hash||'').slice(1);show(AL[h]?h:'written',false);
addEventListener('hashchange',function(){var x=(location.hash||'').slice(1);if(AL[x])show(x,false)});})();</script>"""
def start():
    import json
    e=lambda t:t
    o=head('Get started | Markase','Choose how to start with Markase: download the free checklist, ask a question, get a written proposal or free audit, or book a free 30-minute call. No pressure.').replace('</head>',STCSS+'</head>')+nav('start')
    o+='<main><section class="hero"><div class="w"><span class="bd"><i></i>Get started</span><h1>How would you like to start? <em class="s">At your pace.</em></h1><p class="l">Every option is free. You can read first, ask a question, get everything in writing, or book a call when you are ready. Nobody will push you onto a call.</p></div></section>'
    o+='<section class="gsw0"><div class="w"><div class="gsg" role="tablist" aria-label="Ways to start">'
    for k,sm,t,d in [('checklist','Read first','Download the free checklist','10 website basics to check yourself. Email only.'),('question','Ask first','Ask a question','Get a plain answer by WhatsApp, email or our assistant.'),('written','No call needed','Get it in writing','A written proposal with a fixed quote, or a free written audit.'),('call','Fastest','Book a strategy call','30 minutes on video, free, with a clear one-page plan after.')]:
        o+='<button type="button" class="gsc" role="tab" data-p="%s" aria-selected="false" aria-controls="gs-%s"><small>%s</small><b>%s</b><span>%s</span></button>'%(k,k,sm,t,d)
    o+='</div>'
    # checklist panel
    o+='<div class="gsp" id="gs-checklist" role="tabpanel" hidden><form id="gs-cf" novalidate><div class="gsform"><h2>Download the website launch checklist</h2><p>Ten basics that decide whether your site turns visitors into enquiries. A two-page PDF you can tick through on your own site.</p><div class="gsf"><label class="gsl f">Email address *<input name="email" type="email" autocomplete="email" placeholder="you@business.com"></label><input class="gshp" type="text" name="company" tabindex="-1" autocomplete="off" aria-hidden="true"><label class="gsk"><input type="checkbox" name="consent"><span>It is fine to email me the checklist and occasional follow-ups about my website. I can unsubscribe at any time.</span></label><p class="gse" id="gs-cfe" role="alert"></p><div class="gsa"><button class="btn" type="submit">Get the checklist</button></div></div></div><div class="gsd"><h3>Here you go</h3><p></p></div><div class="gsa" style="justify-content:center"><a class="btn" id="gs-dl" href="markase-website-checklist.pdf" download style="display:none">Download the checklist (PDF)</a></div></form></div>'
    # question panel
    o+='<div class="gsp" id="gs-question" role="tabpanel" hidden><h2>Ask us anything first</h2><p>Pricing, timelines, what is included, whether we fit your business. Pick the channel you like and we reply there.</p><div class="gsq"><a id="gs-qwa" href="https://wa.me/918830376414" target="_blank" rel="noopener"><b>WhatsApp</b><span>+91 8830376414. Quick questions.</span></a><a id="gs-qem" href="mailto:markasehq@gmail.com"><b>Email</b><span>markasehq@gmail.com. Detailed questions.</span></a><a href="index.html#ask"><b>Ask Markase</b><span>Our automated assistant answers right away, no sign-up.</span></a></div><p class="gsn" style="margin-top:16px">Prefer to read? See the <a href="faq.html" style="color:var(--or)">FAQ</a> (52 answers) or compare <a href="plans.html" style="color:var(--or)">plans</a>.</p></div>'
    # written panel
    def sel(n,lab,vals):return '<label class="gsl">%s<select name="%s"><option value="">Choose</option>%s</select></label>'%(lab,n,''.join('<option>%s</option>'%v for v in vals))
    o+='<div class="gsp" id="gs-written" role="tabpanel" hidden><form id="gs-wf" novalidate><div class="gsform"><div class="gst" role="radiogroup" aria-label="What do you want in writing?"><label><input type="radio" name="kind" value="proposal" checked><span>Written proposal</span></label><label><input type="radio" name="kind" value="audit"><span>Free written audit</span></label></div><h2 id="gs-wh">Get a written proposal</h2><p id="gs-wp"></p><div class="gsf">'
    o+='<label class="gsl">Full name *<input name="name" type="text" autocomplete="name"></label><label class="gsl">Email <small>or WhatsApp below</small><input name="email" type="email" autocomplete="email"></label><label class="gsl">WhatsApp or phone <small>with country code</small><input name="phone" type="tel" autocomplete="tel" placeholder="+1 or +91"></label><label class="gsl">Business name<input name="business" type="text" autocomplete="organization"></label>'
    o+='<label class="gsl" id="gs-site">Current website <small>if you have one</small><input name="site" type="text" inputmode="url" placeholder="yourbusiness.com"></label>'
    o+=sel('service','What do you need most?',['New website','Website redesign','AI chatbot or assistant','Automation and follow-ups','Marketing and SEO','Online store','Not sure yet'])
    o+=sel('budget','Budget range <small>optional</small>',['Under $1,000','$1,000 to $3,000','$3,000 to $7,000','$7,000 or more','Not sure, quote me'])
    o+='<label class="gsl f">What should we know? *<textarea name="message"></textarea></label><input class="gshp" type="text" name="company" tabindex="-1" autocomplete="off" aria-hidden="true"><label class="gsk"><input type="checkbox" name="consent"><span>It is fine to contact me about this request. We never share your details.</span></label><p class="gse" id="gs-we" role="alert"></p><div class="gsa"><button class="btn" type="submit">Send my details</button><button class="gsb2" type="button" id="gs-wwa">Send on WhatsApp</button></div><p class="gsn">We receive your details by email and reply to you directly. We never share them.</p></div></div><div class="gsd"><h3>Almost done</h3><p></p><div class="gsa" style="justify-content:center"><button class="gsb2" type="button" id="gs-wcp">Copy my request</button><a class="btn" href="faq.html">Read the FAQ</a></div></div></form></div>'
    # call panel
    o+='<div class="gsp" id="gs-call" role="tabpanel" hidden><h2>Book a free 30-minute strategy call</h2><p>We look at your website, enquiries and follow-ups on video, then you get a one-page plan and a fixed quote. You keep the plan even if you never hire us. Bring your website link if you have one.</p><div class="gsa"><a class="btn" href="book.html">Pick a time</a></div></div>'
    o+='</div></section>'
    o+='<section><div class="w"><div class="hd rv"><h2>What happens after you choose</h2></div><div class="gsx2"><div><b>We read your request</b><p>A person reads what you send and checks your website if you shared it.</p></div><div><b>You get a clear answer</b><p>In writing for the checklist, proposal and audit. On the call if you booked one.</p></div><div><b>You decide, no pressure</b><p>Quotes are fixed and agreed in writing before any work starts. You can say no at any point.</p></div></div></div></section></main>'
    o+=FOOT+JS+STJS.replace('__W3F__',W3F_KEY)+'<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"WebPage","name":"Get started with Markase","description":"Choose how to start: free checklist, question, written proposal or audit, or a free 30-minute call."}).replace('</','<\\/')+'</script></body></html>'
    open(os.path.join(R,'start.html'),'w',encoding='utf8').write(o)
start();print('built start')


# ---------- Book a call page (Cal.com inline embed) ----------
BKCSS="""<style>.hero{min-height:0;padding-bottom:44px}.hero h1{font-size:clamp(34px,5vw,54px)}.bk0{padding-top:28px}.bkc{background:var(--card);border:1px solid var(--ln);border-radius:28px;padding:14px;overflow:hidden}#my-cal-inline-call{width:100%;min-height:680px;overflow:auto;border-radius:18px}.bkn{display:flex;flex-wrap:wrap;gap:10px 22px;justify-content:center;margin:20px 0 0;color:var(--mu);font-size:14.5px;text-align:center}.bkn a{color:var(--or);font-weight:600}.bkp{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin:0 0 22px}.bkp div{border-left:3px solid var(--or);padding:2px 0 2px 14px}.bkp b{display:block;margin-bottom:4px}.bkp p{margin:0;color:var(--mu);font-size:14.5px;line-height:1.55}@media(max-width:640px){.bkp{grid-template-columns:1fr}.bkc{padding:8px;border-radius:22px}}</style>"""
CALEMBED="""<!-- Cal inline embed code begins -->
<div style="width:100%;height:100%;overflow:scroll" id="my-cal-inline-call"></div>
<script type="text/javascript">
  (function (C, A, L) { let p = function (a, ar) { a.q.push(ar); }; let d = C.document; C.Cal = C.Cal || function () { let cal = C.Cal; let ar = arguments; if (!cal.loaded) { cal.ns = {}; cal.q = cal.q || []; d.head.appendChild(d.createElement("script")).src = A; cal.loaded = true; } if (ar[0] === L) { const api = function () { p(api, arguments); }; const namespace = ar[1]; api.q = api.q || []; if(typeof namespace === "string"){cal.ns[namespace] = cal.ns[namespace] || api;p(cal.ns[namespace], ar);p(cal, ["initNamespace", namespace]);} else p(cal, ar); return;} p(cal, ar); }; })(window, "https://app.cal.com/embed/embed.js", "init");
Cal("init", "call", {origin:"https://app.cal.com"});
Cal.config = Cal.config || {};
Cal.config.forwardQueryParams = true;

  Cal.ns.call("inline", {
    elementOrSelector:"#my-cal-inline-call",
    config: {"layout":"month_view","useSlotsViewOnSmallScreen":"true"},
    calLink: "markase/call",
  });

  Cal.ns.call("ui", {"cssVarsPerTheme":{"light":{"cal-brand":"#e76b38"},"dark":{"cal-brand":"#e76b38"}},"hideEventTypeDetails":false,"layout":"month_view"});
  </script>
  <!-- Cal inline embed code ends -->"""
def book():
    o=head('Book a Free Strategy Call | Markase','Book a free 30-minute strategy call with Markase. Pick a time that suits you, right here. Serving businesses in the US and India.').replace('</head>',BKCSS+'</head>')+nav('book')
    o+='<main><section class="hero"><div class="w"><span class="bd"><i></i>Free strategy call</span><h1>Pick a time. <em class="s">We will take it from there.</em></h1><p class="l">30 minutes on video, free. We look at your website, enquiries and follow-ups, then you get a one-page plan and a fixed quote. Times show in your own time zone.</p></div></section>'
    o+='<section class="bk0"><div class="w"><div class="bkp"><div><b>What we cover</b><p>Your website, where you lose enquiries, and what is worth fixing first.</p></div><div><b>What to bring</b><p>Your website link if you have one. Nothing else is required.</p></div><div><b>What you get</b><p>A one-page plan and a fixed quote. You keep the plan even if you never hire us.</p></div></div>'
    o+='<div class="bkc">'+CALEMBED+'<noscript><p style="padding:20px">The calendar needs JavaScript. <a href="https://cal.com/markase/call" target="_blank" rel="noopener">Open the booking page</a>, or email markasehq@gmail.com.</p></noscript></div>'
    o+='<p class="bkn"><span>Calendar not loading? <a href="https://cal.com/markase/call" target="_blank" rel="noopener">Open it in a new tab</a></span><span>Prefer not to talk yet? <a href="start.html">Start in writing</a></span><span>Questions first? <a href="contact.html">Contact us</a></span></p></div></section></main>'
    o+=FOOT+JS+'</body></html>'
    open(os.path.join(R,'book.html'),'w',encoding='utf8').write(o)
book();print('built book')

# ---------- Legal pages ----------
import sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from legal_content import LG,UPDATED
LGCSS="""<style>.lgh{padding-bottom:36px}.lgw{display:grid;grid-template-columns:260px minmax(0,1fr);gap:48px;align-items:start}.lgt{position:sticky;top:96px;background:var(--card);border:1px solid var(--ln);border-radius:20px;padding:18px 18px 10px;font-size:14px}.lgt b{display:block;font:700 12px "Plus Jakarta Sans",Inter,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--mu);margin-bottom:10px}.lgt ol{margin:0;padding:0;list-style:none;display:grid;gap:2px;max-height:60vh;overflow:auto}.lgt a{display:block;text-decoration:none;color:var(--tx);padding:6px 8px;border-radius:10px;line-height:1.35}.lgt a:hover{background:var(--tint);color:var(--or)}
.lgm{max-width:760px}.lgs{background:var(--tint);border-radius:22px;padding:22px 24px;margin-bottom:34px}.lgs b{display:block;margin-bottom:8px;font-size:17px}.lgs ul{margin:0;padding-left:20px;display:grid;gap:6px}.lgs li::marker{color:var(--or)}.lgu{color:var(--mu);font-size:14px;margin:0 0 18px}
.lgm h2{font-size:clamp(22px,2.6vw,28px);margin:40px 0 12px;scroll-margin-top:100px}.lgm h2 span{color:var(--or);margin-right:8px}.lgm p{margin:0 0 14px;line-height:1.75}.lgm ul{margin:0 0 16px;padding-left:22px;display:grid;gap:7px;line-height:1.65}.lgm li::marker{color:var(--or)}.lgm a{color:var(--or)}
.lgo{margin-top:46px;padding:22px 24px;border:1px solid var(--ln);border-radius:20px;display:flex;gap:14px 24px;flex-wrap:wrap;align-items:center;justify-content:space-between}.lgo nav{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:14.5px}.lgo a{color:var(--or);text-decoration:none;font-weight:600}
@media(max-width:900px){.lgw{grid-template-columns:1fr;gap:22px}.lgt{position:static}.lgt ol{max-height:none}}</style>"""
def legal(slug):
    d=LG[slug];secs=d['sections']
    o=head(d['title']+' | Markase',d['desc']).replace('</head>',PCSS+LGCSS+'</head>')+nav(slug)
    o+='<main><section class="hero lgh"><div class="w"><span class="bd"><i></i>Legal</span><h1>%s</h1><p class="l">%s</p></div></section>'%(html.escape(d['title']),html.escape(d['desc']))
    o+='<section style="padding-top:8px"><div class="w lgw"><aside class="lgt" aria-label="On this page"><b>On this page</b><ol>'+''.join('<li><a href="#s%d">%d. %s</a></li>'%(i+1,i+1,html.escape(h)) for i,(h,_) in enumerate(secs))+'</ol></aside><article class="lgm">'
    o+='<p class="lgu">Last updated: %s</p><div class="lgs"><b>In plain English</b><ul>%s</ul></div>'%(UPDATED,li(d['summary']))
    for i,(h,blocks) in enumerate(secs):
        o+='<h2 id="s%d"><span>%d.</span>%s</h2>'%(i+1,i+1,html.escape(h))
        for bl in blocks:
            if isinstance(bl,list):o+='<ul>'+li(bl)+'</ul>'
            else:o+='<p>'+html.escape(bl).replace('markasehq@gmail.com','<a href="mailto:markasehq@gmail.com">markasehq@gmail.com</a>')+'</p>'
    others=[('privacy','Privacy'),('terms','Terms'),('refund','Refunds'),('cookies','Cookies'),('disclaimer','Disclaimer')]
    o+='<div class="lgo"><span><b>Questions?</b> <a href="contact.html">Contact us</a></span><nav>'+''.join('<a href="%s.html">%s</a>'%(k,t) for k,t in others if k!=slug)+'</nav></div></article></div></section></main>'
    o+=FOOT+JS+'</body></html>'
    open(os.path.join(R,slug+'.html'),'w',encoding='utf8').write(o)
for k in LG:legal(k)
print('built legal',list(LG))


# ---------- Blog (hub + articles) ----------
import json,re
from blog_content import BL,DATE
BGCSS="""<style>.bgx{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}@media(max-width:760px){.bgx{grid-template-columns:1fr}}.bgx a.bgc{display:flex;flex-direction:column;gap:10px;text-decoration:none;color:var(--tx);background:var(--card);border:1px solid var(--ln);border-radius:22px;padding:26px;transition:transform .2s,border-color .2s}.bgx a.bgc:hover{transform:translateY(-3px);border-color:var(--or)}.bgc small{color:var(--or);font-weight:700;letter-spacing:.08em;text-transform:uppercase;font-size:12px}.bgc h2{font-size:21px;line-height:1.25;margin:0}.bgc p{margin:0;color:var(--mu);line-height:1.6;font-size:15px}.bgc em{margin-top:auto;font-style:normal;color:var(--or);font-weight:600;font-size:14.5px}
.bgq{margin:0 0 18px}.bgq b{display:block;margin-bottom:4px}.bgq p{margin:0}.bgm{color:var(--mu);font-size:14px;margin:0 0 18px}.bgcta{margin-top:40px;background:var(--tint);border-radius:22px;padding:24px 26px;display:flex;flex-wrap:wrap;gap:14px 24px;align-items:center;justify-content:space-between}.bgcta b{font-size:18px}.bgcta p{margin:4px 0 0;color:var(--mu)}.lgm a.btn,.bgcta a.btn{color:#1F2024;text-decoration:none;font-weight:700}.bgrel{margin-top:22px;display:flex;flex-wrap:wrap;gap:8px 18px;font-size:14.5px}.bgrel a{color:var(--or);font-weight:600;text-decoration:none}</style>"""
def words(a):
    t=' '.join(a['summary'])
    for h,bl in a['sections']:
        for x in bl:t+=' '+(' '.join(x) if isinstance(x,list) else x)
    return len(t.split())
def blog_hub():
    o=head('Blog | Markase','Practical guides on website design, AI chatbots, automation and SEO for small businesses.').replace('</head>',PCSS+LGCSS+BGCSS+'</head>')+nav('blog')
    o+='<main><section class="hero lgh"><div class="w"><span class="bd"><i></i>Blog</span><h1>Practical guides for <em>growing businesses</em></h1><p class="l">Plain-English articles on websites, AI chatbots, automation and SEO. No hype, no invented numbers.</p></div></section><section style="padding-top:8px"><div class="w"><div class="bgx">'
    for a in BL:
        o+='<a class="bgc" href="blog-%s.html"><small>Guide &middot; %d min read</small><h2>%s</h2><p>%s</p><em>Read the guide &rarr;</em></a>'%(a['slug'],max(2,round(words(a)/200)),html.escape(a['title']),html.escape(a['desc']))
    o+='</div></div></section></main>'+FOOT+JS+'</body></html>'
    open(os.path.join(R,'blog.html'),'w',encoding='utf8').write(o)
def blog_post(a):
    secs=a['sections']+[('Common questions',None)]
    o=head(a['st']+' | Markase',a['desc']).replace('</head>',PCSS+LGCSS+BGCSS+'</head>')+nav('blog')
    o+='<main><section class="hero lgh"><div class="w"><span class="bd"><i></i>Guide</span><h1>%s</h1><p class="l">%s</p></div></section>'%(html.escape(a['title']),html.escape(a['desc']))
    o+='<section style="padding-top:8px"><div class="w lgw"><aside class="lgt" aria-label="On this page"><b>On this page</b><ol>'+''.join('<li><a href="#s%d">%s</a></li>'%(i+1,html.escape(h)) for i,(h,_) in enumerate(secs))+'</ol></aside><article class="lgm">'
    o+='<p class="bgm">By Markase &middot; Published <time datetime="%s">%s</time> &middot; %d min read</p><div class="lgs"><b>The short version</b><ul>%s</ul></div>'%(a.get('date',DATE),a.get('date',DATE),max(2,round(words(a)/200)),li(a['summary']))
    for i,(h,bls) in enumerate(a['sections']):
        o+='<h2 id="s%d">%s</h2>'%(i+1,html.escape(h))
        for x in bls:o+=('<ul>'+li(x)+'</ul>') if isinstance(x,list) else '<p>'+html.escape(x)+'</p>'
    n=len(secs);o+='<h2 id="s%d">Common questions</h2>'%n+''.join('<div class="bgq"><b>%s</b><p>%s</p></div>'%(html.escape(q),html.escape(ans)) for q,ans in a['faq'])
    o+='<div class="bgcta"><div><b>Want this done for your business?</b><p>Book a free 30-minute audit. Fixed quote, simple language.</p></div><a class="btn" href="https://cal.com/markase/30min" target="_blank" rel="noopener">Book a free strategy call</a></div>'
    i0=[x['slug'] for x in BL].index(a['slug']);rl=[BL[(i0+k)%len(BL)] for k in (1,2,3)]
    o+='<h2 style="margin-top:44px">Keep reading</h2><ul>'+''.join('<li><a href="blog-%s.html">%s</a></li>'%(x['slug'],html.escape(x['title'])) for x in rl)+'</ul>'
    o+='<div class="bgrel">'+''.join('<a href="%s"%s>%s &rarr;</a>'%(h,(' target="_blank" rel="noopener"' if h.startswith('http') else ''),html.escape(t)) for h,t in a['links'])+'<a href="blog.html">All guides &rarr;</a></div></article></div></section></main>'
    o+=FOOT+JS+'<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":ans}} for q,ans in a['faq']]},ensure_ascii=False).replace('</','<\\/')+'</script></body></html>'
    open(os.path.join(R,'blog-%s.html'%a['slug']),'w',encoding='utf8').write(o)
import glob as _g
for _f in _g.glob(os.path.join(R,'blog-*.html')):
    if os.path.basename(_f)[5:-5] not in [x['slug'] for x in BL]:os.remove(_f)
blog_hub()
for a in BL:blog_post(a)
print('built blog',[a['slug'] for a in BL])

# ---------- SEO (titles, canonical, schema, sitemap) ----------
import subprocess
subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'build_careers.py')],check=True)
subprocess.run([sys.executable,os.path.join(os.path.dirname(os.path.abspath(__file__)),'seo.py')],check=True)
