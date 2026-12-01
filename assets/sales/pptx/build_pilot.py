from kit import *
p=new_prs()
def num_chip(s,x,y,n,sz=0.36,name='Number'):
    o=shp(s,MSO_SHAPE.OVAL,x,y,sz,sz,DARK,name=name); tf=o.text_frame; tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0; tf.vertical_anchor=MSO_ANCHOR.MIDDLE
    pp=tf.paragraphs[0]; pp.alignment=PP_ALIGN.CENTER; rr=pp.add_run(); rr.text=str(n); rr.font.size=Pt(11); rr.font.bold=True; rr.font.name=F; rr.font.color.rgb=WHITE
def foot(s,t): tb(s,0.75,7.12,11.5,0.25,t,11,False,MUT,'Footnote')
# 1 plan
s=slide(p); head(s,'10-Day Live Pilot Test','What happens each day, from scope to decision.',size=32)
tb(s,3.25,2.85,4,0.25,'WHAT WE DO',11,True,MUT,'H1'); tb(s,8.0,2.85,4,0.25,'WHAT WE CAPTURE',11,True,MUT,'H2')
rows=[('Before start','Freeze scope, baseline and sample','Approved scope and success criteria'),('Days 1-2','Connect the real voice and WhatsApp path','End-to-end traces across channels'),('Days 3-4','Run controlled real traffic','Outcome, handoff and failure metrics'),('Days 5-6','Test voice, WhatsApp and human continuity','Trace showing the caller never restarts'),('Days 7-8','Stress corner cases against the agreed scope','Gap report and regression results'),('Day 9','Re-test after improvements','Before and after results, rollback evidence'),('Day 10','Make the production decision','Scorecard, open risks, go or no-go')]
for i,(a,b,c) in enumerate(rows):
    y=3.15+i*0.55; line(s,0.75,y,11.83,f'Row line {i+1}'); tb(s,0.75,y+0.15,2.3,0.3,a,14,True,INK,f'Day {i+1}'); tb(s,3.25,y+0.15,4.5,0.35,b,13,False,C('535862'),f'Do {i+1}'); tb(s,8.0,y+0.15,4.6,0.35,c,13,True,INK,f'Capture {i+1}')
foot(s,'No pilot starts without signed measurement rules.')
# 2 what to test
gates=[('Business outcome','The target journey reaches the agreed result.'),('Scale','Voice and WhatsApp capacity meets expected traffic.'),('Channel continuity','Context survives channel changes and human takeover.'),('Recording and transcripts','AI and human conversations are captured with the right controls.'),('Reality check','Gaps between the agreed scope and real calls are found and decided.'),('End-to-end execution','Knowledge, policies and system actions work together.'),('Failure recovery','Retries, fallbacks and handoffs hold under injected failures.'),('Ongoing management','A named manager turns failures into governed improvements.'),('Governance','Consent, data, recording and audit duties are met.'),('Move to production','Pilot assets go live without a rebuild.')]
s=slide(p); head(s,'What to test during the pilot','Ten things must work on real traffic.',size=32)
for i,(a,b) in enumerate(gates):
    col=i//5; r=i%5; x=0.75+col*6.0; y=2.85+r*0.82
    rect(s,x,y,5.8,0.7,TINT,0.12,f'Gate card {i+1}'); num_chip(s,x+0.2,y+0.17,i+1,name=f'Gate number {i+1}')
    tb(s,x+0.75,y+0.1,2.2,0.5,a,13,True,INK,f'Gate name {i+1}'); tb(s,x+2.95,y+0.1,2.7,0.55,b,11,False,SEC,f'Gate text {i+1}',spacing=1.05)
# 3 scorecard areas
s=slide(p); head(s,'Scorecard','Six areas, 31 questions, 100 points.',size=32)
for x,t in [(0.75,'AREA'),(5.0,'WEIGHT'),(8.35,'QUESTIONS'),(9.45,'WHAT IT CHECKS')]: tb(s,x,2.8,3,0.25,t,10,True,MUT,'Header')
areas=[('CPaaS and omnichannel foundation',30,9,'Calls and WhatsApp on one platform, shared context, live handoff'),('Integration, governance and economics',16,4,'Safe system actions, data governance, path to production, 12-month cost'),('10-day live pilot and assurance',15,5,'Real traffic, pass criteria agreed first, held-out test set'),('Continuous management',14,4,'Named manager, failures turned into fixes, reversible changes'),('Reality check and deployment fit',13,5,'Real conversations used, scope-versus-practice gaps found'),('Operating experience and reliability',12,4,'Years at scale, live customers, references, one team owns incidents')]
for i,(a,w,q,d) in enumerate(areas):
    y=3.1+i*0.62; line(s,0.75,y,11.83,f'Row line {i+1}')
    tb(s,0.75,y+0.17,4.1,0.35,a,13,True,INK,f'Area {i+1}')
    rect(s,5.0,y+0.18,w/30*2.4,0.26,DARK,0.3,f'Weight bar {i+1}'); tb(s,5.0+w/30*2.4+0.1,y+0.15,0.6,0.3,str(w),13,True,INK,f'Weight {i+1}')
    tb(s,8.35,y+0.17,0.8,0.3,str(q),13,False,SEC,f'Questions {i+1}'); tb(s,9.45,y+0.1,3.1,0.5,d,11,False,SEC,f'Checks {i+1}',spacing=1.05)
