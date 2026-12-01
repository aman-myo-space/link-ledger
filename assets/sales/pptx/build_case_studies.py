import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
F='Inter'
def C(h): return RGBColor.from_string(h)
INK,SEC,MUT,TEAL,TINT,LINE,DARK=C('181D27'),C('343E55'),C('717680'),C('2BBCCA'),C('F5F5F5'),C('E9EAEB'),C('0C0F12')
LOGO='/home/user/link-ledger/assets/myoperator-logo.png'
def build(d,out):
    prs=Presentation(); prs.slide_width=Inches(13.333); prs.slide_height=Inches(7.5)
    new=lambda: prs.slides.add_slide(prs.slide_layouts[6])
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
    def head(s,eye,title,tw=11.5,size=33):
        s.shapes.add_picture(LOGO,Inches(0.75),Inches(0.5),height=Inches(0.4)).name='Logo'
        shp(s,MSO_SHAPE.RECTANGLE,0.75,1.4,0.46,0.04,TEAL,name='Accent bar')
        tb(s,0.75,1.6,10,0.3,eye,14,True,SEC,'Eyebrow')
        if title: tb(s,0.75,1.95,tw,1.2,title,size,True,INK,'Title',spacing=1.05)
    def pic(s,name,x,y,sz,nm=None):
        p=s.shapes.add_picture(f'i_{name}.png',Inches(x),Inches(y),Inches(sz),Inches(sz))
        if nm: p.name=nm
    def card(s,x,y,w,h,icon,title,body,i):
        shp(s,MSO_SHAPE.ROUNDED_RECTANGLE,x,y,w,h,TINT,0.06,f'Card {i}')
        shp(s,MSO_SHAPE.ROUNDED_RECTANGLE,x+0.32,y+0.32,0.62,0.62,C('EBECEE'),0.22,f'Icon bg {i}')
        pic(s,icon,x+0.32,y+0.32,0.62,f'Icon {i}')
        tb(s,x+0.32,y+1.15,w-0.64,0.45,title,18,True,INK,f'Card title {i}')
        tb(s,x+0.32,y+1.65,w-0.64,1.5,body,15,False,SEC,f'Card text {i}',spacing=1.1)
    # cover
    s=new(); head(s,d['cover']['eyebrow'],d['cover']['title'],6.6,34)
    tb(s,0.75,4.25,6.2,0.9,d['cover']['sub'],16,False,SEC,'Subtitle',spacing=1.15)
    shp(s,MSO_SHAPE.RECTANGLE,0.75,5.75,6.6,0.01,LINE,name='Divider')
    for i,(a,b) in enumerate(d['cover']['stats']):
        x=0.75+i*2.25; tb(s,x,5.95,2.1,0.5,a,26,True,INK,f'Stat {i+1}'); tb(s,x,6.45,2.05,0.5,b,11,False,MUT,f'Stat label {i+1}')
    shp(s,MSO_SHAPE.OVAL,8.3,1.5,4.4,4.4,C('EAF8FA'),name='Ring')
    shp(s,MSO_SHAPE.OVAL,9.2,2.4,2.6,2.6,C('FFFFFF'),name='Centre'); pic(s,d['cover']['centre'],9.95,3.15,1.1,'Centre icon')
    for nm,(x,y) in zip(d['cover']['sats'],[(9.85,1.15),(12.2,3.35),(9.85,5.45)]):
        shp(s,MSO_SHAPE.OVAL,x,y,0.7,0.7,C('FFFFFF'),name='Satellite'); pic(s,nm,x+0.1,y+0.1,0.5,'Satellite icon')
    # problem + solution
    for key in ('problem','solution'):
        k=d[key]; s=new(); head(s,k['eyebrow'],k['title'])
        for i,(ic,t,b) in enumerate(k['cards']): card(s,0.75+i*4.01,3.6,3.81,3.1,ic,t,b,i+1)
    # flow
    k=d['flow']; s=new(); head(s,k['eyebrow'],k['title'])
    for i,(t,b) in enumerate(k['steps']):
        x=0.75+i*3.05; shp(s,MSO_SHAPE.ROUNDED_RECTANGLE,x,3.6,2.85,3.1,TINT,0.06,f'Card {i+1}')
        o=shp(s,MSO_SHAPE.OVAL,x+0.3,3.9,0.45,0.45,DARK,name=f'Number bg {i+1}')
        tf=o.text_frame; tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0; tf.vertical_anchor=MSO_ANCHOR.MIDDLE
        p=tf.paragraphs[0]; p.alignment=PP_ALIGN.CENTER; r=p.add_run(); r.text=str(i+1); r.font.size=Pt(14); r.font.bold=True; r.font.name=F; r.font.color.rgb=C('FFFFFF')
        tb(s,x+0.3,4.6,2.3,0.8,t,15,True,INK,f'Card title {i+1}'); tb(s,x+0.3,5.15,2.25,1.5,b,14,False,SEC,f'Card text {i+1}',spacing=1.1)
    # before/after
    k=d['ba']; s=new(); head(s,'Before and after',k['title'])
    tb(s,3.3,2.95,4,0.25,'BEFORE',11,True,MUT,'Before label'); tb(s,7.9,2.95,4,0.25,'WITH MYOPERATOR',11,True,MUT,'After label')
    for i,(a,b,c) in enumerate(k['rows']):
        y=3.3+i*0.72; shp(s,MSO_SHAPE.RECTANGLE,0.75,y,11.83,0.01,LINE,name=f'Row line {i+1}')
        tb(s,0.75,y+0.2,2.4,0.4,a,15,True,INK,f'Row label {i+1}'); tb(s,3.3,y+0.12,4.3,0.55,b,14,False,C('535862'),f'Before {i+1}')
        pic(s,'check_green',7.9,y+0.17,0.3,f'Check {i+1}'); tb(s,8.3,y+0.12,4.3,0.55,c,14,True,INK,f'After {i+1}')
    # results
    k=d['results']; s=new(); head(s,k['eyebrow'],k['title'])
    for i,(n,t) in enumerate(k['cards']):
        x=0.75+i*4.01; dk=(i==0); shp(s,MSO_SHAPE.ROUNDED_RECTANGLE,x,3.5,3.81,2.9,DARK if dk else TINT,0.06,f'Card {i+1}')
        tb(s,x+0.35,3.85,3,0.3,'THE RESULT',12,True,C('71D2DB') if dk else MUT,f'Label {i+1}')
        tb(s,x+0.35,4.25,3.3,1.2,n,54 if len(n)>5 and n!='30 sec' else 66,True,C('FFFFFF') if dk else INK,f'Number {i+1}')
        tb(s,x+0.35,5.5,3.2,0.8,t,16,False,C('C0C3CA') if dk else SEC,f'Caption {i+1}')
    # quote
    k=d['quote']; s=new(); head(s,'In their words','')
    tb(s,0.75,2.0,2,1.4,'“',110,True,TEAL,'Quote mark')
    tb(s,0.75,3.5,10.4,2.6,k['text'],26 if len(k['text'])>110 else 30,True,INK,'Quote',spacing=1.1)
    t=tb(s,0.75,6.4,10,0.4,k['who'],15,True,INK,'Attribution'); p=t.text_frame.paragraphs[0]; r=p.add_run(); r.text=k['role']; r.font.size=Pt(15); r.font.name=F; r.font.color.rgb=SEC
    prs.save(out)

