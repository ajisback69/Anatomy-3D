/* Offline: অ্যাপের খোলস আগেই রাখা; organ পেজ, 3D data, three.js আর font প্রথমবার খোলার সময় জমা হয়, পরে নেট ছাড়াও চলে। */
const V = 'a3d-v2', SHELL = ['./', 'index.html', 'app.css', 'app.js', 'catalog.js', 'manifest.webmanifest', 'icons/icon-192.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(V).then(c => c.addAll(SHELL)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== V).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const r = e.request; if (r.method !== 'GET') return;
  const u = new URL(r.url);
  const shell = u.origin === location.origin && /\/(|index\.html|app\.js|app\.css|catalog\.js)$/.test(u.pathname);
  if (shell) {   // খোলস: আগে নেট (নতুন সংস্করণ), না পেলে জমা
    e.respondWith(fetch(r).then(res => { const c = res.clone(); caches.open(V).then(x => x.put(r, c)); return res; }).catch(() => caches.match(r)));
    return;
  }
  e.respondWith(caches.match(r).then(hit => hit || fetch(r).then(res => {   // বাকি সব: আগে জমা, না থাকলে নেট থেকে এনে জমা
    if (res.ok || res.type === 'opaque') { const c = res.clone(); caches.open(V).then(x => x.put(r, c)); }
    return res;
  })));
});
