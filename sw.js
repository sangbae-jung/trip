const C="trip-v5",SHC="trip-share";
self.addEventListener("install",e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(["./","manifest.webmanifest","icon-192.png"])).catch(()=>{}));});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C&&x!==SHC).map(x=>caches.delete(x)))).then(()=>self.clients.claim()));});
self.addEventListener("fetch",e=>{const u=new URL(e.request.url);
 if(e.request.method==="POST"&&u.origin===location.origin&&u.pathname.endsWith("/share")){e.respondWith((async()=>{try{const fd=await e.request.formData(),f=fd.get("img");if(f&&f.size){const c=await caches.open(SHC);await c.put("img",new Response(f,{headers:{"Content-Type":f.type||"image/jpeg"}}));}}catch(x){}return Response.redirect("./?shared=1",303);})());return;}
 if(e.request.method!=="GET"||u.origin!==location.origin)return;
 e.respondWith(fetch(e.request).then(r=>{const cp=r.clone();caches.open(C).then(c=>c.put(e.request,cp));return r;}).catch(()=>caches.match(e.request).then(r=>r||caches.match("./"))));});
