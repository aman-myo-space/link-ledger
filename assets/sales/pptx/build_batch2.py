from kit import *
# ---------- Voice AI vs IVR battlecard ----------
p=new_prs(); s=slide(p)
head(s,'Battlecard · Voice AI vs IVR','Voice AI Agent vs IVR',size=34)
tb(s,0.75,2.45,11,0.4,'Compare cost per resolved call, not cost per call answered.',17,False,SEC,'Subtitle')
cx=[0.75,2.95,5.95]; cw=[2.0,2.8,3.0]
for x,w,t in zip(cx,cw,['','KEYPAD IVR','VOICE AI AGENT']): tb(s,x,3.05,w,0.25,t,11,True,MUT,'Header')
rows=[('Caller experience','Presses buttons through 5 to 7 menu levels','Says what they need in their own words'),
('Resolution rate','10 to 30%, basic queries','Up to 70%, depending on use case'),
('Handle time','4 to 10 minutes','2 to 3 minutes, no human needed'),
('After hours','Voicemail','Answers 24/7, queues the rest with context'),
('Handoff','Cold transfer, often repeated','Transfer with context, priority cases only'),
('Cost','Lower upfront, rises with volume','Higher upfront, plus ongoing tuning')]
for i,(a,b,c) in enumerate(rows):
    y=3.35+i*0.5; line(s,0.75,y,8.2,f'Row line {i+1}')
    tb(s,cx[0],y+0.12,cw[0],0.3,a,13,True,INK,f'Row label {i+1}'); tb(s,cx[1],y+0.1,cw[1]-0.1,0.4,b,12,False,C('535862'),f'IVR {i+1}'); tb(s,cx[2],y+0.1,cw[2],0.4,c,12,True,INK,f'AI {i+1}')
rect(s,9.35,3.05,3.23,1.5,DARK,0.07,'Proof card')
tb(s,9.6,3.2,2.8,0.25,'ADITYA HOSPITALITY',11,True,C('71D2DB'),'Proof label')
tb(s,9.6,3.5,1.4,0.5,'80%',26,True,WHITE,'Proof stat 1'); tb(s,10.6,3.58,1.9,0.5,'of inbound enquiries automated',11,False,C('C0C3CA'),'Proof text 1')
tb(s,9.6,4.02,1.4,0.5,'50%',26,True,WHITE,'Proof stat 2'); tb(s,10.6,4.08,1.9,0.5,'higher direct booking conversions',11,False,C('C0C3CA'),'Proof text 2')
rect(s,9.35,4.65,3.23,1.7,TINT,0.07,'Keep keypad card')
tb(s,9.6,4.8,2.8,0.25,'KEEP KEYPAD MENUS FOR',11,True,MUT,'Keep label')
tb(s,9.6,5.1,2.8,1.2,'Quick department routing\nNoisy environments\nAccessibility\nStrict compliance, as in banking and healthcare',12,False,INK,'Keep list',spacing=1.15)
for i,(lab,txt) in enumerate([('REFRAME','The higher upfront cost buys resolved calls and after-hours cover.'),('FOR IVR CUSTOMERS','Keep the IVR for routing. Add the Voice AI Agent for the calls menus lose.'),('ASK','How many callers hang up before they reach the right team?')]):
    x=0.75+i*3.97; rect(s,x,6.5,3.77,0.78,TINT,0.1,f'Strip {i+1}'); tb(s,x+0.2,6.58,3.4,0.2,lab,10,True,MUT,f'Strip label {i+1}'); tb(s,x+0.2,6.8,3.4,0.45,txt,11,True,INK,f'Strip text {i+1}',spacing=1.05)
