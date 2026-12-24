const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file:///tmp/pdf/v3.html',{waitUntil:'networkidle'});
await p.pdf({path:'/tmp/pdf/v3.pdf',width:'297mm',height:'210mm',printBackground:true});
await b.close();})();
