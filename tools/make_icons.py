# Generates the brand icons from the header mark (orange circle, dark "M"). Run once from markase-site/:  python3 tools/make_icons.py
# Replace the output files with your real logo whenever you have one (keep the same file names and sizes).
# favicon.ico (16/32/48), favicon-48.png, favicon-192.png, apple-touch-icon.png (180), logo.png (512 square), favicon.svg, site.webmanifest
import os,json
from PIL import Image,ImageDraw
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OR=(231,107,56,255);INK=(31,32,36,255)
PTS=[(30,68),(30,34),(50,56),(70,34),(70,68)];W=9   # M geometry on a 100x100 grid (also used in favicon.svg)
def draw(size,bg=True):
    S=size*8;k=S/100
    im=Image.new('RGBA',(S,S),(0,0,0,0));d=ImageDraw.Draw(im)
    d.ellipse([0,0,S-1,S-1],fill=OR)
    pts=[(x*k,y*k) for x,y in PTS]
    d.line(pts,fill=INK,width=int(W*k),joint='curve')
    for x,y in (pts[0],pts[-1]):d.ellipse([x-W*k/2,y-W*k/2,x+W*k/2,y+W*k/2],fill=INK)
    return im.resize((size,size),Image.LANCZOS)
def save(n,size):draw(size).save(os.path.join(R,n))
save('favicon-48.png',48);save('favicon-192.png',192);save('logo.png',512)
# apple touch icon: full square, no transparency
a=Image.new('RGBA',(180,180),OR);m=draw(180);bgc=Image.new('RGBA',(180,180),OR);a=Image.alpha_composite(bgc,Image.new('RGBA',(180,180),(0,0,0,0)))
sq=Image.new('RGBA',(720,720),OR);dd=ImageDraw.Draw(sq);k=7.2;pts=[(x*k,y*k) for x,y in PTS]
dd.line(pts,fill=INK,width=int(W*k),joint='curve')
for x,y in (pts[0],pts[-1]):dd.ellipse([x-W*k/2,y-W*k/2,x+W*k/2,y+W*k/2],fill=INK)
sq.resize((180,180),Image.LANCZOS).convert('RGB').save(os.path.join(R,'apple-touch-icon.png'))
draw(48).save(os.path.join(R,'favicon.ico'),sizes=[(16,16),(32,32),(48,48)])
open(os.path.join(R,'favicon.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><circle cx="50" cy="50" r="50" fill="#e76b38"/><path d="M30 68V34L50 56L70 34V68" fill="none" stroke="#1F2024" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>\n')
json.dump({'name':'Markase','short_name':'Markase','description':'Web design, AI chatbots and automation agency','start_url':'/','display':'browser','background_color':'#0A0706','theme_color':'#0A0706','icons':[{'src':'/favicon-192.png','sizes':'192x192','type':'image/png'},{'src':'/logo.png','sizes':'512x512','type':'image/png'}]},open(os.path.join(R,'site.webmanifest'),'w'),indent=1)
print('icons written')