p.save('battlecard_voice_ai_vs_ivr.pptx')
# ---------- Education battlecard (Mentors Eduserv) ----------
p=new_prs(); s=slide(p)
head(s,'Battlecard · Education','Education: automate routine queries, protect lead data.',size=28)
for x,w,t in zip([0.75,3.75,7.0],[2.8,3.0,2.4],['STUDENT NEED','HOW IT IS HANDLED','WHO STEPS IN']): tb(s,x,3.05,w,0.25,t,11,True,MUT,'Header')
rows=[('Student calls a mentor','Secure IVR routes the call and masks phone numbers','Mentor takes the call'),
('Quality of every call','Calls tracked and recorded automatically','Team reviews for quality and training'),
('Routine student queries','Answered 24/7 on WhatsApp by an automated flow','Team handles the rest'),
('Notices to many students','WhatsApp campaigns by CSV or API, sent instantly','No manual outreach')]
for i,(a,b,c) in enumerate(rows):
    y=3.35+i*0.62; line(s,0.75,y,8.65,f'Row line {i+1}')
    tb(s,0.75,y+0.15,2.8,0.4,a,13,True,INK,f'Row label {i+1}'); tb(s,3.75,y+0.1,3.1,0.5,b,12,False,C('535862'),f'Handled {i+1}'); tb(s,7.0,y+0.1,2.3,0.5,c,12,True,INK,f'Steps in {i+1}')
rect(s,9.75,3.05,2.83,2.7,DARK,0.07,'Proof card')
tb(s,10.0,3.2,2.4,0.25,'MENTORS EDUSERV',11,True,C('71D2DB'),'Proof label')
for i,(a,b) in enumerate([('100%','lead data masked from agents'),('100%','of student-mentor calls recorded'),('24/7','routine query support')]):
    y=3.5+i*0.74; tb(s,10.0,y,1.3,0.5,a,24,True,WHITE,f'Proof stat {i+1}'); tb(s,10.0,y+0.38,2.4,0.3,b,10,False,C('C0C3CA'),f'Proof text {i+1}')
for i,(lab,txt,w) in enumerate([('THE PROBLEM THEY HAD','Agents and mentors could see student phone numbers. No call tracking, no recordings, no 24/7 channel.',5.95),('ASK','Can your agents see student phone numbers today?',5.95)]):
    x=0.75+i*6.1; rect(s,x,5.95,5.9,0.95,TINT,0.1,f'Strip {i+1}'); tb(s,x+0.25,6.05,5.4,0.2,lab,10,True,MUT,f'Strip label {i+1}'); tb(s,x+0.25,6.3,5.4,0.55,txt,12,True,INK,f'Strip text {i+1}',spacing=1.05)
tb(s,0.75,7.05,11,0.25,'Internal use until Mentors Eduserv approves the case study.',10,False,MUT,'Footnote')
p.save('battlecard_education_mentors_eduserv.pptx')
# ---------- 10-Day Live Pilot Test ----------
p=new_prs()
s=slide(p); head(s,'10-Day Live Pilot Test','What happens each day, from scope to decision.',size=32)
tb(s,3.25,2.85,4,0.25,'WHAT WE DO',11,True,MUT,'H1'); tb(s,8.0,2.85,4,0.25,'WHAT WE CAPTURE',11,True,MUT,'H2')
rows=[('Before start','Freeze scope, baseline and sample','Approved scope and success criteria'),('Days 1-2','Connect the real voice and WhatsApp path','End-to-end traces across channels'),('Days 3-4','Run controlled real traffic','Outcome, handoff and failure metrics'),('Days 5-6','Test voice, WhatsApp and human continuity','Trace showing the caller never restarts'),('Days 7-8','Stress corner cases against the agreed scope','Gap report and regression results'),('Day 9','Re-test after improvements','Before and after results, rollback evidence'),('Day 10','Make the production decision','Scorecard, open risks, go or no-go')]
for i,(a,b,c) in enumerate(rows):
    y=3.15+i*0.55; line(s,0.75,y,11.83,f'Row line {i+1}'); tb(s,0.75,y+0.15,2.3,0.3,a,14,True,INK,f'Day {i+1}'); tb(s,3.25,y+0.15,4.5,0.35,b,13,False,C('535862'),f'Do {i+1}'); tb(s,8.0,y+0.15,4.6,0.35,c,13,True,INK,f'Capture {i+1}')
