import os
import re,json,base64,io
from PIL import Image,ImageDraw
OUT='/home/claude/pwa/'
EXEC='https://script.google.com/macros/s/AKfycbzMDR094P7FAQ4cXuT28nSY5ecNj9Yp1h-R8gZms19NxAjTC-VRuKTYG6Po_yuIaosG/exec'
nx=open('nx.html',encoding='utf-8').read()
lc=open('/home/claude/lib/leaflet/leaflet.css',encoding='utf-8').read()
lc=re.sub(r'/\*.*?\*/','',lc,flags=re.S);lc=re.sub(r'[^{}]*\{[^{}]*url\([^)]*\)[^{}]*\}','',lc)
lj=open('/home/claude/lib/leaflet/leaflet.js',encoding='utf-8').read().replace('</script>','<\\/script>')
lj=re.sub(r'\n//# sourceMappingURL=.*','',lj)
shim='''(function(){
 var EXEC="%s",TK="nx-token",authed=false,waitQ=[],cbs=[],sig="",busy=false,timer=null,lastT=0,seen=false,lkT=null,act=Date.now(),chgAt=Date.now(),pollAt=0;
 function was(){try{return !!(localStorage.getItem("nx-was")||localStorage.getItem(TK))&&(localStorage.getItem("nx_db")||"").length>50;}catch(e){return false;}}
 function tk(){try{return localStorage.getItem(TK)||"";}catch(e){return "";}}
 var LIM={uploadPhoto:120000,getPhoto:60000,staticMap:60000};
 function raw(fn,a){var c=window.AbortController?new AbortController():null,tm=c&&setTimeout(function(){c.abort();},LIM[fn]||30000),end=function(){clearTimeout(tm);};var q=raw0(fn,a,c);q.then(end,end);return q;}
 function raw0(fn,a,c){return fetch(EXEC,{method:"POST",signal:c?c.signal:undefined,headers:{"Content-Type":"text/plain;charset=utf-8"},body:JSON.stringify({fn:fn,args:a})}).then(function(r){return r.json();}).then(function(j){if(!j.ok)throw new Error(j.error||"ERR");return j.v;});}
 function run(fn){var a=[tk()].concat([].slice.call(arguments,1));return raw(fn,a).catch(function(e){if(/AUTH/.test(String(e&&e.message))){try{localStorage.removeItem(TK);}catch(x){}authed=false;if(!seen){var m0="다시 로그인 필요(PIN 변경 또는 30일 경과)";showPin(m0);hello(m0);}tick(false);}throw e;});}
 function ready(){return authed?Promise.resolve():new Promise(function(r){waitQ.push(r);});}
 function setAuthed(){authed=true;seen=false;clearTimeout(lkT);try{localStorage.setItem("nx-was","1");}catch(e){}document.getElementById("pin").style.display="none";var q=waitQ;waitQ=[];q.forEach(function(r){r();});poll();}
 function showPin(m,noIn){var b=document.getElementById("pin");b.style.display="flex";document.getElementById("pinM").textContent=m||"가족 PIN 숫자 6자리 입력";document.getElementById("pinI").style.display=noIn?"none":"";document.getElementById("pinB").style.display=noIn?"none":"";document.getElementById("pinV").style.display=was()?"":"none";document.getElementById("pinE").textContent="";}
 function hello(m){return raw("hello",[]).then(function(r){if(authed)return;if(r.needPin)showPin("가족 PIN이 아직 없음 · 구글 시트 「설정」의 pin_new 칸에 숫자 6자리 입력",true);else if(r.locked){if(!seen)showPin("여러 번 틀려 잠김 · 약 "+Math.ceil(r.locked/60000)+"분 뒤 입력 칸이 다시 나옴",true);clearTimeout(lkT);lkT=setTimeout(hello,Math.min(r.locked+1500,6e5));}else if(!seen&&document.getElementById("pinI").style.display==="none")showPin(m);}).catch(function(){if(!authed&&!seen&&!m)showPin("연결 실패 · 인터넷 확인 후 다시 열기",true);});}
 function doLogin(){var i=document.getElementById("pinI"),v=(i.value||"").replace(/\\D/g,""),e=document.getElementById("pinE");if(v.length!==6){e.textContent="숫자 6자리 입력";return;}e.textContent="확인 중…";
  raw("login",[v]).then(function(r){if(r&&r.ok&&r.token){try{localStorage.setItem(TK,r.token);}catch(x){}i.value="";setAuthed();}else{e.textContent=(r&&r.message)||"PIN 확인 안 됨 · 다시 입력";if(r&&r.code==="locked")hello();}}).catch(function(){e.textContent="연결 실패 · 잠시 후 다시";});}
 function tick(ok){if(window.__gas.onTick)try{window.__gas.onTick(ok);}catch(e){}}
 function poll(){if(busy||!authed)return;busy=true;pollAt=Date.now();run("getState",lastT).then(function(st){busy=false;if(st&&st.same===true){tick(true);return;}if(st.plan&&st.plan.t)lastT=st.plan.t;chgAt=Date.now();var s=JSON.stringify(st.plan||null);if(st.plan&&s!==sig){sig=s;cbs.forEach(function(cb){try{cb({data:function(){return st.plan;}});}catch(e){}});}tick(true);}).catch(function(){busy=false;tick(false);});}
 function start(){if(timer)return;timer=setInterval(function(){if(document.hidden)return;var idle=Date.now()-Math.max(act,chgAt)>120000;if(!idle||Date.now()-pollAt>=59000)poll();},10000);document.addEventListener("visibilitychange",function(){if(!document.hidden)poll();});}
 window.__gas={run:run,ready:ready,onPlan:function(cb){cbs.push(cb);start();},poll:poll,onTick:null,need:function(){return !authed&&seen;},pin:function(){seen=false;showPin();hello();}};
 document.addEventListener("DOMContentLoaded",function(){document.getElementById("pinB").onclick=doLogin;document.getElementById("pinI").addEventListener("keydown",function(e){if(e.key==="Enter")doLogin();});
  if(tk()){authed=true;run("getState").then(function(){},function(){});setAuthed();}
  else{document.getElementById("pinI").style.display="none";hello();}document.getElementById("pinV").onclick=function(){seen=true;document.getElementById("pin").style.display="none";tick(false);};
  ["pointerdown","keydown"].forEach(function(n){document.addEventListener(n,function(){act=Date.now();},true);});
  setTimeout(function(){if(window.__nx)return;var d=document.createElement("div");d.style.cssText="position:fixed;inset:0;z-index:400;background:#f4f2ec;display:flex;align-items:center;justify-content:center;padding:24px";d.innerHTML=\'<div style="max-width:340px;background:#fff;border-radius:18px;padding:24px;text-align:center"><b style="font-size:18px">앱을 열지 못함</b><p style="font-size:14px;color:#525d58">자료는 그대로 있음 · 직전 판으로 열기</p><a href="prev/" style="display:block;background:#1f6f5c;color:#fff;font-weight:800;padding:14px;border-radius:12px;text-decoration:none">직전 판으로 열기</a></div>\';document.body.appendChild(d);},4000);
  if("serviceWorker" in navigator){var sw=navigator.serviceWorker,ask=function(){if(sw.controller)sw.controller.postMessage("ver");},told=false,chk=0;
   sw.addEventListener("message",function(e){if(e.data&&e.data.ver&&e.data.ver!=="@@BUILD@@"&&!told){told=true;window.dispatchEvent(new Event("nxnew"));}});
   sw.addEventListener("controllerchange",ask);
   sw.register("sw.js",{updateViaCache:"none"}).then(function(g){chk=Date.now();document.addEventListener("visibilitychange",function(){if(!document.hidden&&Date.now()-chk>600000){chk=Date.now();g.update().catch(function(){});}});}).catch(function(){});}});
})();'''%EXEC
html='''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>우리 여행</title>
<meta name="theme-color" content="#f3f1ec"><meta name="robots" content="noindex,nofollow"><link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon-192.png?v=6"><link rel="apple-touch-icon" href="icon-192.png?v=6">
<style>html,body{margin:0;height:100%%;background:#f4f2ec;font-family:system-ui,-apple-system,"Noto Sans KR","Malgun Gothic",sans-serif;overscroll-behavior:none}
#pin{position:fixed;inset:0;z-index:300;background:#f4f2ec;display:none;align-items:center;justify-content:center;padding:24px}#pin .pb{width:100%%;max-width:340px;background:#fff;border:1px solid #e4e1d8;border-radius:18px;padding:24px;text-align:center}#pin .pt{font-size:20px;font-weight:800;margin-bottom:6px}#pin .pm{font-size:14px;color:#66635b;margin-bottom:14px}#pinI{width:100%%;box-sizing:border-box;font-size:24px;letter-spacing:.4em;text-align:center;padding:12px;border:1px solid #d6d3c8;border-radius:12px;min-height:54px}#pinB{width:100%%;margin-top:12px;min-height:50px;border:0;border-radius:12px;background:#1f6f5c;color:#fff;font-size:16px;font-weight:800}#pinV{width:100%%;margin-top:8px;min-height:48px;border:1px solid #1f6f5c;border-radius:12px;background:#fff;color:#1f6f5c;font-size:15px;font-weight:800}#pinE{min-height:20px;margin-top:10px;font-size:13px;color:#c92a2a;font-weight:700}
%s</style>
<script>%s</script><script>%s</script><script>window.__NX_SEED2=%s;</script></head><body>
<div id="pin"><div class="pb"><div class="pt">우리 여행</div><div class="pm" id="pinM">가족 PIN 숫자 6자리 입력</div><input id="pinI" type="password" inputmode="numeric" maxlength="6" autocomplete="off" aria-label="가족 PIN"><button type="button" id="pinB">들어가기</button><button type="button" id="pinV" style="display:none">저장된 일정만 보기</button><div id="pinE"></div></div></div>
%s
</body></html>'''%(lc,lj,shim,open('/home/claude/app/nx_seed2.json',encoding='utf-8').read().replace('<','\\u003c')+';window.__NX_ART='+(open('/home/claude/app/nx_art.json',encoding='utf-8').read().replace('/','\\/') if os.path.exists('/home/claude/app/nx_art.json') else '{}'),nx)
import hashlib
BUILD=hashlib.sha256(html.encode()).hexdigest()[:10]
html=html.replace('@@BUILD@@',BUILD)
open(OUT+'index.html','w',encoding='utf-8').write(html)
json.dump({"name":"우리 여행","short_name":"우리 여행","start_url":"./","scope":"./","display":"standalone","background_color":"#f4f2ec","theme_color":"#c2410c","lang":"ko","id":"/trip/","share_target":{"action":"./share","method":"POST","enctype":"multipart/form-data","params":{"title":"title","text":"text","url":"url","files":[{"name":"img","accept":["image/*","image/png","image/jpeg","image/webp"]}]}},"icons":[{"src":"icon-192.png?v=6","sizes":"192x192","type":"image/png","purpose":"any"},{"src":"icon-512.png?v=6","sizes":"512x512","type":"image/png","purpose":"any"},{"src":"icon-512.png?v=6","sizes":"512x512","type":"image/png","purpose":"maskable"}]},open(OUT+'manifest.webmanifest','w',encoding='utf-8'),ensure_ascii=False)
open(OUT+'sw.js','w').write('''/* 저장된 앱을 먼저 열고, 새 판은 뒤에서 모두 받은 뒤에만 바꿈 */
const V="@@BUILD@@",C="trip-"+V,A="trip-art1",F=["./","manifest.webmanifest","icon-192.png","icon-512.png"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(C).then(c=>Promise.all(F.map(f=>fetch(new Request(f+"?b="+V,{cache:"no-store"})).then(r=>{if(!r.ok)throw new Error(f);if(f!=="./")return c.put(f,r);return r.clone().text().then(t=>{if(t.indexOf(V)<0)throw new Error("old");return c.put(f,r);});})))).then(()=>self.skipWaiting()));});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.indexOf("trip-")===0&&x!==C&&x!==A).map(x=>caches.delete(x)))).then(()=>self.clients.claim()));});
self.addEventListener("message",e=>{if(e.data==="ver"&&e.source)e.source.postMessage({ver:V});});
self.addEventListener("fetch",e=>{const u=new URL(e.request.url);
 /* 공유받은 장소 글과 그림: 주소에 남기지 않고 휴대폰 안에만 잠깐 보관 */
 if(e.request.method==="POST"&&u.origin===location.origin&&u.pathname===new URL("./share",location).pathname){e.respondWith(e.request.formData().then(f=>caches.open("inbox-trip").then(c=>{const g=f.getAll("img").find(x=>x&&x.size&&/^image\\//.test(x.type));return g?c.put("img",new Response(g,{headers:{"Content-Type":g.type}})):c.put("in",new Response(JSON.stringify({title:f.get("title")||"",text:f.get("text")||"",url:f.get("url")||"",at:Date.now()})));})).catch(()=>{}).then(()=>Response.redirect("./",303)));return;}
 if(e.request.method!=="GET"||u.origin!==location.origin)return;
 if(u.pathname.indexOf("/art1/")>=0){e.respondWith(caches.open(A).then(c=>c.match(u.pathname).then(m=>m||fetch(e.request).then(r=>{if(r.ok)c.put(u.pathname,r.clone());return r;}))));return;}
 const nav=e.request.mode==="navigate",home=new URL("./",location).pathname;
 if(nav&&u.pathname!==home&&u.pathname!==home+"index.html")return;
 e.respondWith(caches.open(C).then(c=>c.match(nav?"./":e.request,{ignoreSearch:true})).then(m=>m||fetch(e.request)));});
'''.replace('@@BUILD@@',BUILD))
def icon(sz,pad):
    S=sz*4;im=Image.new('RGBA',(S,S),(0,0,0,0));d=ImageDraw.Draw(im)
    if pad:d.rectangle([0,0,S,S],fill='#1f6f5c')
    else:d.rounded_rectangle([0,0,S-1,S-1],radius=int(S*.22),fill='#1f6f5c')
    k=.62 if pad else .78;cx=S/2;cy=S*.44;r=S*.2*k/.78
    d.polygon([(cx-r*.86,cy+r*.5),(cx+r*.86,cy+r*.5),(cx,cy+r*2.1)],fill='#fff');d.ellipse([cx-r,cy-r,cx+r,cy+r],fill='#fff');d.ellipse([cx-r*.42,cy-r*.42,cx+r*.42,cy+r*.42],fill='#e8590c')
    return im.resize((sz,sz),Image.LANCZOS)
pass
import os
print({f:os.path.getsize(OUT+f) for f in os.listdir(OUT)})
