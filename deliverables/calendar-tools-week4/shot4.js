const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1540,height:900},deviceScaleFactor:1.5});
for(const n of ['Paolo','Maria','Khristopher']){await p.goto('file://'+__dirname+'/cal4/v.html#'+n);await p.reload();await p.waitForTimeout(300);await p.screenshot({path:'/home/user/paolo-vault/deliverables/cal-week4-'+n+'.png',fullPage:true});}
await b.close()})();
