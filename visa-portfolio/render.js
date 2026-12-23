const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file:///tmp/pdf/portfolio.html',{waitUntil:'networkidle'});
await p.pdf({path:'/tmp/pdf/portfolio.pdf',width:'297mm',height:'210mm',printBackground:true});
await b.close();})();
