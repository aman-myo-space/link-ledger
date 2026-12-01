from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
F='Inter'
def C(h): return RGBColor.from_string(h)
INK,SEC,MUT,TEAL,TINT,LINE,DARK,GREEN=C('181D27'),C('343E55'),C('717680'),C('2BBCCA'),C('F5F5F5'),C('E9EAEB'),C('0C0F12'),C('067647')
LOGO='/home/user/link-ledger/assets/myoperator-logo.png'
prs=Presentation(); prs.slide_width=Inches(13.333); prs.slide_height=Inches(7.5)
def new(): return prs.slides.add_slide(prs.slide_layouts[6])
def tb(s,x,y,w,h,text,size,bold=False,color=INK,name=None,align=None,spacing=None):
    t=s.shapes.add_textbox(Inches(x),Inches(y),Inches(w),Inches(h)); f=t.text_frame; f.word_wrap=True
    f.margin_left=f.margin_right=f.margin_top=f.margin_bottom=0
    p=f.paragraphs[0]; r=p.add_run(); r.text=text; r.font.size=Pt(size); r.font.bold=bold; r.font.name=F; r.font.color.rgb=color
    if align: p.alignment=align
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
def head(s,eye,title,tw=11.5,size=33):
    s.shapes.add_picture(LOGO,Inches(0.75),Inches(0.5),height=Inches(0.4)).name='Logo'
    shp(s,MSO_SHAPE.RECTANGLE,0.75,1.4,0.46,0.04,TEAL,name='Accent bar')
    tb(s,0.75,1.6,10,0.3,eye,14,True,SEC,'Eyebrow')
    if title: tb(s,0.75,1.95,tw,1.2,title,size,True,INK,'Title',spacing=1.05)
def pic(s,name,x,y,sz,nm=None):
    p=s.shapes.add_picture(f'i_{name}.png',Inches(x),Inches(y),Inches(sz),Inches(sz))
    if nm: p.name=nm
def card(s,x,y,w,h,icon,title,body,i,ts=18):
    shp(s,MSO_SHAPE.ROUNDED_RECTANGLE,x,y,w,h,TINT,0.06,f'Card {i}')
    shp(s,MSO_SHAPE.ROUNDED_RECTANGLE,x+0.32,y+0.32,0.62,0.62,C('EBECEE'),0.22,f'Icon bg {i}')
    pic(s,icon,x+0.32,y+0.32,0.62,f'Icon {i}')
    tb(s,x+0.32,y+1.15,w-0.64,0.45,title,ts,True,INK,f'Card title {i}')
    tb(s,x+0.32,y+1.65,w-0.64,1.5,body,15,False,SEC,f'Card text {i}',spacing=1.1)
# 1 cover
s=new(); head(s,'Case study · Hospitality','Aditya Hospitality: more direct bookings, with no extra front-desk staff.',6.6,34)
tb(s,0.75,4.1,6.2,0.9,'Hotel Maharaja Inn answers every booking call with a Voice AI Agent and follows up on WhatsApp.',16,False,SEC,'Subtitle',spacing=1.15)
ln=shp(s,MSO_SHAPE.RECTANGLE,0.75,5.75,6.6,0.01,LINE,name='Divider')
for i,(a,b) in enumerate([('50%','higher direct booking conversions'),('80%','of inbound enquiries automated'),('24/7','guest coverage, any hour')]):
    x=0.75+i*2.25; tb(s,x,5.95,2.1,0.5,a,26,True,INK,f'Stat {i+1}'); tb(s,x,6.45,2.0,0.5,b,11,False,MUT,f'Stat label {i+1}')
shp(s,MSO_SHAPE.OVAL,8.3,1.5,4.4,4.4,C('EAF8FA'),name='Ring')
shp(s,MSO_SHAPE.OVAL,9.2,2.4,2.6,2.6,C('FFFFFF'),name='Centre'); pic(s,'phone_teal',9.95,3.15,1.1,'Centre icon')
for nm,x,y in [('clock_navy',9.85,1.15),('msg_navy',12.2,3.35),('users_navy',9.85,5.45)]:
    shp(s,MSO_SHAPE.OVAL,x,y,0.7,0.7,C('FFFFFF'),name='Satellite'); pic(s,nm,x+0.1,y+0.1,0.5,'Satellite icon')