CASES={}
CASES['munshi_financials']=dict(
 cover=dict(eyebrow='Case study · BFSI',title='Munshi Financials: 4x the outbound calls, with no extra callers.',sub='A Voice AI Agent makes the first call. Senior consultants only speak to partners who are ready to onboard.',stats=[('4x','outbound calls a day, from about 250 to 1,000+'),('5x','qualified leads escalated a day, about 10 to 50'),('90%','of consultant time spent on closing')],centre='phone_teal',sats=['filter_navy','msg_navy','trend_navy']),
 problem=dict(eyebrow='The problem · Munshi Financials',title='Partner outreach depended on manual calling.',cards=[('phone_navy','About 250 calls a day','A team of 5 to 7 made about 50 calls per consultant per day, in work hours only.'),('clock_navy','Screening ate the day','Senior consultants spent up to 80% of their day, 4 to 6 hours, qualifying leads.'),('x_navy','Scaling meant hiring','Pan-India reach needed 5x the calls. More headcount meant higher cost with no guaranteed gain in conversion.')]),
 solution=dict(eyebrow='What the AI agent does',title='A Voice AI Agent makes the first call, around the clock.',cards=[('phone_navy','Verifies and asks consent','Confirms who it is speaking to, asks for two minutes, then introduces the business.'),('filter_navy','Qualifies intent','Asks screening questions and tags high-intent partners for the team.'),('msg_navy','Sends the rate card','Interested partners get the rate card on WhatsApp before a consultant calls.')]),
 flow=dict(eyebrow='How one call is handled',title='From first dial to a partner ready to close.',steps=[('Identity check','The agent confirms it is speaking to the right person.'),('Consent','It asks for two minutes before it pitches.'),('Qualification','Screening questions separate high-intent partners from the rest.'),('Handover','Rate card goes out on WhatsApp. A consultant calls the best fits.')]),
 ba=dict(title='What changed for the calling team.',rows=[('Outbound calls','About 250 a day, work hours only','1,000+ a day, 24/7'),('Lead conversion','About 5% with manual filtering','12% with automated screening'),('Average call','5 minutes, with repeated FAQs','1.5 minutes, verification and qualification'),('Consultant time','80% on screening','90% on closing high-intent leads'),('Onboarding cycle','60 to 90 days','35 to 45 days')]),
 results=dict(eyebrow='Results · as reported by Munshi Financials',title='More partners reached, fewer hours spent screening.',cards=[('4x','outbound calls a day, with no new callers hired'),('5x','qualified leads escalated a day, about 10 to 50'),('90%','of consultant time back for closing')]),
 quote=dict(text='Automating the first stage of outreach with MyOperator’s AI-powered calling agent helped us scale without compromising quality.',who='Munshi Financials',role=''))
