/* Service worker mínimo para PWA — no cachea manifest ni icons */
self.addEventListener('install', function(e) {
  self.skipWaiting();
});
self.addEventListener('activate', function(e) {
  e.waitUntil(self.clients.claim());
});
self.addEventListener('fetch', function(e) {
  var url = new URL(e.request.url);
  if (url.pathname.endsWith('.png') || url.pathname.endsWith('.json')) {
    /* No cachear iconos ni manifest */
    e.respondWith(fetch(e.request));
    return;
  }
  e.respondWith(
    caches.open('journal-v2').then(function(cache) {
      return cache.match(e.request).then(function(cached) {
        return cached || fetch(e.request).then(function(response) {
          cache.put(e.request, response.clone());
          return response;
        });
      });
    })
  );
});
