const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1260,height:900}});
await p.goto('file://'+process.argv[2],{waitUntil:'networkidle'});await p.waitForTimeout(1500);
await p.emulateMedia({media:'print'});
await p.pdf({path:process.argv[3],format:'A4',landscape:true,printBackground:true,scale:0.72,
 displayHeaderFooter:true,headerTemplate:'<span></span>',
 footerTemplate:'<div style="width:100%;font-size:7px;color:#7F8A88;padding:0 10mm;display:flex;justify-content:space-between;font-family:sans-serif"><span>'+(process.argv[4]||'')+'</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>',
 margin:{top:'10mm',bottom:'13mm',left:'10mm',right:'10mm'}});
await b.close();})();