foot(s,'Source: AI Agent Vendor Evaluation Scorecard. Weights add up to 100.')
# 4 critical gates
crit=['Scale of the platform','Calls and WhatsApp on one platform','Shared context across channels','Live handoff with full context','Scope-versus-reality gaps found','Multi-step journeys and exceptions','A real 10-day pilot','Pass and fail agreed before start','End-to-end outcomes tested','A named Agent Manager','Changes tested, versioned, reversible','Live production at scale','Safe actions in business systems','Data governance defined']
s=slide(p); head(s,'Critical gates','Fourteen questions can block a high score.',size=32)
tb(s,0.75,2.75,11.8,0.4,'Any critical gate scored below 3 blocks shortlisting, whatever the total. Investigate every one before price talks.',15,False,SEC,'Rule')
for i,t in enumerate(crit):
    col=i//7; r=i%7; x=0.75+col*6.0; y=3.4+r*0.5
    rect(s,x,y,5.8,0.42,TINT,0.2,f'Gate card {i+1}'); pic(s,'check_green',x+0.15,y+0.06,0.3,f'Gate icon {i+1}'); tb(s,x+0.6,y+0.11,5.0,0.3,t,13,True,INK,f'Gate {i+1}')
# 5 scoring guide
s=slide(p); head(s,'Evaluation of the score','Every score needs evidence behind it.',size=32)
for x,t in [(0.75,'SCORE'),(1.8,'MATURITY'),(4.3,'EVIDENCE NEEDED'),(9.6,'MEANING')]: tb(s,x,2.8,3,0.25,t,10,True,MUT,'Header')
g=[('0','Absent','No capability, or an explicit refusal','Material gap'),('1','Roadmap or workaround','A presentation, roadmap or manual workaround only','Not production ready'),('2','Partial or unverified','Claimed, with no relevant production evidence','Treat as unsupported'),('3','Production capable','A live demo plus documentation for a relevant use case','Meets the requirement'),('4','Proven at scale','Production metrics, controls and comparable customer evidence','Strong'),('5','Proven and governed','Scale evidence plus SLA, audit trail, regression tests and a named owner','Best in class')]
for i,(a,b,c,d) in enumerate(g):
    y=3.1+i*0.6; line(s,0.75,y,11.83,f'Row line {i+1}'); num_chip(s,0.8,y+0.11,a,0.38,f'Score {i+1}')
    tb(s,1.8,y+0.17,2.4,0.35,b,13,True,INK,f'Maturity {i+1}'); tb(s,4.3,y+0.1,5.1,0.5,c,12,False,C('535862'),f'Evidence {i+1}',spacing=1.05); tb(s,9.6,y+0.17,3,0.35,d,13,True,INK,f'Meaning {i+1}')
foot(s,'An unsupported claim scores no higher than 2.')
# 6 rules
s=slide(p); head(s,'Evaluation rules','Six rules keep the comparison fair.',size=32)
rules=[('Score what was shown','Rate the demonstrated production capability, not the sales promise.'),('Cap unsupported claims','A claim with no evidence scores no higher than 2.'),('Same test for everyone','Use the same scenario, volume and evidence standard for every vendor.'),('Critical gates block','Any critical gate below 3 blocks shortlisting, whatever the total.'),('Write it down','Record assumptions, exclusions and links in the evidence notes.'),('Re-score after the pilot','Score every vendor again after the same 10-day controlled live pilot.')]
for i,(a,b) in enumerate(rules):
    col=i%3; r=i//3; x=0.75+col*4.01; y=2.9+r*2.0
    rect(s,x,y,3.81,1.8,TINT,0.07,f'Card {i+1}'); num_chip(s,x+0.3,y+0.28,i+1,0.4,f'Number {i+1}')
    tb(s,x+0.3,y+0.85,3.2,0.35,a,17,True,INK,f'Rule {i+1}'); tb(s,x+0.3,y+1.2,3.2,0.6,b,12,False,SEC,f'Rule text {i+1}',spacing=1.05)
