// Point this check only at the disposable loopback Edge debugging session.
import assert from 'node:assert/strict';
import fs from 'node:fs/promises';
import path from 'node:path';
import {spawn} from 'node:child_process';
import {once} from 'node:events';
const port=Number(process.env.VALIDTRACE_PORT||8765);
const root='http://127.0.0.1:'+port;
const debug='http://127.0.0.1:'+Number(process.env.VALIDTRACE_BROWSER_PORT||9229);
const dir=path.resolve(process.env.VALIDTRACE_BROWSER_EVIDENCE || 'local-data/browser-check');
await fs.mkdir(dir,{recursive:true});
const target=await fetch(debug+'/json/new?'+encodeURIComponent(root),{method:'PUT'}).then(r=>r.json());
const socket=new WebSocket(target.webSocketDebuggerUrl);
await new Promise((resolve,reject)=>{socket.onopen=resolve;socket.onerror=reject;});
const pending=new Map();let sequence=0;
socket.onmessage=e=>{const m=JSON.parse(e.data);if(pending.has(m.id)){const [ok,no]=pending.get(m.id);pending.delete(m.id);m.error?no(Error(m.error.message)):ok(m.result);}};
function send(method,params={}){return new Promise((ok,no)=>{const id=++sequence;pending.set(id,[ok,no]);socket.send(JSON.stringify({id,method,params}));});}
async function js(expression){const r=await send('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description||r.exceptionDetails.text);return r.result.value;}
const pause=ms=>new Promise(r=>setTimeout(r,ms));
async function until(expr){for(let i=0;i<80;i++){if(await js(expr))return;await pause(100);}throw Error('Timed out waiting for '+expr);}
const name='Synthetic browser QA '+Date.now();
try{
 await until("document.querySelector('#name')");
 await js("document.querySelector('#name').value="+JSON.stringify(name)+";document.querySelector('form button').click()");
 await until("Array.from(document.querySelectorAll('#list a')).some(a=>a.textContent==="+JSON.stringify(name)+")");
 await js("Array.from(document.querySelectorAll('#list a')).find(a=>a.textContent==="+JSON.stringify(name)+").click()");
 await until("document.querySelector('#notice')?.textContent==='Workspace loaded.'");
 await js("document.querySelector('#synthetic').click();document.querySelector('#load').click()");
 await until("document.querySelectorAll('#history details').length===3");
 for(let i=0;i<3;i++){
  await js("document.querySelector('#history button').closest('details').open=true;document.querySelector('#history button').click()");
  await until("document.querySelectorAll('#history button').length==="+(2-i));
 }
 await js("document.querySelector('#new').selectedIndex=1;document.querySelector('#new').dispatchEvent(new Event('change'));document.querySelector('#run').click()");
 await until("document.querySelector('#findings table')");
 await js("Array.from(document.querySelectorAll('#findings button')).find(b=>b.textContent==='Mark accepted').click()");
 await until("document.querySelector('#findings article').textContent.includes('Current source snapshot · accepted')");
 const download=path.resolve('local-data/browser-downloads');await fs.mkdir(download,{recursive:true});
 await send('Browser.setDownloadBehavior',{behavior:'allow',downloadPath:download});
 const filename=await js("document.querySelector('#findings a').download");
 await js("document.querySelector('#findings a').click()");
 let report;
 for(let i=0;i<60;i++){try{report=JSON.parse(await fs.readFile(path.join(download,filename),'utf8'));break;}catch{await pause(100);}}
 assert.equal(report.review_history.at(-1).actor,'synthetic automation');
 assert.equal(report.result.status,'verified_difference');assert.equal(report.sources.length,3);
 assert.equal(report.result.witness.old,true);assert.equal(report.result.witness.new,false);
  const viewports=[];
 for(const width of [1440,1024,768,390]){
  await send('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false});
  await js("document.querySelector('#reports').scrollIntoView()");
  await pause(150);
  const metrics=await js("({width:innerWidth,client:document.documentElement.clientWidth,content:document.documentElement.scrollWidth,labels:[...document.querySelectorAll('input,select')].every(e=>e.labels.length>0)})");
  assert.equal(metrics.width,width);assert.ok(metrics.content<=metrics.client);assert.equal(metrics.labels,true);
  const img=await send('Page.captureScreenshot',{format:'png'});
  await fs.writeFile(path.join(dir,'review-'+width+'.png'),Buffer.from(img.data,'base64'));
  viewports.push(metrics);
 }
 await js("document.querySelector('header a').focus()");
 await send('Input.dispatchKeyEvent',{type:'keyDown',key:'Tab',windowsVirtualKeyCode:9});
 await send('Input.dispatchKeyEvent',{type:'keyUp',key:'Tab',windowsVirtualKeyCode:9});
 const keyboard=await js("document.activeElement.textContent");assert.equal(keyboard,'Compare revisions');
 const url=await js('location.href');
  // Reopen this disposable browser project through a fresh service process on the same SQLite file.
 let restarted=false,stale=false;
 if(process.env.VALIDTRACE_BROWSER_DB){
  const restartPort=Number(process.env.VALIDTRACE_RESTART_PORT);
  const nextRoot='http://127.0.0.1:'+restartPort;
  const start=()=>spawn(process.env.VALIDTRACE_PYTHON,['-m','backend.app'],{
   env:{...process.env,VALIDTRACE_PORT:String(restartPort),VALIDTRACE_DB:process.env.VALIDTRACE_BROWSER_DB},
   stdio:'ignore',windowsHide:true});
  async function ready(child){
   for(let i=0;i<60;i++){if(child.exitCode!==null)throw Error('Fresh service failed');
    try{if((await fetch(nextRoot+'/api/health')).ok)return;}catch{}await pause(100);}
   throw Error('Fresh service did not respond');
  }
  async function stop(child){if(child.exitCode!==null)return;const ended=once(child,'exit');child.kill();await ended;}
  let child=start();
  try{
   await ready(child);
   await send('Page.navigate',{url:url.replace(root,nextRoot)});
   await until("document.querySelector('#findings a')?.download==="+JSON.stringify(filename));
   await stop(child);child=start();await ready(child);await send('Page.reload',{ignoreCache:true});
   await until("document.querySelector('#findings a')?.download==="+JSON.stringify(filename));restarted=true;
   const fixture=path.resolve('local-data/browser-revised-rule.json');
   const rule=JSON.parse(await fs.readFile('samples/VT-001/new.json','utf8'));
   rule.expression=['all',['ge','t','2'],['le','t','5']];await fs.writeFile(fixture,JSON.stringify(rule));
   const tree=await send('DOM.getDocument');const f=await send('DOM.querySelector',{nodeId:tree.root.nodeId,selector:'#file'});
   await send('DOM.setFileInputFiles',{nodeId:f.nodeId,files:[fixture]});
   await js("document.querySelector('#req').value='VT-001';document.querySelector('#upload button').click()");
   await until("document.querySelector('#findings article')?.textContent.includes('Stale source snapshot')");
   assert.equal(await js("document.querySelectorAll('#findings button').length"),0);
   assert.equal(await js("document.querySelectorAll('#history details').length"),4);stale=true;
  }finally{await stop(child);}
 }
 const summary={url,restarted,stale,report:report.id,download:filename,actor:report.review_history.at(-1).actor,viewports,keyboard,backend:report.result.backend,witness:report.result.witness};
 await fs.writeFile(path.join(dir,'workflow.json'),JSON.stringify(summary,null,2));console.log(summary);
}finally{socket.close();}
