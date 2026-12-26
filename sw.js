/* 저장된 앱을 먼저 열고, 새 판은 뒤에서 모두 받은 뒤에만 바꿈 */
const V="8cba644bf4",C="trip-"+V,A="trip-art1",F=["./","manifest.webmanifest","icon-192.png","icon-512.png"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(C).then(c=>Promise.all(F.map(f=>fetch(new Request(f+"?b="+V,{cache:"no-store"})).then(r=>{if(!r.ok)throw new Error(f);if(f!=="./")return c.put(f,r);return r.clone().text().then(t=>{if(t.indexOf(V)<0)throw new Error("old");return c.put(f,r);});})))).then(()=>self.skipWaiting()));});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.indexOf("trip-")===0&&x!==C&&x!==A).map(x=>caches.delete(x)))).then(()=>self.clients.claim()));});
self.addEventListener("message",e=>{if(e.data==="ver"&&e.source)e.source.postMessage({ver:V});});
self.addEventListener("fetch",e=>{const u=new URL(e.request.url);
 if(e.request.method!=="GET"||u.origin!==location.origin)return;
 if(u.pathname.indexOf("/art1/")>=0){e.respondWith(caches.open(A).then(c=>c.match(u.pathname).then(m=>m||fetch(e.request).then(r=>{if(r.ok)c.put(u.pathname,r.clone());return r;}))));return;}
 const nav=e.request.mode==="navigate",home=new URL("./",location).pathname;
 if(nav&&u.pathname!==home&&u.pathname!==home+"index.html")return;
 e.respondWith(caches.open(C).then(c=>c.match(nav?"./":e.request,{ignoreSearch:true})).then(m=>m||fetch(e.request)));});