tb(s,0.75,7.12,11,0.25,'No pilot starts without signed measurement rules.',11,False,MUT,'Footnote')
s=slide(p); head(s,'What we test','Ten things must work on real traffic.',size=32)
gates=[('Business outcome','The target journey reaches the agreed result.'),('Scale','Voice and WhatsApp capacity meets expected traffic.'),('Channel continuity','Context survives channel changes and human takeover.'),('Recording and transcripts','AI and human conversations are captured with the right controls.'),('Reality check','Gaps between the agreed scope and real calls are found and decided.'),('End-to-end execution','Knowledge, policies and system actions work together.'),('Failure recovery','Retries, fallbacks and handoffs hold under injected failures.'),('Ongoing management','A named manager turns failures into governed improvements.'),('Governance','Consent, data, recording and audit duties are met.'),('Move to production','Pilot assets go live without a rebuild.')]
for i,(a,b) in enumerate(gates):
    col=i//5; r=i%5; x=0.75+col*6.0; y=2.85+r*0.82
    rect(s,x,y,5.8,0.7,TINT,0.12,f'Gate card {i+1}')
    o=shp(s,MSO_SHAPE.OVAL,x+0.2,y+0.17,0.36,0.36,DARK,name=f'Gate number {i+1}'); tf=o.text_frame; tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0; tf.vertical_anchor=MSO_ANCHOR.MIDDLE
    pp=tf.paragraphs[0]; pp.alignment=PP_ALIGN.CENTER; rr=pp.add_run(); rr.text=str(i+1); rr.font.size=Pt(11); rr.font.bold=True; rr.font.name=F; rr.font.color.rgb=WHITE
    tb(s,x+0.75,y+0.1,2.2,0.5,a,13,True,INK,f'Gate name {i+1}'); tb(s,x+2.95,y+0.1,2.7,0.55,b,11,False,SEC,f'Gate text {i+1}',spacing=1.05)
s=slide(p); head(s,'Scorecard','Fill in on Day 10, with evidence for every gate.',size=32)
cols=[0.75,4.2,7.2,10.2]; widths=[3.3,2.9,2.9,2.4]
for x,w,t in zip(cols,widths,['GATE','TARGET (AGREED BEFORE START)','OBSERVED RESULT','PASS OR FAIL']): tb(s,x,2.75,w,0.25,t,10,True,MUT,'Header')
names=[g[0] for g in gates]
for i,n in enumerate(names):
    y=3.0+i*0.38; line(s,0.75,y,11.83,f'Row line {i+1}'); tb(s,cols[0],y+0.09,3.2,0.28,n,12,True,INK,f'Gate {i+1}')
    for j,x in enumerate(cols[1:]): tb(s,x,y+0.09,widths[j+1]-0.2,0.28,'',12,False,SEC,f'Cell {i+1}-{j+1}')
line(s,0.75,6.8,11.83,'Total line'); tb(s,0.75,6.88,6,0.3,'Gates passed:      of 10',13,True,INK,'Total')
s=slide(p); head(s,'Decision','Three outcomes, decided on Day 10.',size=32)
cards=[('Go live','Every gate passes, with no critical safety, compliance or continuity failure.','Move pilot assets to production with the agreed plan, cost and review cadence.'),('Fix and re-test','Some gates fail, each with a named fix and an owner.','High-severity gaps are resolved or explicitly accepted by the business, then re-tested.'),('Stop','A critical failure stays unresolved.','Close the pilot with the evidence recorded. Nothing carries into production.')]
for i,(t,a,b) in enumerate(cards):
    x=0.75+i*4.01; dk=(i==0); rect(s,x,2.9,3.81,3.7,DARK if dk else TINT,0.06,f'Card {i+1}')
    tb(s,x+0.35,3.2,3.1,0.5,t,24,True,WHITE if dk else INK,f'Outcome {i+1}'); tb(s,x+0.35,3.95,3.1,0.25,'WHEN',10,True,C('71D2DB') if dk else MUT,f'When label {i+1}')
    tb(s,x+0.35,4.2,3.1,1.0,a,14,True,WHITE if dk else INK,f'When {i+1}',spacing=1.1); tb(s,x+0.35,5.2,3.1,0.25,'THEN',10,True,C('71D2DB') if dk else MUT,f'Then label {i+1}')
    tb(s,x+0.35,5.45,3.1,1.0,b,13,False,C('C0C3CA') if dk else SEC,f'Then {i+1}',spacing=1.1)
tb(s,0.75,6.95,11,0.3,'The executive owner makes the call, using the scorecard and the recorded evidence.',12,False,MUT,'Footnote')
p.save('pilot_10_day_live_test.pptx')
