from kit import *
def card(s,x,y,w,h,icon,title,body,i,ts=18,bs=14):
    rect(s,x,y,w,h,TINT,0.06,f'Card {i}'); rect(s,x+0.32,y+0.32,0.62,0.62,C('EBECEE'),0.22,f'Icon bg {i}'); pic(s,icon,x+0.32,y+0.32,0.62,f'Icon {i}')
    tb(s,x+0.32,y+1.15,w-0.64,0.45,title,ts,True,INK,f'Card title {i}'); tb(s,x+0.32,y+1.65,w-0.64,1.5,body,bs,False,SEC,f'Card text {i}',spacing=1.1)
def chip(s,x,y,n,name,sz=0.45,fs=14):
    o=shp(s,MSO_SHAPE.OVAL,x,y,sz,sz,DARK,name=name); tf=o.text_frame; tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0; tf.vertical_anchor=MSO_ANCHOR.MIDDLE
    p=tf.paragraphs[0]; p.alignment=PP_ALIGN.CENTER; r=p.add_run(); r.text=str(n); r.font.size=Pt(fs); r.font.bold=True; r.font.name=F; r.font.color.rgb=WHITE
def foot(s,t): tb(s,0.75,7.12,11.8,0.25,t,10,False,MUT,'Footnote')
p=new_prs()
# 1 cover
s=slide(p); head(s,'Deck · Business AI Operator','Business AI Operator: what you are buying.',6.6,34)
tb(s,0.75,3.9,6.2,0.9,'A managed AI team for your calls and WhatsApp, not just an AI agent.',16,False,SEC,'Subtitle',spacing=1.15)
line(s,0.75,5.75,6.6,'Divider')
for i,(a,b) in enumerate([('12,000+','businesses run on MyOperator'),('15 years','of licensed telephony'),('1','dedicated AI Agent Manager per plan')]):
    x=0.75+i*2.25; tb(s,x,5.95,2.1,0.5,a,24,True,INK,f'Stat {i+1}'); tb(s,x,6.45,2.05,0.5,b,11,False,MUT,f'Stat label {i+1}')
shp(s,MSO_SHAPE.OVAL,8.3,1.5,4.4,4.4,C('EAF8FA'),name='Ring'); shp(s,MSO_SHAPE.OVAL,9.2,2.4,2.6,2.6,WHITE,name='Centre'); pic(s,'users_navy',9.95,3.15,1.1,'Centre icon')
for nm,(x,y) in zip(['phone_navy','msg_navy','activity_navy'],[(9.85,1.15),(12.2,3.35),(9.85,5.45)]):
    shp(s,MSO_SHAPE.OVAL,x,y,0.7,0.7,WHITE,name='Satellite'); pic(s,nm,x+0.1,y+0.1,0.5,'Satellite icon')
