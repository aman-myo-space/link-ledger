import base64, os
LOGO = base64.b64encode(open('/home/user/link-ledger/assets/myoperator-logo.png','rb').read()).decode()
I = {
 'phone':'<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.127.96.361 1.903.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.907.339 1.85.573 2.81.7A2 2 0 0 1 22 16.92z"/>',
 'msg':'<path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z"/>',
 'users':'<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
 'clock':'<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
 'check':'<path d="M20 6 9 17l-5-5"/>',
 'arrow':'<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
 'x':'<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
}
def ic(n,sz=26,col='#343E55'):
    return f'<svg width="{sz}" height="{sz}" viewBox="0 0 24 24" fill="none" stroke="{col}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{I[n]}</svg>'
CSS='''*{box-sizing:border-box}body{margin:0;background:#fff}
.s{width:1280px;height:720px;position:relative;background:#fff;font-family:Inter,"Source Sans Pro",system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;color:#181D27;padding:48px 72px;overflow:hidden}
.logo{height:34px;display:block}
.bar{width:44px;height:4px;background:#2BBCCA;margin:34px 0 14px}
.eye{font-size:16px;font-weight:600;color:#343E55;margin:0}
h1{font-size:44px;line-height:1.12;margin:10px 0 0;font-weight:700;letter-spacing:-.01em;max-width:1050px}
.cols{display:grid;gap:20px;margin-top:44px}.c3{grid-template-columns:repeat(3,1fr)}.c4{grid-template-columns:repeat(4,1fr)}
.card{border-radius:16px;padding:34px 30px;min-height:300px;border:1px solid #E9EAEB;background:#fff}
.tint{background:#F5F5F5;border-color:#F5F5F5}.dark{background:#0C0F12;border-color:#0C0F12;color:#fff}
.lab{font-size:12px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:#717680;margin:0}
.dark .lab{color:#71D2DB}
.ico{width:48px;height:48px;border-radius:12px;background:#EBECEE;display:flex;align-items:center;justify-content:center;margin-bottom:18px}
.card h3{font-size:26px;line-height:1.2;margin:0 0 10px;font-weight:700}
.card p{margin:0;font-size:20px;line-height:1.45;color:#343E55}
.big{font-size:96px;font-weight:700;line-height:1;margin:14px 0 8px}
.mut{color:#717680}.dark .mut{color:#C0C3CA}
.num{width:34px;height:34px;border-radius:50%;background:#0C0F12;color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center;margin-bottom:16px}
.pill{display:inline-block;border-radius:999px;padding:5px 14px;font-size:14px;font-weight:600}
.ai{background:#ECFDF3;color:#067647}.hu{background:#ECF1FB;color:#2F538}.hu{background:#ECF1FB;color:#2F5398}
'''
def page(body,name):
    open(f'{name}.html','w').write(f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}</body></html>')
def head(eye,h,small=False):
    return f'<img class="logo" src="data:image/png;base64,{LOGO}"><div class="bar"></div><p class="eye">{eye}</p><h1>{h}</h1>'
def card(icon,t,p,cls='tint'):
    return f'<div class="card {cls}"><div class="ico">{ic(icon)}</div><h3>{t}</h3><p>{p}</p></div>'
