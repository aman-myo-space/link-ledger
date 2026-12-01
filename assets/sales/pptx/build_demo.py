from kit import *
def chip(s,x,y,n,name,sz=0.34,fs=11):
    o=shp(s,MSO_SHAPE.OVAL,x,y,sz,sz,DARK,name=name); tf=o.text_frame; tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0; tf.vertical_anchor=MSO_ANCHOR.MIDDLE
    p=tf.paragraphs[0]; p.alignment=PP_ALIGN.CENTER; r=p.add_run(); r.text=str(n); r.font.size=Pt(fs); r.font.bold=True; r.font.name=F; r.font.color.rgb=WHITE
p=new_prs(); s=slide(p)
head(s,'Battlecard · Sales demo','AI Demo Script Checklist',size=30)
tb(s,0.75,2.6,3.8,0.25,'THE SEQUENCE',11,True,MUT,'Seq label')
steps=['Warm up the customer','Set the frame','Give the number','Let them test','Collect feedback','Paint the production picture','Mention the FDE and managed service','Agree the next step']
for i,t in enumerate(steps):
    y=2.95+i*0.5; chip(s,0.75,y,i+1,f'Step number {i+1}'); tb(s,1.25,y+0.07,3.4,0.3,t,13,True,INK,f'Step {i+1}')
rect(s,4.95,2.6,3.85,3.45,TINT,0.05,'Tell first card'); tb(s,5.2,2.8,3.4,0.25,'TELL THEM FIRST',11,True,MUT,'Tell label')
items=['The bot speaks first. Wait for it to finish before you reply.','Test in a quiet room. There is no noise cancellation.','No integrations. It will not pull your real data.','No call transfer in this version.','Production adds a dedicated Forward Deployed Engineer.']
for i,t in enumerate(items):
    y=3.15+i*0.57; pic(s,'check_green',5.2,y,0.3,f'Tell icon {i+1}'); tb(s,5.6,y+0.02,3.05,0.5,t,11.5,False,INK,f'Tell {i+1}',spacing=1.05)
rect(s,9.0,2.6,3.58,1.65,TINT,0.07,'Do card'); tb(s,9.25,2.75,3.1,0.25,'DO',11,True,C('067647'),'Do label')
tb(s,9.25,3.05,3.2,1.2,'Frame it before the call\nSay you built it yourself\nName the FDE and managed service\nAsk for feedback straight away',11.5,False,INK,'Do list',spacing=1.2)
rect(s,9.0,4.4,3.58,1.65,TINT,0.07,'Dont card'); tb(s,9.25,4.55,3.1,0.25,'DON’T',11,True,C('B42318'),'Dont label')
tb(s,9.25,4.85,3.2,1.2,'Demo to a cold lead\nLet them test without the framing\nApologise for the limits\nPromise production quality',11.5,False,INK,'Dont list',spacing=1.2)
rect(s,4.95,6.15,7.63,0.9,DARK,0.08,'Say strip'); tb(s,5.2,6.25,3,0.2,'SAY',10,True,C('71D2DB'),'Say label')
tb(s,5.2,6.5,7.2,0.5,'Think of this as about 5% of the real capability. The call flow and the logic are real.',12,True,WHITE,'Say text')
tb(s,0.75,7.12,12,0.25,'Source: team guide on setting demo expectations. Say it conversationally, not as a script. FDE: Forward Deployed Engineer.',10,False,MUT,'Footnote')
p.save('battlecard_ai_demo_script_checklist.pptx')
