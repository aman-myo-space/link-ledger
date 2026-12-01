from kit import *
# ---------- TCO battlecard ----------
p=new_prs(); s=slide(p)
head(s,'Battlecard · Managed AI Team vs DIY','What six months of DIY really costs.',size=30)
for x,w,t in zip([0.75,3.35,7.2],[2.5,3.7,1.8],['COST LINE','WHAT DIY NEEDS (ASSUMED)','6-MONTH COST']): tb(s,x,2.55,w,0.25,t,11,True,MUT,'Header')
rows=[('Engineer time','5 hours a week for 26 weeks, 130 hours','₹1,95,000'),('Platform and API usage','10,000 minutes a month at about US$0.13 a minute','₹6,84,000'),('Monitoring','AI expert, 4 hours a week, 104 hours','₹2,60,000'),('Error recovery','2 incidents a month, 6 hours each, 72 hours','₹1,08,000')]
for i,(a,b,c) in enumerate(rows):
    y=2.85+i*0.62; line(s,0.75,y,8.35,f'Row line {i+1}'); tb(s,0.75,y+0.17,2.5,0.4,a,13,True,INK,f'Row label {i+1}'); tb(s,3.35,y+0.12,3.7,0.5,b,12,False,C('535862'),f'Assumption {i+1}',spacing=1.05); tb(s,7.2,y+0.17,1.8,0.4,c,14,True,INK,f'Cost {i+1}')
line(s,0.75,5.33,8.35,'Total line'); tb(s,0.75,5.5,2.5,0.4,'DIY total',15,True,INK,'Total label'); tb(s,3.35,5.52,3.7,0.4,'306 hours of staff time plus usage',12,False,C('535862'),'Total note'); tb(s,7.2,5.5,1.9,0.4,'about ₹12.5 lakh',15,True,INK,'Total')
rect(s,9.45,2.55,3.13,3.4,DARK,0.07,'Managed card')
tb(s,9.7,2.75,2.7,0.25,'MYOPERATOR MANAGED FEE',11,True,C('71D2DB'),'Managed label')
tb(s,9.7,3.1,2.7,0.9,'Customer scoped',26,True,WHITE,'Managed fee',spacing=1.0)
tb(s,9.7,4.1,2.7,0.25,'COVERED INSIDE THE FEE',10,True,C('71D2DB'),'Covered label')
tb(s,9.7,4.4,2.7,1.5,'Build and engineering\nPlatform and API usage\nMonitoring by a named AI Manager\nError recovery and fixes',12,False,C('C0C3CA'),'Covered list',spacing=1.2)
for i,(lab,txt) in enumerate([('REFRAME','Every line on the left sits inside the managed fee. Scope it against your own volume.'),('ASSUMPTIONS, PENDING APPROVAL','10,000 minutes a month. Engineer ₹1,500 an hour. AI expert ₹2,500 an hour. US$1 = ₹88.'),('ASK','How many engineer hours a week can you give to keeping a voice agent working?')]):
    x=0.75+i*3.97; rect(s,x,6.15,3.77,0.85,TINT,0.1,f'Strip {i+1}'); tb(s,x+0.2,6.23,3.4,0.2,lab,10,True,MUT,f'Strip label {i+1}'); tb(s,x+0.2,6.45,3.4,0.5,txt,11,True,INK,f'Strip text {i+1}',spacing=1.05)
tb(s,0.75,7.12,12,0.25,'Platform rate: bundled US$0.06 a minute plus US$0.02 platform fee, plus India mobile telephony US$0.0496 a minute. Published rates, to verify before use.',9,False,MUT,'Footnote')
p.save('battlecard_managed_vs_diy_tco.pptx')
# ---------- Chat AI objection handler ----------
p=new_prs(); s=slide(p)
head(s,'Battlecard · Chat AI Agent','Chat AI Agent: Objection Handler',size=30)
cards=[('“It’s too expensive.”','Size it to your lead volume, then set the price against the leads you lose now.','“How many WhatsApp leads go unanswered each day?”'),
('“We already use Interakt or Wati.”','A flow only replies to what it was built for. A Chat AI Agent answers free text.','“What happens when a customer types outside the menu?”'),
('“I don’t want a chatbot, I want AI.”','Agreed. A menu bot is not what we sell. The agent reads free text and replies in context.','“What do customers ask that a menu can’t answer?”'),
('“We don’t need this right now.”','Don’t push. Look at last night’s unanswered WhatsApp messages together.','“How many leads wrote after hours and got no reply?”'),
('“My team replies on WhatsApp.”','Let the agent send the first reply and answer routine questions. Your team keeps the deals.','“How many leads a day, and who replies after hours?”'),
('“Will it actually work for us?”','Test it on your own chats first. A pilot is built from 50 to 100 of your real conversations.','“Can you share 50 real chats to test on?”'),
('“Setup looks complex.”','We build it from your chats and website. Your team reviews and approves.','“Who on your team can approve the flows?”'),
('“Customers want a person.”','They get one. The full chat goes with the handover, and your team steps in when judgment matters.','“Which chats must always reach a person?”')]
for i,(q,say,ask) in enumerate(cards):
    col=i%2; r=i//2; x=0.75+col*6.0; y=2.4+r*1.16
    rect(s,x,y,5.83,1.08,TINT,0.08,f'Card {i+1}')
    o=shp(s,MSO_SHAPE.OVAL,x+0.18,y+0.14,0.32,0.32,DARK,name=f'Number {i+1}'); tf=o.text_frame; tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0; tf.vertical_anchor=MSO_ANCHOR.MIDDLE
    pp=tf.paragraphs[0]; pp.alignment=PP_ALIGN.CENTER; rr=pp.add_run(); rr.text=str(i+1); rr.font.size=Pt(10); rr.font.bold=True; rr.font.name=F; rr.font.color.rgb=WHITE
    tb(s,x+0.62,y+0.13,5.0,0.3,q,14,True,INK,f'Objection {i+1}')
    tb(s,x+0.62,y+0.42,5.05,0.35,say,11,False,SEC,f'Say {i+1}',spacing=1.0)
    tb(s,x+0.62,y+0.83,5.05,0.22,ask,11,True,INK,f'Ask {i+1}')
tb(s,0.75,7.08,12,0.25,'Source: 8,652 sales conversations, 22 Sep to 22 Oct 2026. Objection counts cover all AI conversations, not chat only.',10,False,MUT,'Footnote')
p.save('battlecard_chat_ai_objection_handler.pptx')
