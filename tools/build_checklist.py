# Builds markase-website-checklist.pdf (from blog-website-checklist.html content). Run from markase-site/: python3 tools/build_checklist.py
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import Flowable, SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
OR=colors.HexColor('#e76b38');TX=colors.HexColor('#1F2024');MU=colors.HexColor('#6B6761');LN=colors.HexColor('#E7DFD6')
H1=ParagraphStyle('h1',fontName='Helvetica-Bold',fontSize=26,leading=30,textColor=TX,spaceAfter=6)
SUB=ParagraphStyle('sub',fontName='Helvetica',fontSize=11.5,leading=17,textColor=MU,spaceAfter=14)
H2=ParagraphStyle('h2',fontName='Helvetica-Bold',fontSize=14,leading=18,textColor=TX,spaceBefore=14,spaceAfter=8)
B=ParagraphStyle('b',fontName='Helvetica',fontSize=11,leading=16,textColor=TX)
S=ParagraphStyle('s',parent=B,fontSize=9.5,leading=14,textColor=MU)
ITEMS=[("Say what you do, in one sentence.","Above the fold: what the business does and who it is for."),
("Make it work well on a phone first.","Most visitors arrive on mobile."),
("Load fast.","Compress images and avoid heavy effects on every page."),
("Show one clear main action.","For example \"Book a free call\". Repeat it instead of offering many choices."),
("Put contact details one tap away.","Phone, WhatsApp and email where people can find them quickly."),
("List services in plain language.","One page for each main service."),
("Show real proof only.","Finished projects, genuine reviews, clear photos. Never invent testimonials."),
("Answer common questions on an FAQ page.","The questions customers ask most often."),
("Add basic SEO.","Unique page titles, descriptions, headings and a sitemap."),
("Add privacy and terms pages.","Keep them true to what your site actually does.")]
class Tick(Flowable):
    def __init__(self):Flowable.__init__(self);self.width=6*mm;self.height=5*mm
    def draw(self):
        self.canv.setStrokeColor(OR);self.canv.setLineWidth(1.2);self.canv.rect(0,0.5*mm,4.2*mm,4.2*mm)
def foot(c,d):
    c.saveState();c.setFont('Helvetica',8.5);c.setFillColor(MU)
    c.drawString(20*mm,12*mm,'Markase  |  markasehq@gmail.com  |  WhatsApp +91 8830376414');c.drawRightString(190*mm,12*mm,'Page %d'%d.page);c.restoreState()
d=SimpleDocTemplate(os.path.join(R,'markase-website-checklist.pdf'),pagesize=A4,leftMargin=20*mm,rightMargin=20*mm,topMargin=20*mm,bottomMargin=22*mm,title='Website Launch Checklist | Markase',author='Markase')
st=[Paragraph('Website launch checklist',H1),Paragraph('10 basics that decide whether your website turns visitors into enquiries. Tick each one as you check your own site. By Markase.',SUB)]
st.append(Paragraph('Short version: most websites lose enquiries because of unclear messages and hidden contact options, not because of looks. Fix the basics first.',B))
st.append(Paragraph('The 10 things',H2))
rows=[[Tick(),Paragraph('<b>%s</b><br/>%s'%(a,b),B)] for a,b in ITEMS]
t=Table(rows,colWidths=[10*mm,160*mm]);t.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,-1),.5,LN),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7)]));st.append(t)
st.append(KeepTogether([Paragraph('How to check your own site',H2),Paragraph('Open it on your phone, on mobile data. Can you find what the business does in five seconds? Can you contact them in two taps? If not, start there.',B),Spacer(1,6),Paragraph('The most common mistake: too many choices. If every button leads somewhere different, visitors do nothing. Pick the one action you want and repeat it.',B)]))
box=Table([[Paragraph('<b>Want a second pair of eyes?</b><br/>We can review your site and send the findings in writing, free. No call needed. Ask on WhatsApp +91 8830376414 or email markasehq@gmail.com, or use the Get started page on our website and choose "Free written audit".',B)]],colWidths=[170*mm])
box.setStyle(TableStyle([('BOX',(0,0),(-1,-1),1,OR),('BACKGROUND',(0,0),(-1,-1),colors.HexColor('#FFF4EC')),('LEFTPADDING',(0,0),(-1,-1),12),('RIGHTPADDING',(0,0),(-1,-1),12),('TOPPADDING',(0,0),(-1,-1),10),('BOTTOMPADDING',(0,0),(-1,-1),10)]))
st+=[Spacer(1,16),box]
d.build(st,onFirstPage=foot,onLaterPages=foot);print('built checklist pdf')