S={}
# 1 cover
rings=f'''<div style="position:absolute;right:90px;top:150px;width:420px;height:420px;border-radius:50%;background:#EAF8FA"></div>
<div style="position:absolute;right:170px;top:230px;width:260px;height:260px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 24px rgba(16,24,40,.10)">{ic('phone',96,'#27ABB8')}</div>
<div style="position:absolute;right:300px;top:120px;width:64px;height:64px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 4px 12px rgba(16,24,40,.10)">{ic('clock',30)}</div>
<div style="position:absolute;right:48px;top:330px;width:64px;height:64px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 4px 12px rgba(16,24,40,.10)">{ic('msg',30)}</div>
<div style="position:absolute;right:300px;top:540px;width:64px;height:64px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 4px 12px rgba(16,24,40,.10)">{ic('users',30)}</div>'''
stats=''.join(f'<div><div style="font-size:34px;font-weight:700">{a}</div><div class="mut" style="font-size:15px;margin-top:4px;max-width:170px">{b}</div></div>' for a,b in [('50%','higher direct booking conversions'),('80%','of inbound enquiries automated'),('24/7','guest coverage, any hour')])
S['01_cover']=f'''<div class="s">{rings}<div style="position:relative;max-width:640px">{head('Case study · Hospitality','Aditya Hospitality: more direct bookings, with no extra front-desk staff.')}<p style="font-size:20px;line-height:1.5;color:#343E55;margin:22px 0 0">Hotel Maharaja Inn answers every booking call with a Voice AI Agent and follows up on WhatsApp.</p></div>
<div style="position:absolute;left:72px;bottom:56px;display:flex;gap:56px;border-top:1px solid #E9EAEB;padding-top:22px;width:640px">{stats}</div></div>'''
# 2 problem
S['02_problem']=f'''<div class="s">{head('The problem · Hotel Maharaja Inn','Booking calls arrived exactly when the front desk was busiest.')}<div class="cols c3">
{card('clock','Peak-hour clash','Check-out at 10 AM and check-in at 11 AM kept reception with guests in person. Calls and messages went unanswered.')}
{card('phone','15-minute enquiries','Each booking enquiry needed a receptionist to check availability, quote prices and explain amenities.')}
{card('x','Lost and inconsistent','Missed calls got no follow-up, so guests booked elsewhere. Answers on rooms and policies changed with who picked up.')}
</div></div>'''
# 3 solution
S['03_solution']=f'''<div class="s">{head('What the AI agent does','A Voice AI Agent answers the call. WhatsApp catches the rest.')}<div class="cols c3">
{card('phone','Voice AI Agent','Greets every caller and answers room, price and amenity questions instantly, at any hour.')}
{card('msg','WhatsApp follow-up','Every call, answered or missed, triggers a WhatsApp message with room options, prices and a booking link.')}
{card('users','Reception keeps control','Existing reservations, group and corporate calls go to the receptionist with the caller context.')}
</div></div>'''
# 4 flow
steps=[('Guest calls','Hears a welcome menu: room booking, existing reservation, restaurant and amenities.'),('AI answers','Room availability, prices and amenities, instantly and at any hour.'),('Reception steps in','Reservations, group, corporate and complex questions reach a person with context.'),('WhatsApp follows up','Room options with images, price, location and a direct booking link.')]
fl=''.join(f'<div class="card tint"><div class="num">{i+1}</div><h3>{t}</h3><p>{p}</p></div>' for i,(t,p) in enumerate(steps))
S['04_flow']=f'''<div class="s">{head('How one call is handled','Every call ends with an answer or a person who has the context.')}<div class="cols c4">{fl}</div></div>'''
# 5 before/after
rows=[('Peak-hour calls','Missed while staff attend to guests in person','Answered instantly by the Voice AI Agent'),('Routine enquiries','All handled live by the front desk','80% of inbound enquiries automated'),('Missed calls','No follow-up, enquiry lost','Instant WhatsApp with room details and booking link'),('Consistency','Varied with the staff member on duty','Same answers for every caller'),('After hours','Late-night calls missed','24/7 coverage for booking enquiries')]
tr=''.join(f'<div style="display:grid;grid-template-columns:230px 1fr 1fr;gap:20px;padding:15px 0;border-top:1px solid #E9EAEB;font-size:18px;align-items:center"><div style="font-weight:700">{a}</div><div class="mut" style="color:#535862">{b}</div><div style="font-weight:600;color:#067647;display:flex;gap:10px;align-items:center">{ic("check",20,"#067647")}<span style="color:#181D27">{c}</span></div></div>' for a,b,c in rows)
S['05_before_after']=f'''<div class="s">{head('Before and after','What changed at the front desk.')}<div style="margin-top:28px"><div style="display:grid;grid-template-columns:230px 1fr 1fr;gap:20px;padding-bottom:12px"><p class="lab"></p><p class="lab">Before</p><p class="lab">With MyOperator</p></div>{tr}</div></div>'''
# 6 results
def res(big,txt,cls): return f'<div class="card {cls}"><p class="lab">The result</p><div class="big">{big}</div><p class="mut" style="font-size:19px">{txt}</p></div>'
S['06_results']=f'''<div class="s">{head('Results · as reported by Aditya Hospitality','More bookings, less routine call work.')}<div class="cols c3">{res('50%','higher direct booking conversions','dark')}{res('80%','of inbound enquiries automated','tint')}{res('24/7','guest interaction, with no added staffing','tint')}</div></div>'''
# 7 quote
S['07_quote']=f'''<div class="s">{head('In their words','')}<div style="margin-top:20px;max-width:960px"><div style="font-size:120px;line-height:.6;color:#2BBCCA;font-weight:700">&ldquo;</div><p style="font-size:42px;line-height:1.25;font-weight:700;margin:20px 0 0">Our goal was never to replace the personal touch but to ensure no guest inquiry went unanswered.</p><p style="font-size:20px;color:#343E55;margin:32px 0 0"><b>Sneh Chhabra</b>, Owner, Aditya Hospitality</p></div></div>'''
for k,v in S.items(): page(v,'cs_'+k)
# battlecard
bc=[('Room enquiry','AI','Availability, room types, amenities'),('Rate check','AI','Current prices and what is included'),('Restaurant and amenities','AI','Dining options, facilities, location'),('Missed call','AI + WhatsApp','Instant message with rooms, price and booking link'),('Booking change or existing reservation','Reception','Routed to a person with caller context'),('Group and corporate booking','Reception','Routed to a person with caller context'),('Complaint','Reception','Always goes to a person')]
def pill(w): return f'<span class="pill {"ai" if w.startswith("AI") else "hu"}">{w}</span>'
r=''.join(f'<div style="display:grid;grid-template-columns:270px 150px 1fr;gap:16px;padding:10px 0;border-top:1px solid #E9EAEB;align-items:center;font-size:17px"><div style="font-weight:700">{a}</div><div>{pill(b)}</div><div style="color:#535862">{c}</div></div>' for a,b,c in bc)
right=f'''<div class="card dark" style="padding:20px;min-height:0"><p class="lab">Aditya Hospitality</p>{''.join(f'<div style="margin-top:10px"><div style="font-size:36px;font-weight:700;line-height:1">{a}</div><div class="mut" style="font-size:15px;margin-top:4px">{b}</div></div>' for a,b in [('50%','higher direct booking conversions'),('80%','of inbound enquiries automated'),('24/7','guest coverage')])}</div>
<div class="card tint" style="margin-top:14px;padding:18px;min-height:0"><p class="lab">Ask the GM</p><p style="font-size:17px;font-weight:600;color:#181D27;margin-top:6px;line-height:1.35">How many booking calls do you miss during check-in and check-out?</p></div>'''
S2={'bc_hospitality':f'''<div class="s">{head('Battlecard · Hospitality','Voice AI for hotels: what AI handles, what your team keeps.').replace('font-size:44px','')}<div style="display:grid;grid-template-columns:1fr 330px;gap:36px;margin-top:22px"><div><div style="display:grid;grid-template-columns:270px 150px 1fr;gap:16px;padding-bottom:8px"><p class="lab">Call type</p><p class="lab">Handled by</p><p class="lab">What happens</p></div>{r}</div><div>{right}</div></div></div>'''}
for k,v in S2.items(): page(v.replace('<h1>','<h1 style="font-size:36px;max-width:1100px">'),k)