# 2 problem
s=slide(p); head(s,'The problem','Growth should not need a bigger call team.',size=32)
cs=[('phone_navy','Calls outgrow the team','Munshi Financials was capped near 250 outbound calls a day by a team of 5 to 7.'),('clock_navy','Repeat questions','At Swami Rupeshwaranand Ashram, up to 80% of volunteers’ time went on the same answers.'),('x_navy','Leads wait for a reply','At Value One, WhatsApp enquiries went unanswered for hours, so buyers moved on.')]
for i,(ic,t,b) in enumerate(cs): card(s,0.75+i*4.01,3.0,3.81,3.1,ic,t,b,i+1)
foot(s,'From MyOperator case studies, as reported by each customer.')
# 3 AI team
s=slide(p); head(s,'What an AI team is','Three roles work as one team.',size=32)
cs=[('phone_navy','Voice AI Agent','Answers and makes calls in your business’s own voice, and hands over to a person when judgment is needed.'),('msg_navy','Chat AI Agent','Replies on WhatsApp at any hour, qualifies enquiries and routes them with the full chat attached.'),('users_navy','AI Agent Manager','A human expert who builds, trains and improves the agents so they keep working as your business changes.')]
for i,(ic,t,b) in enumerate(cs): card(s,0.75+i*4.01,3.0,3.81,3.1,ic,t,b,i+1)
foot(s,'Your own team works in the same dashboard: one unified view of AI and human conversations.')
# 4 why managed
s=slide(p); head(s,'Why managed','Every team needs a manager. Your AI team too.',size=32)
rect(s,0.75,3.0,5.8,3.6,DARK,0.05,'Statement card'); tb(s,1.1,3.35,5.1,0.3,'THE RISK',11,True,C('71D2DB'),'Risk label')
tb(s,1.1,3.7,5.1,2.7,'AI agents are not set and forget. Business conversations change, and without continuous optimization, performance declines.',24,True,WHITE,'Risk text',spacing=1.15)
rect(s,6.75,3.0,5.83,3.6,TINT,0.05,'Answer card'); tb(s,7.1,3.35,5.1,0.3,'THE ANSWER',11,True,MUT,'Answer label')
tb(s,7.1,3.7,5.1,1.6,'Every Business AI Operator plan comes with a dedicated AI Agent Manager: a human expert who knows how to build, train and optimize AI agents for real business conversations.',17,True,INK,'Answer text',spacing=1.15)
tb(s,7.1,5.6,5.1,0.8,'Your AI agents are your AI team. Every team needs a manager.',14,False,SEC,'Answer note',spacing=1.1)
# 5 what manager does
s=slide(p); head(s,'What the AI Manager does','A fully managed AI team, run for you.',size=32)
cs=[('wrench_navy','Builds and deploys','Sets agents up from scratch, configured to your actual conversations and use cases.'),('activity_navy','Monitors and refines','Catches drops, fixes flows and improves resolution rates before they become problems.'),('file_navy','Reports and recommends','Monthly reviews on what is working, what has changed and what to do next.')]
for i,(ic,t,b) in enumerate(cs): card(s,0.75+i*4.01,3.0,3.81,3.1,ic,t,b,i+1)
foot(s,'You do not configure anything. We run the operation.')
# 6 never touch
s=slide(p); head(s,'What your team never has to touch','We build and run it. You share context and approve.',size=32)
rect(s,0.75,3.0,5.8,3.7,TINT,0.05,'We handle card'); tb(s,1.1,3.3,5.1,0.3,'WE HANDLE',11,True,MUT,'We label')
tb(s,1.1,3.7,5.1,2.9,'Building the agent in production\nConnecting your CRM and business systems\nTesting on real customer scenarios\nMonitoring live conversations\nTuning guardrails and responses\nMonthly performance reports',15,False,INK,'We list',spacing=1.3)
rect(s,6.75,3.0,5.83,3.7,TINT,0.05,'You provide card'); tb(s,7.1,3.3,5.1,0.3,'YOU PROVIDE',11,True,MUT,'You label')
tb(s,7.1,3.7,5.1,2.9,'Call recordings or chat samples\nBusiness goals and success measures\nA decision-maker and one contact\nFeedback on designs within 24 to 48 hours\nTest data and system access\nFinal sign-off at go-live',15,False,INK,'You list',spacing=1.3)
foot(s,'From the AI Pilot journey: what MyOperator does and what the customer shares.')
# 7 pricing
s=slide(p); head(s,'Pricing','One plan, scoped to your use case, volume and complexity.',size=28)
cs=[('filter_navy','Use case','Which journeys the agents cover, on voice, chat or both, and how many agents that takes.'),('trend_navy','Volume','Calls and chats a month. Volume sets the AI capacity in the plan.'),('wrench_navy','Complexity','Integrations, languages, handover rules and the engineering effort to build them.')]
for i,(ic,t,b) in enumerate(cs): card(s,0.75+i*4.01,3.0,3.81,2.75,ic,t,b,i+1)
rect(s,0.75,5.9,11.83,0.95,DARK,0.08,'Included strip'); tb(s,1.05,6.0,2.5,0.25,'INCLUDED IN AI TEAM',10,True,C('71D2DB'),'Included label')
tb(s,1.05,6.27,11.3,0.55,'10 users + Voice and Chat AI agents + AI Agent Manager + engineer-led agent building + performance optimization + unified AI and human dashboard + priority support',12,True,WHITE,'Included text',spacing=1.05)
foot(s,'No fixed price: the plan is custom scoped. Meta charges are additional. Plans are billed yearly, GST applicable.')
# 8 proof
s=slide(p); head(s,'Proof from live customers','Five live AI deployments, with reported results.',size=32)
tb(s,0.75,2.85,3.2,0.25,'CUSTOMER',10,True,MUT,'H1'); tb(s,4.0,2.85,4,0.25,'WHAT THE AI DOES',10,True,MUT,'H2'); tb(s,8.6,2.85,4,0.25,'RESULT',10,True,MUT,'H3')
rows=[('Aditya Hospitality','Voice AI Agent and WhatsApp for booking enquiries','50% higher direct booking conversions'),('Munshi Financials','Voice AI Agent for partner outreach','4x outbound calls a day'),('DavaIndia','AI Receptionist screening the CEO’s calls','2 hours a day back for the CEO'),('Value One','Chat AI Agent and smart IVR for enquiries','2x lead capture'),('Swami Rupeshwaranand Ashram','Chat AI Agent for pricing and bookings','Quotes in 30 seconds, from 24 to 48 hours')]
for i,(a,b,c) in enumerate(rows):
    y=3.15+i*0.7; line(s,0.75,y,11.83,f'Row line {i+1}'); tb(s,0.75,y+0.2,3.2,0.4,a,14,True,INK,f'Customer {i+1}'); tb(s,4.0,y+0.12,4.4,0.5,b,12,False,C('535862'),f'Does {i+1}',spacing=1.05); tb(s,8.6,y+0.12,4.0,0.5,c,13,True,INK,f'Result {i+1}',spacing=1.05)
foot(s,'Results as reported by each customer. Customer logos approved for use as these deployments are live.')
# 9 next step
s=slide(p); head(s,'How you start','From first demo to a live AI team.',size=32)
steps=[('Custom demo','A 30-minute walkthrough tailored to your use case, in a sandbox.'),('AI pilot','Your agent is built from your real conversations and tested on live traffic.'),('10-day live test','Scored against agreed gates, with a clear go, fix or stop decision.'),('Go live','Production deployment with your AI Agent Manager running it.')]
for i,(t,b) in enumerate(steps):
    x=0.75+i*3.05; rect(s,x,3.0,2.85,3.1,TINT,0.06,f'Card {i+1}'); chip(s,x+0.3,3.3,i+1,f'Number {i+1}')
    tb(s,x+0.3,4.0,2.3,0.4,t,16,True,INK,f'Card title {i+1}'); tb(s,x+0.3,4.5,2.25,1.5,b,13,False,SEC,f'Card text {i+1}',spacing=1.1)
foot(s,'Timelines vary with data availability and how quickly your team reviews.')
p.save('deck_business_ai_operator.pptx')
