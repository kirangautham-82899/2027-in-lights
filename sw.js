/* 2027 in lights: lets the page open without a connection.
   Pages are fetched fresh when online and fall back to the saved copy when not.
   Wishes are never stored here: they live in the browser's own storage. */
const CACHE = 'lights2027-v2';
const CORE = ['./', 'manifest.webmanifest', 'favicon.ico', 'apple-touch-icon.png', 'icon-192.png', 'icon-512.png', 'icon-maskable-512.png'];
const FONTS = /^https:\/\/fonts\.(googleapis|gstatic)\.com\//;

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k.startsWith('lights2027-') && k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

const put = (req, res) => {
  if (res && (res.ok || res.type === 'opaque')) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); }
  return res;
};

self.addEventListener('fetch', e => {
  const req = e.request, url = new URL(req.url);
  if (req.method !== 'GET') return;
  if (url.pathname.startsWith('/_vercel/')) return; // analytics: never cache

  // the page itself: network first, so updates arrive straight away; saved copy when offline or very slow
  if (req.mode === 'navigate') {
    const key = url.origin + url.pathname; // each page keeps its own copy; ignore ?utm and similar
    e.respondWith((async () => {
      const net = fetch(req).then(res => put(key, res));
      const slow = new Promise(r => setTimeout(r, 4000)).then(() => caches.match(key));
      try {
        const res = await Promise.race([net, slow.then(c => c || net)]);
        return res || await net;
      } catch (_) {
        return (await caches.match(key)) || (await caches.match('./')) || Response.error();
      }
    })());
    return;
  }

  // icons, pictures and fonts: saved copy first, refreshed in the background
  if (url.origin === location.origin || FONTS.test(req.url)) {
    e.respondWith(caches.match(req).then(hit => {
      const net = fetch(req).then(res => put(req, res)).catch(() => hit);
      return hit || net;
    }));
  }
});