# 2 problem
s=new(); head(s,'The problem · Hotel Maharaja Inn','Booking calls arrived exactly when the front desk was busiest.')
cols=[('clock_navy','Peak-hour clash','Check-out at 10 AM and check-in at 11 AM kept reception with guests in person. Calls and messages went unanswered.'),('phone_navy','15-minute enquiries','Each booking enquiry needed a receptionist to check availability, quote prices and explain amenities.'),('x_navy','Lost and inconsistent','Missed calls got no follow-up, so guests booked elsewhere. Answers on rooms and policies changed with who picked up.')]
for i,(ic,t,b) in enumerate(cols): card(s,0.75+i*4.01,3.6,3.81,3.1,ic,t,b,i+1)
# 3 solution
s=new(); head(s,'What the AI agent does','A Voice AI Agent answers the call. WhatsApp catches the rest.')
cols=[('phone_navy','Voice AI Agent','Greets every caller and answers room, price and amenity questions instantly, at any hour.'),('msg_navy','WhatsApp follow-up','Every call, answered or missed, triggers a WhatsApp message with room options, prices and a booking link.'),('users_navy','Reception keeps control','Existing reservations, group and corporate calls go to the receptionist with the caller context.')]
for i,(ic,t,b) in enumerate(cols): card(s,0.75+i*4.01,3.6,3.81,3.1,ic,t,b,i+1)
# 4 flow
s=new(); head(s,'How one call is handled','Every call ends with an answer or a person who has the context.')
steps=[('Guest calls','Hears a welcome menu: room booking, existing reservation, restaurant and amenities.'),('AI answers','Room availability, prices and amenities, instantly and at any hour.'),('Reception steps in','Reservations, group, corporate and complex questions reach a person with context.'),('WhatsApp follows up','Room options with images, price, location and a direct booking link.')]
for i,(t,b) in enumerate(steps):
    x=0.75+i*3.05; shp(s,MSO_SHAPE.ROUNDED_RECTANGLE,x,3.6,2.85,3.1,TINT,0.06,f'Card {i+1}')
    o=shp(s,MSO_SHAPE.OVAL,x+0.3,3.9,0.45,0.45,DARK,name=f'Number bg {i+1}')
    tf=o.text_frame; tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0; tf.vertical_anchor=MSO_ANCHOR.MIDDLE
    p=tf.paragraphs[0]; p.alignment=PP_ALIGN.CENTER; r=p.add_run(); r.text=str(i+1); r.font.size=Pt(14); r.font.bold=True; r.font.name=F; r.font.color.rgb=C('FFFFFF')
    tb(s,x+0.3,4.6,2.3,0.8,t,15,True,INK,f'Card title {i+1}'); tb(s,x+0.3,5.15,2.25,1.5,b,14,False,SEC,f'Card text {i+1}',spacing=1.1)
# 5 before/after
s=new(); head(s,'Before and after','What changed at the front desk.')
tb(s,3.3,2.95,4,0.25,'BEFORE',11,True,MUT,'Before label'); tb(s,7.9,2.95,4,0.25,'WITH MYOPERATOR',11,True,MUT,'After label')
rows=[('Peak-hour calls','Missed while staff attend to guests in person','Answered instantly by the Voice AI Agent'),('Routine enquiries','All handled live by the front desk','80% of inbound enquiries automated'),('Missed calls','No follow-up, enquiry lost','Instant WhatsApp with room details and booking link'),('Consistency','Varied with the staff member on duty','Same answers for every caller'),('After hours','Late-night calls missed','24/7 coverage for booking enquiries')]
for i,(a,b,c) in enumerate(rows):
    y=3.3+i*0.72; shp(s,MSO_SHAPE.RECTANGLE,0.75,y,11.83,0.01,LINE,name=f'Row line {i+1}')
    tb(s,0.75,y+0.2,2.4,0.4,a,15,True,INK,f'Row label {i+1}'); tb(s,3.3,y+0.2,4.4,0.4,b,14,False,C('535862'),f'Before {i+1}')
    pic(s,'check_green',7.9,y+0.17,0.3,f'Check {i+1}'); tb(s,8.3,y+0.2,4.3,0.5,c,14,True,INK,f'After {i+1}')
# 6 results
s=new(); head(s,'Results · as reported by Aditya Hospitality','More bookings, less routine call work.')
res=[('50%','higher direct booking conversions',True),('80%','of inbound enquiries automated',False),('24/7','guest interaction, with no added staffing',False)]
for i,(n,t,d) in enumerate(res):
    x=0.75+i*4.01; shp(s,MSO_SHAPE.ROUNDED_RECTANGLE,x,3.3,3.81,3.0,DARK if d else TINT,0.06,f'Card {i+1}')
    tb(s,x+0.35,3.65,3,0.3,'THE RESULT',12,True,C('71D2DB') if d else MUT,f'Label {i+1}')
    tb(s,x+0.35,4.05,3.3,1.2,n,66,True,C('FFFFFF') if d else INK,f'Number {i+1}')
    tb(s,x+0.35,5.35,3.2,0.8,t,16,False,C('C0C3CA') if d else SEC,f'Caption {i+1}')
# 7 quote
s=new(); head(s,'In their words','')
tb(s,0.75,2.0,2,1.4,'“',110,True,TEAL,'Quote mark')
tb(s,0.75,3.5,10.4,2.2,'Our goal was never to replace the personal touch but to ensure no guest inquiry went unanswered.',32,True,INK,'Quote',spacing=1.1)
t=tb(s,0.75,5.9,9,0.4,'Sneh Chhabra',15,True,INK,'Attribution'); p=t.text_frame.paragraphs[0]; r=p.add_run(); r.text=', Owner, Aditya Hospitality'; r.font.size=Pt(15); r.font.name=F; r.font.color.rgb=SEC
prs.save('aditya_case_study.pptx')