CASES['davaindia']=dict(
 cover=dict(eyebrow='Case study · Healthcare',title='DavaIndia: the CEO gets two hours a day back.',sub='An AI Receptionist screens every inbound call and puts through only the ones that matter.',stats=[('2 hrs','reclaimed by the CEO every day'),('93%','less manual call screening for the PA'),('98%','AI routing accuracy')],centre='phone_teal',sats=['shield_navy','users_navy','clock_navy']),
 problem=dict(eyebrow='The problem · DavaIndia',title='One phone line, six kinds of callers.',cards=[('phone_navy','80 to 120 calls a day','Family, vendors, patients, franchisees, job seekers and spam all reached the same line.'),('clock_navy','4 hours of screening','The CEO’s PA spent about half the workday asking callers why they were calling.'),('x_navy','No record of calls','Nobody could see why a call was rejected, missed or routed.')]),
 solution=dict(eyebrow='What the AI agent does',title='An AI Receptionist acts as the gatekeeper.',cards=[('users_navy','Knows who is calling','Checks each number against a known-contact list and fast-tracks personal contacts.'),('filter_navy','Asks why they called','Sorts unknown callers into six business intents.'),('msg_navy','Routes and reports','Transfers priority calls, alerts the PA on WhatsApp for vendors and franchisees, and politely ends job enquiries.')]),
 flow=dict(eyebrow='How one call is handled',title='Every caller is identified, sorted and recorded.',steps=[('Call arrives','The AI Receptionist answers on the CEO’s line.'),('Identify','Known contacts go straight through.'),('Classify','Unknown callers are asked why they are calling.'),('Route and log','A WhatsApp summary goes to the PA after every screened call.')]),
 ba=dict(title='What changed for the CEO’s office.',rows=[('Call screening','Manual, 3 to 4 hours of PA time','Rule-based screening for every caller'),('CEO interruptions','50+ a day from non-critical or spam calls','None from unverified or spam callers'),('Data capture','Incomplete manual notes','Structured WhatsApp summary after each call'),('Routing speed','5-minute delay to check intent','Instant for known contacts'),('PA workload','4 hours of screening a day','Under 15 minutes reviewing summaries')]),
 results=dict(eyebrow='Results · as reported by DavaIndia',title='A protected phone line and a free PA.',cards=[('2 hrs','reclaimed by the CEO every day'),('93%','less manual effort for the PA'),('98%','AI routing accuracy')]),
 quote=dict(text='With MyOperator’s AI Receptionist, only conversations that require the CEO’s attention reach his line, but other calls still receive a professional first response.',who='DavaIndia',role=''))
