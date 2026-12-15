t CACHE_NAME = 'calc-cache-v1';
const urlsToCache = [
  './',
  './index.html',
  './manifest.json'
];

// ติดตั้งและบันทึกไฟล์ลงเครื่อง
self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then(cache => cache.addAll(urlsToCache))
  );
});

// ดึงข้อมูลจากแคชเมื่อไม่มีเน็ต
self.addEventListener('fetch', event => {
  event.respondWith(
    caches.match(event.request)
      .then(response => response || fetch(event.request))
  );
});
