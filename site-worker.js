/* Opt-in offline documentation fallback; no installer, catalogue or remote media cache. */
'use strict';
const prefix='gs-offline-guide:'+new URL(self.registration.scope).pathname+':';
const version=prefix+'r41-1';
const guide=new URL('offline-guide.html',self.registration.scope).href;
self.addEventListener('install',event=>event.waitUntil((async()=>{const cache=await caches.open(version);await cache.add(new Request(guide,{cache:'reload'}));await self.skipWaiting()})()));
self.addEventListener('activate',event=>event.waitUntil((async()=>{for(const key of await caches.keys())if(key.startsWith(prefix)&&key!==version)await caches.delete(key);await self.clients.claim()})()));
self.addEventListener('fetch',event=>{const req=event.request,u=new URL(req.url),scope=new URL(self.registration.scope);if(req.method!=='GET'||req.mode!=='navigate'||u.origin!==scope.origin||!u.pathname.startsWith(scope.pathname))return;event.respondWith((async()=>{try{return await fetch(req)}catch{const saved=await caches.match(guide,{cacheName:version});return saved||new Response('Offline documentation unavailable. Reconnect and enable the offline guide.',{status:503,headers:{'Content-Type':'text/plain; charset=utf-8'}})}})())});
