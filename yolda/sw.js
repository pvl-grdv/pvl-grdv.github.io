const key='yolda-1'
self.addEventListener('install',e=>e.waitUntil(caches.open(key).then(c=>c.add('./')).then(()=>self.skipWaiting())))
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()))
self.addEventListener('fetch',e=>{
 if(e.request.mode!=='navigate'||!['','index.html'].includes(new URL(e.request.url).pathname.split('/').pop()))return
 e.respondWith((async()=>{const c=await caches.open(key);try{const r=await fetch(e.request);if(r.ok)await c.put('./',r.clone());return r.ok?r:(await c.match('./'))||r}catch{return c.match('./')}})())
})