CASES['value_one']=dict(
 cover=dict(eyebrow='Case study · Services',title='Value One doubled lead capture by replying first.',sub='A WhatsApp Chat AI Agent and smart IVR acknowledge, qualify and route every enquiry.',stats=[('2x','lead capture'),('50%','faster response time'),('30-40%','fewer missed calls')],centre='msg_teal',sats=['phone_navy','filter_navy','trend_navy']),
 problem=dict(eyebrow='The problem · Value One',title='High-intent leads waited hours for a reply.',cards=[('clock_navy','Slow replies','Messages that arrived in meetings, after hours and at weekends went unanswered for hours.'),('x_navy','Thin context','Enquiries came in without detail, so qualifying took many back-and-forths.'),('users_navy','Manual routing','Every enquiry needed a person to decide between sales, support and partnerships.')]),
 solution=dict(eyebrow='What the AI agent does',title='A Chat AI Agent replies first. Smart IVR does the same on calls.',cards=[('msg_navy','Instant WhatsApp reply','Greets the prospect and offers options: product info, pricing, timelines, partnerships or the sales team.'),('filter_navy','Captures the details','Collects company, requirement, contact preference, timeline and budget before any handover.'),('phone_navy','Smart IVR for callers','Callers answer the same questions and reach the right team based on intent.')]),
 flow=dict(eyebrow='How one enquiry is handled',title='Every enquiry is acknowledged, qualified and routed.',steps=[('Prospect writes','A WhatsApp message arrives, at any hour.'),('Agent replies','An instant reply offers clear options.'),('Details captured','Company, need, timeline and budget are collected.'),('Routed with context','Sales, support or partnerships get the lead with the answers attached.')]),
 ba=dict(title='What changed for the sales team.',rows=[('Response time','Hours on weekdays, up to 48 at weekends','Instant automated reply on WhatsApp'),('Lead capture','Leads lost after hours and with partial context','2x more qualified leads captured'),('Missed calls','High, from long waiting queues','30 to 40% lower with smart IVR'),('Routing','Manual triage, some misrouting','Automatic routing by intent'),('Visibility','Data split across WhatsApp, calls and email','One dashboard with real-time tracking')]),
 results=dict(eyebrow='Results · as reported by Value One',title='More leads captured, fewer calls missed.',cards=[('2x','lead capture'),('50%','faster response time'),('30-40%','fewer missed calls')]),
 quote=dict(text='MyOperator completely transformed our communication ecosystem. The impact was immediate: we cut missed calls by up to 40%, reduced our response times by 50%, and doubled our lead capture.',who='The Management Team',role=', Value One'))
CASES['swami_rupeshwaranand_ashram']=dict(
 cover=dict(eyebrow='Case study · Services',title='Swami Rupeshwaranand Ashram: quotes in 30 seconds, not two days.',sub='A Chat AI Agent trained on the ashram’s website and prices handles booking enquiries.',stats=[('30 sec','to a quote, from 24 to 48 hours'),('70-80%','of volunteer time reclaimed'),('24/7','coverage in any time zone')],centre='msg_teal',sats=['clock_navy','filter_navy','users_navy']),
 problem=dict(eyebrow='The problem · Swami Rupeshwaranand Ashram',title='Volunteers spent the day repeating the same answers.',cards=[('clock_navy','Up to 80% of the day','Pricing, availability and package questions took most of the volunteers’ time.'),('phone_navy','24 to 48 hour quotes','Price depended on ritual, place and group size, so every quote was worked out by hand.'),('x_navy','Devotees abroad missed','Calls from other time zones went unanswered outside 9 AM to 6 PM IST.')]),
 solution=dict(eyebrow='What the AI agent does',title='A Chat AI Agent quotes and qualifies every enquiry.',cards=[('filter_navy','Captures booking details','Asks the ritual, location, group size and preferred dates.'),('msg_navy','Quotes instantly','Works out the price from the answers and shows a full breakdown.'),('users_navy','Hands over bookings','Volunteers only see enquiries with confirmed details and payment receipts.')]),
 flow=dict(eyebrow='How one enquiry is handled',title='From first message to a booking-ready request.',steps=[('Devotee writes','An enquiry arrives from any time zone.'),('Agent asks','Ritual, location, group size and dates.'),('Price shown','A full breakdown arrives in about 30 seconds.'),('Volunteer confirms','Only the final booking needs a person.')]),
 ba=dict(title='What changed for the volunteers.',rows=[('Quote response','24 to 48 hours, worked out by hand','30 seconds, automatic pricing'),('Time on calls','70 to 80% of the day','About 10% of the day'),('Enquiry quality','Mixed intent, screened by hand','Booking-ready enquiries only'),('Availability','9 AM to 6 PM IST','24/7, any time zone'),('Follow-up','Every enquiry needed a callback','Only final booking confirmations')]),
 results=dict(eyebrow='Results · as reported by the ashram',title='Faster quotes, more time for the work that matters.',cards=[('30 sec','to a quote, from up to 48 hours'),('70-80%','of volunteer time reclaimed'),('24/7','global availability')]),
 quote=dict(text='Implementing MyOperator was an absolute game-changer. MyOperator didn’t just give us a communication tool; they gave us our time back.',who='Administration Team',role=', Swami Rupeshwaranand Ashram'))
if __name__=='__main__':
    for k,v in CASES.items(): build(v,f'case_{k}.pptx')
