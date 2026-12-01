const pw=require('playwright');
const I={search:'<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',design:'<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',deploy:'<circle cx="12" cy="12" r="10"/><polygon points="10 8 16 12 10 16 10 8"/>',optimize:'<polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/><polyline points="16 7 22 7 22 13"/>'};
(async()=>{const b=await pw.chromium.launch();const p=await b.newPage({viewport:{width:96,height:96},deviceScaleFactor:3});
for(const [k,v] of Object.entries(I)){await p.setContent(`<body style="margin:0;background:transparent"><svg width="96" height="96" viewBox="0 0 24 24" fill="none" stroke="#343E55" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" style="display:block;padding:20px;box-sizing:border-box">${v}</svg></body>`);await p.screenshot({path:`icon_${k}.png`,omitBackground:true});}
await b.close()})()
