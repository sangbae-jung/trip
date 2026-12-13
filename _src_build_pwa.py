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
 var EXEC="%s",TK="nx-token",authed=false,waitQ=[],cbs=[],sig="",busy=false,timer=null;
 function tk(){try{return localStorage.getItem(TK)||"";}catch(e){return "";}}
 function raw(fn,a){return fetch(EXEC,{method:"POST",headers:{"Content-Type":"text/plain;charset=utf-8"},body:JSON.stringify({fn:fn,args:a})}).then(function(r){return r.json();}).then(function(j){if(!j.ok)throw new Error(j.error||"ERR");return j.v;});}
 function run(fn){var a=[tk()].concat([].slice.call(arguments,1));return raw(fn,a).catch(function(e){if(/AUTH/.test(String(e&&e.message))){try{localStorage.removeItem(TK);}catch(x){}authed=false;showPin("다시 로그인 필요(PIN 변경 또는 30일 경과)");}throw e;});}
 function ready(){return authed?Promise.resolve():new Promise(function(r){waitQ.push(r);});}
 function setAuthed(){authed=true;document.getElementById("pin").style.display="none";var q=waitQ;waitQ=[];q.forEach(function(r){r();});poll();}
 function showPin(m,noIn){var b=document.getElementById("pin");b.style.display="flex";document.getElementById("pinM").textContent=m||"가족 PIN 숫자 6자리 입력";document.getElementById("pinI").style.display=noIn?"none":"";document.getElementById("pinE").textContent="";}
 function doLogin(){var i=document.getElementById("pinI"),v=(i.value||"").replace(/\\D/g,""),e=document.getElementById("pinE");if(v.length!==6){e.textContent="숫자 6자리 입력";return;}e.textContent="확인 중…";
  raw("login",[v]).then(function(r){if(r&&r.ok&&r.token){try{localStorage.setItem(TK,r.token);}catch(x){}i.value="";setAuthed();}else e.textContent=(r&&r.message)||"확인 실패";}).catch(function(){e.textContent="연결 실패 · 잠시 후 다시";});}
 function tick(ok){if(window.__gas.onTick)try{window.__gas.onTick(ok);}catch(e){}}
 function poll(){if(busy||!authed)return;busy=true;run("getState").then(function(st){busy=false;var s=JSON.stringify(st.plan||null);if(st.plan&&s!==sig){sig=s;cbs.forEach(function(cb){try{cb({data:function(){return st.plan;}});}catch(e){}});}tick(true);}).catch(function(){busy=false;tick(false);});}
 function start(){if(timer)return;timer=setInterval(function(){if(!document.hidden)poll();},10000);document.addEventListener("visibilitychange",function(){if(!document.hidden)poll();});}
 window.__gas={run:run,ready:ready,onPlan:function(cb){cbs.push(cb);start();},poll:poll,onTick:null};
 document.addEventListener("DOMContentLoaded",function(){document.getElementById("pinB").onclick=doLogin;document.getElementById("pinI").addEventListener("keydown",function(e){if(e.key==="Enter")doLogin();});
  if(tk()){authed=true;run("getState").then(function(){},function(){});setAuthed();}
  else raw("hello",[]).then(function(r){if(r.needPin)showPin("가족 PIN 미지정 · 구글 시트 설정 탭 pin_new 칸에 숫자 6자리 입력 필요",true);else if(r.locked)showPin("PIN 연속 불일치로 잠금 · 약 "+Math.ceil(r.locked/60000)+"분 후 다시",true);else showPin();}).catch(function(){showPin("연결 실패 · 인터넷 확인 후 새로고침",true);});
  if("serviceWorker" in navigator)navigator.serviceWorker.register("sw.js").catch(function(){});});
})();'''%EXEC
html='''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>우리 여행</title>
<meta name="theme-color" content="#f3f1ec"><meta name="robots" content="noindex,nofollow"><link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon-192.png?v=4"><link rel="apple-touch-icon" href="icon-192.png?v=4">
<style>html,body{margin:0;height:100%%;background:#f4f2ec;font-family:system-ui,-apple-system,"Noto Sans KR","Malgun Gothic",sans-serif;overscroll-behavior:none}
#pin{position:fixed;inset:0;z-index:300;background:#f4f2ec;display:none;align-items:center;justify-content:center;padding:24px}#pin .pb{width:100%%;max-width:340px;background:#fff;border:1px solid #e4e1d8;border-radius:18px;padding:24px;text-align:center}#pin .pt{font-size:20px;font-weight:800;margin-bottom:6px}#pin .pm{font-size:14px;color:#66635b;margin-bottom:14px}#pinI{width:100%%;box-sizing:border-box;font-size:24px;letter-spacing:.4em;text-align:center;padding:12px;border:1px solid #d6d3c8;border-radius:12px;min-height:54px}#pinB{width:100%%;margin-top:12px;min-height:50px;border:0;border-radius:12px;background:#1f6f5c;color:#fff;font-size:16px;font-weight:800}#pinE{min-height:20px;margin-top:10px;font-size:13px;color:#c92a2a;font-weight:700}
%s</style>
<script>%s</script><script>%s</script><script>window.__NX_SEED2=%s;</script></head><body>
<div id="pin"><div class="pb"><div class="pt">우리 여행</div><div class="pm" id="pinM">가족 PIN 숫자 6자리 입력</div><input id="pinI" type="password" inputmode="numeric" maxlength="6" autocomplete="off" aria-label="가족 PIN"><button type="button" id="pinB">들어가기</button><div id="pinE"></div></div></div>
%s
</body></html>'''%(lc,lj,shim,open('/home/claude/app/nx_seed2.json',encoding='utf-8').read().replace('<','\\u003c')+';window.__NX_ART='+(open('/home/claude/app/nx_art.json',encoding='utf-8').read().replace('/','\\/') if os.path.exists('/home/claude/app/nx_art.json') else '{}'),nx)
open(OUT+'index.html','w',encoding='utf-8').write(html)
json.dump({"name":"우리 여행","short_name":"우리 여행","start_url":"./","scope":"./","display":"standalone","orientation":"any","background_color":"#f4f2ec","theme_color":"#c2410c","lang":"ko","share_target":{"action":"share","method":"POST","enctype":"multipart/form-data","params":{"files":[{"name":"img","accept":["image/*","image/jpeg","image/png","image/webp","image/heic",".jpg",".jpeg",".png",".webp",".heic"]}]}},"icons":[{"src":"icon-192.png?v=4","sizes":"192x192","type":"image/png","purpose":"any"},{"src":"icon-512.png?v=4","sizes":"512x512","type":"image/png","purpose":"any"},{"src":"icon-512.png?v=4","sizes":"512x512","type":"image/png","purpose":"maskable"}]},open(OUT+'manifest.webmanifest','w',encoding='utf-8'),ensure_ascii=False)
open(OUT+'sw.js','w').write('''const C="trip-v5",SHC="trip-share";
self.addEventListener("install",e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(["./","manifest.webmanifest","icon-192.png"])).catch(()=>{}));});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C&&x!==SHC).map(x=>caches.delete(x)))).then(()=>self.clients.claim()));});
self.addEventListener("fetch",e=>{const u=new URL(e.request.url);
 if(e.request.method==="POST"&&u.origin===location.origin&&u.pathname.endsWith("/share")){e.respondWith((async()=>{try{const fd=await e.request.formData(),f=fd.get("img");if(f&&f.size){const c=await caches.open(SHC);await c.put("img",new Response(f,{headers:{"Content-Type":f.type||"image/jpeg"}}));}}catch(x){}return Response.redirect("./?shared=1",303);})());return;}
 if(e.request.method!=="GET"||u.origin!==location.origin)return;
 e.respondWith(fetch(e.request).then(r=>{const cp=r.clone();caches.open(C).then(c=>c.put(e.request,cp));return r;}).catch(()=>caches.match(e.request).then(r=>r||caches.match("./"))));});
''')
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
