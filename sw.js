/* 저장된 앱을 먼저 열고, 새 판은 뒤에서 모두 받은 뒤에만 바꿈 */
const V="5f4c9815e4",C="trip-"+V,A="trip-art1",F=["./","manifest.webmanifest","icon-192.png","icon-512.png"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(C).then(c=>Promise.all(F.map(f=>fetch(new Request(f+"?b="+V,{cache:"no-store"})).then(r=>{if(!r.ok)throw new Error(f);if(f!=="./")return c.put(f,r);return r.clone().text().then(t=>{if(t.indexOf(V)<0)throw new Error("old");return c.put(f,r);});})))).then(()=>self.skipWaiting()));});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.indexOf("trip-")===0&&x!==C&&x!==A).map(x=>caches.delete(x)))).then(()=>self.clients.claim()));});
self.addEventListener("message",e=>{if(e.data==="ver"&&e.source)e.source.postMessage({ver:V});});
self.addEventListener("fetch",e=>{const u=new URL(e.request.url);
 /* 공유받은 장소 글과 그림: 주소에 남기지 않고 휴대폰 안에만 잠깐 보관 */
 if(e.request.method==="POST"&&u.origin===location.origin&&u.pathname===new URL("./share",location).pathname){e.respondWith(e.request.formData().then(f=>caches.open("inbox-trip").then(c=>{const g=f.getAll("img").find(x=>x&&x.size&&/^image\//.test(x.type));return g?c.put("img",new Response(g,{headers:{"Content-Type":g.type}})):c.put("in",new Response(JSON.stringify({title:f.get("title")||"",text:f.get("text")||"",url:f.get("url")||"",at:Date.now()})));})).catch(()=>{}).then(()=>Response.redirect("./",303)));return;}
 if(e.request.method!=="GET"||u.origin!==location.origin)return;
 if(u.pathname.indexOf("/art1/")>=0){e.respondWith(caches.open(A).then(c=>c.match(u.pathname).then(m=>m||fetch(e.request).then(r=>{if(r.ok)c.put(u.pathname,r.clone());return r;}))));return;}
 const nav=e.request.mode==="navigate",home=new URL("./",location).pathname;
 if(nav&&u.pathname!==home&&u.pathname!==home+"index.html")return;
 e.respondWith(caches.open(C).then(c=>c.match(nav?"./":e.request,{ignoreSearch:true})).then(m=>m||fetch(e.request)));});
