from kit import *
p=new_prs(); s=slide(p)
head(s,'Battlecard · Manufacturing','Manufacturing: fewer missed calls across every center.',size=28)
for x,w,t in zip([0.75,3.75,7.0],[2.8,3.0,2.4],['CUSTOMER NEED','HOW IT IS HANDLED','WHO STEPS IN']): tb(s,x,3.05,w,0.25,t,11,True,MUT,'Header')
rows=[('Call to any center','Centralized IVR keeps every center consistent','Center team takes qualified calls'),
('Call outside office hours','Voice AI Agent answers, fewer missed calls','Team follows up next working day'),
('Repeat questions','Chat AI Agent replies on WhatsApp','Team handles the rest'),
('After every call','WhatsApp follow-up goes out automatically','Sales follows up interested customers')]
for i,(a,b,c) in enumerate(rows):
    y=3.35+i*0.62; line(s,0.75,y,8.65,f'Row line {i+1}')
    tb(s,0.75,y+0.15,2.8,0.4,a,13,True,INK,f'Row label {i+1}'); tb(s,3.75,y+0.1,3.1,0.5,b,12,False,C('535862'),f'Handled {i+1}'); tb(s,7.0,y+0.1,2.3,0.5,c,12,True,INK,f'Steps in {i+1}')
rect(s,9.75,3.05,2.83,2.7,DARK,0.07,'Proof card')
tb(s,10.0,3.2,2.4,0.25,'HETTICH INDIA',11,True,C('71D2DB'),'Proof label')
for i,(a,b) in enumerate([('13','experience centers on one system'),('20-40%','higher conversions, as reported'),('25-35%','lower costs, as reported')]):
    y=3.5+i*0.74; tb(s,10.0,y,2.5,0.5,a,24,True,WHITE,f'Proof stat {i+1}'); tb(s,10.0,y+0.38,2.4,0.3,b,10,False,C('C0C3CA'),f'Proof text {i+1}')
for i,(lab,txt) in enumerate([('THE PROBLEM THEY HAD','Calls went unattended, follow-ups were manual, high-intent customers dropped off, and call quality was invisible.'),('ASK','How many calls does each of your centers miss, and who follows up?')]):
    x=0.75+i*6.1; rect(s,x,5.95,5.9,0.95,TINT,0.1,f'Strip {i+1}'); tb(s,x+0.25,6.05,5.4,0.2,lab,10,True,MUT,f'Strip label {i+1}'); tb(s,x+0.25,6.3,5.4,0.55,txt,12,True,INK,f'Strip text {i+1}',spacing=1.05)
tb(s,0.75,7.05,11,0.25,'Internal use until Hettich India approves the case study.',10,False,MUT,'Footnote')
p.save('battlecard_manufacturing_hettich.pptx')
