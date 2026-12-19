/* Opt-in offline documentation fallback; never substitute a binary or release record. */
'use strict';
const scope=new URL(self.registration.scope);
const prefix='gs-offline-guide:'+scope.pathname+':';
const version=prefix+'r41-1';
const guide=new URL('offline-guide.html',scope).href;
const products=['opsis','gearwin','media','crawler','kombos','chronikologio','hellenika','world-literature','enfia','opsis-ui','features'];
const routes=new Set(['','index.html','support.html','showcase.html','offline-guide.html',...products.flatMap(p=>[p+'/',p+'/index.html',p+'.html'])]);
self.addEventListener('install',event=>event.waitUntil((async()=>{
 const response=await fetch(new Request(guide,{cache:'reload',redirect:'error'}));
 if(!response.ok||!response.headers.get('content-type')?.includes('text/html'))throw Error('Offline manual unavailable');
 const cache=await caches.open(version);await cache.put(guide,response);await self.skipWaiting();
})()));
self.addEventListener('activate',event=>event.waitUntil((async()=>{for(const key of await caches.keys())if(key.startsWith(prefix)&&key!==version)await caches.delete(key);await self.clients.claim()})()));
self.addEventListener('fetch',event=>{
 const req=event.request,u=new URL(req.url);
 if(req.method!=='GET'||req.mode!=='navigate'||u.origin!==scope.origin||!u.pathname.startsWith(scope.pathname)||!routes.has(u.pathname.slice(scope.pathname.length)))return;
 event.respondWith((async()=>{try{return await fetch(req,{cache:'no-store'})}catch{const saved=await caches.match(guide,{cacheName:version});return saved||new Response('Offline documentation unavailable. Reconnect and enable the offline guide.',{status:503,headers:{'Content-Type':'text/plain; charset=utf-8'}})}})());
});
