from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
FONT='Inter'
INK=RGBColor(0x18,0x1D,0x27); SEC=RGBColor(0x34,0x3E,0x55); MUT=RGBColor(0x71,0x76,0x80); TEAL=RGBColor(0x2B,0xBC,0xCA); TINT=RGBColor(0xF5,0xF5,0xF5)
prs=Presentation(); prs.slide_width=Inches(13.333); prs.slide_height=Inches(7.5)
s=prs.slides.add_slide(prs.slide_layouts[6])
def tb(x,y,w,h,text,size,bold=False,color=INK,name=None):
    t=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)); f=t.text_frame; f.word_wrap=True
    f.margin_left=f.margin_right=f.margin_top=f.margin_bottom=0
    p=f.paragraphs[0]; r=p.add_run(); r.text=text; r.font.size=Pt(size); r.font.bold=bold; r.font.name=FONT; r.font.color.rgb=color
    if name: t.name=name
    return t
s.shapes.add_picture('/home/user/link-ledger/assets/myoperator-logo.png',Inches(0.75),Inches(0.5),height=Inches(0.4)).name='Logo'
bar=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,Inches(0.75),Inches(1.4),Inches(0.46),Inches(0.04)); bar.fill.solid(); bar.fill.fore_color.rgb=TEAL; bar.line.fill.background(); bar.shadow.inherit=False; bar.name='Accent bar'
tb(0.75,1.6,8,0.3,'AI Agent Journey & Delivery',14,True,SEC,'Eyebrow')
tb(0.75,1.95,11.5,0.9,'How We Build Your AI Pilot',44,True,INK,'Title')
tb(0.75,2.95,12,0.5,'Four phases take your AI agent from understanding your business to continuous improvement.',18,False,SEC,'Subtitle')
cards=[('search','Days 1-3','Discover','We understand your business, calls, and workflows.'),
('design','Days 4-7','Design','We build the conversation logic and guardrails for your AI agent.'),
('deploy','Days 8-14','Deploy','We build and test your AI agent, then take it live.'),
('optimize','Ongoing','Optimize','We continuously improve your AI agent after launch.')]
w=2.85; g=0.2; x0=0.75; y0=3.9; h=3.1
for i,(ic,when,t,d) in enumerate(cards):
    x=x0+i*(w+g)
    c=s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,Inches(x),Inches(y0),Inches(w),Inches(h)); c.adjustments[0]=0.07
    c.fill.solid(); c.fill.fore_color.rgb=TINT; c.line.fill.background(); c.shadow.inherit=False; c.name=f'Card {i+1}'
    chip=s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,Inches(x+0.3),Inches(y0+0.3),Inches(0.6),Inches(0.6)); chip.adjustments[0]=0.22
    chip.fill.solid(); chip.fill.fore_color.rgb=RGBColor(0xEB,0xEC,0xEE); chip.line.fill.background(); chip.shadow.inherit=False; chip.name=f'Icon bg {i+1}'
    s.shapes.add_picture(f'icon_{ic}.png',Inches(x+0.3),Inches(y0+0.3),Inches(0.6),Inches(0.6)).name=f'Icon {i+1}'
    tb(x+1.05,y0+0.45,w-1.3,0.3,when,13,True,MUT,f'Timing {i+1}')
    tb(x+0.3,y0+1.1,w-0.6,0.5,t,26,True,INK,f'Phase {i+1}')
    tb(x+0.3,y0+1.65,w-0.6,1.2,d,16,False,SEC,f'Description {i+1}')
prs.save('ai_pilot_slide1.pptx')
