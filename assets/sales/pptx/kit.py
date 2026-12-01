from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
F='Inter'
def C(h): return RGBColor.from_string(h)
INK,SEC,MUT,TEAL,TINT,LINE,DARK=C('181D27'),C('343E55'),C('717680'),C('2BBCCA'),C('F5F5F5'),C('E9EAEB'),C('0C0F12')
WHITE=C('FFFFFF')
LOGO='/home/user/link-ledger/assets/myoperator-logo.png'
def new_prs():
    p=Presentation(); p.slide_width=Inches(13.333); p.slide_height=Inches(7.5); return p
def slide(p): return p.slides.add_slide(p.slide_layouts[6])
def tb(s,x,y,w,h,text,size,bold=False,color=INK,name=None,spacing=None):
    t=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)); f=t.text_frame; f.word_wrap=True
    f.margin_left=f.margin_right=f.margin_top=f.margin_bottom=0
    p=f.paragraphs[0]; r=p.add_run(); r.text=text; r.font.size=Pt(size); r.font.bold=bold; r.font.name=F; r.font.color.rgb=color
    if spacing: p.line_spacing=spacing
    if name: t.name=name
    return t
def shp(s,kind,x,y,w,h,fill,rad=None,name=None):
    o=s.shapes.add_shape(kind,Inches(x),Inches(y),Inches(w),Inches(h))
    if rad is not None: o.adjustments[0]=rad
    o.fill.solid(); o.fill.fore_color.rgb=fill; o.line.fill.background(); o.shadow.inherit=False
    for e in o._element.iter('{http://schemas.openxmlformats.org/drawingml/2006/main}effectRef'): e.set('idx','0')
    if name: o.name=name
    return o
def rect(s,x,y,w,h,fill,rad=0.06,name=None): return shp(s,MSO_SHAPE.ROUNDED_RECTANGLE,x,y,w,h,fill,rad,name)
def line(s,x,y,w,name=None): return shp(s,MSO_SHAPE.RECTANGLE,x,y,w,0.01,LINE,name=name)
def pic(s,name,x,y,sz,nm=None):
    p=s.shapes.add_picture(f'i_{name}.png',Inches(x),Inches(y),Inches(sz),Inches(sz))
    if nm: p.name=nm
def head(s,eye,title,tw=11.8,size=33,ty=1.75):
    s.shapes.add_picture(LOGO,Inches(0.75),Inches(0.45),height=Inches(0.4)).name='Logo'
    shp(s,MSO_SHAPE.RECTANGLE,0.75,1.2,0.46,0.04,TEAL,name='Accent bar')
    tb(s,0.75,1.4,10,0.3,eye,14,True,SEC,'Eyebrow')
    if title: tb(s,0.75,ty,tw,0.8,title,size,True,INK,'Title',spacing=1.05)
