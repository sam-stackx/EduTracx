self.addEventListener('install', event => {
  event.waitUntil(
    caches.open('v1').then(cache => 
      cache.addAll([
        '/login.html',
        '/signup.html',
        '/dashboard.html',
        '/attendance.html',
        '/performance.html',
        '/history.html',
        '/settings.html',
        '/styles.css',
        '/script.js'
      ])
    )
  );
});

self.addEventListener('fetch', event => {
  event.respondWith(
    caches.match(event.request).then(response => response || fetch(event.request))
  );
});