# 7 fill-in scorecard
s=slide(p); head(s,'Pilot scorecard','Fill in on Day 10, with evidence for every gate.',size=32)
cols=[0.75,4.2,7.2,10.2]; widths=[3.3,2.9,2.9,2.4]
for x,w,t in zip(cols,widths,['GATE','TARGET (AGREED BEFORE START)','OBSERVED RESULT','PASS OR FAIL']): tb(s,x,2.75,w,0.25,t,10,True,MUT,'Header')
for i,(n,_) in enumerate(gates):
    y=3.0+i*0.38; line(s,0.75,y,11.83,f'Row line {i+1}'); tb(s,cols[0],y+0.09,3.2,0.28,n,12,True,INK,f'Gate {i+1}')
    for j,x in enumerate(cols[1:]): tb(s,x,y+0.09,widths[j+1]-0.2,0.28,'',12,False,SEC,f'Cell {i+1}-{j+1}')
line(s,0.75,6.8,11.83,'Total line'); tb(s,0.75,6.88,11.5,0.3,'Gates passed:      of 10        Weighted score:      / 100        Critical gates scored below 3:      ',13,True,INK,'Total')
# 8 decision matrix
s=slide(p); head(s,'Decision matrix','Total score and critical gates decide together.',size=32)
cols=[('Preferred','80 to 100','Zero gaps','Proven production fit',True),('Shortlist','65 to 79.9','Zero gaps','Strong candidate',False),('Conditional','50 to 64.9','Zero gaps','Fix before going further',False),('Reject','Below 50','Any gate below 3','Material operating risk',False)]
for i,(a,sc,cg,m,dk) in enumerate(cols):
    x=0.75+i*3.03; rect(s,x,2.9,2.85,3.5,DARK if dk else TINT,0.06,f'Card {i+1}')
    tb(s,x+0.3,3.15,2.3,0.45,a,22,True,WHITE if dk else INK,f'Outcome {i+1}')
    for j,(lab,val) in enumerate([('WEIGHTED SCORE',sc),('CRITICAL GATES',cg),('MEANING',m)]):
        y=3.85+j*0.85; tb(s,x+0.3,y,2.3,0.2,lab,10,True,C('71D2DB') if dk else MUT,f'Label {i+1}-{j+1}'); tb(s,x+0.3,y+0.25,2.3,0.5,val,15,True,WHITE if dk else INK,f'Value {i+1}-{j+1}',spacing=1.05)
foot(s,'Use the total only after checking the critical gates.')
# 9 decisions
s=slide(p); head(s,'Decision','Three outcomes, decided on Day 10.',size=32)
cards=[('Go live','Weighted score of 65 or more, with zero critical gate gaps.','Preferred (80 to 100) is a proven production fit. Shortlist (65 to 79.9) is a strong candidate. Move to production with the agreed plan.'),('Fix and re-test','Weighted score of 50 to 64.9, with zero critical gate gaps.','Remediation required. Fix the named gaps, re-test and re-score before any go-live.'),('Stop','Weighted score below 50, or any critical gate scored below 3.','Material operating risk. Close the pilot with the evidence recorded.')]
for i,(t,a,b) in enumerate(cards):
    x=0.75+i*4.01; dk=(i==0); rect(s,x,2.9,3.81,3.7,DARK if dk else TINT,0.06,f'Card {i+1}')
    tb(s,x+0.35,3.2,3.1,0.5,t,24,True,WHITE if dk else INK,f'Outcome {i+1}'); tb(s,x+0.35,3.95,3.1,0.25,'WHEN',10,True,C('71D2DB') if dk else MUT,f'When label {i+1}')
    tb(s,x+0.35,4.2,3.1,1.0,a,14,True,WHITE if dk else INK,f'When {i+1}',spacing=1.1); tb(s,x+0.35,5.2,3.1,0.25,'THEN',10,True,C('71D2DB') if dk else MUT,f'Then label {i+1}')
    tb(s,x+0.35,5.45,3.1,1.0,b,13,False,C('C0C3CA') if dk else SEC,f'Then {i+1}',spacing=1.1)
foot(s,'Thresholds from the AI Agent Vendor Evaluation Scorecard decision rule. The executive owner makes the call.')
p.save('pilot_10_day_live_test.pptx')
