// Keeps the Bible app working offline on the GitHub page.
const CACHE = 'church-bible-v2';
const SHELL = ['./', 'index.html', 'manifest.webmanifest', 'icon-192.png', 'icon-512.png', 'firebase-config.js'];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  // Sync traffic always goes to the network.
  if (/firestore|googleapis\.com|identitytoolkit|securetoken/.test(url.hostname)) return;
  // The page and sermon list: try the network first so updates show, fall back to the saved copy.
  if (req.mode === 'navigate' || url.pathname.endsWith('/sermons/index.json') || url.pathname.endsWith('index.html')) {
    e.respondWith(fetch(req).then(r => { const c = r.clone(); caches.open(CACHE).then(x => x.put(req, c)); return r; })
      .catch(() => caches.match(req).then(r => r || caches.match('index.html'))));
    return;
  }
  // The Bible text is saved in the app itself, so let it load normally.
  // The Bible texts and study data are saved inside the app (IndexedDB), so let them load normally.
  if (/\/(web|kjv|vul|lex|easton|topics|xref|places|people|orig|map)\.json$/.test(url.pathname) || url.pathname.includes('/il/')) return;
  // Everything else (icons, fonts, sync code): saved copy first, then the network.
  e.respondWith(caches.match(req).then(r => r || fetch(req).then(res => {
    if (res.ok || res.type === 'opaque') { const c = res.clone(); caches.open(CACHE).then(x => x.put(req, c)); }
    return res;
  })));
});
