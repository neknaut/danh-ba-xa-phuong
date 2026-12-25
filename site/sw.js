const prefix = "vn-admin-" + self.registration.scope;
const version = prefix + "BUILD_REVISION";
self.addEventListener("install", e => e.waitUntil(caches.open(version).then(cache =>
  cache.addAll(["./","index.html","style.css","app.js","explore.js","apidocs.js","search.js","icon.svg",
    "manifest.webmanifest","site-data.json","api/v1/coverage.json","api/v1/quality.json"]))));
self.addEventListener("activate", e => e.waitUntil((async () => {
  for (const name of await caches.keys()) if (name.startsWith(prefix) && name !== version) await caches.delete(name);
  await self.clients.claim();
})()));
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET" || !e.request.url.startsWith(self.registration.scope)) return;
  const path = e.request.url.slice(self.registration.scope.length);
  if (path.includes("?") || (path.startsWith("api/") &&
      !/^api\/v1\/(coverage|quality|search\/villages|communes\/\d{5}\/villages)\.json$/.test(path))) return;
  e.respondWith((async () => {
    const cache = await caches.open(version);
    try {
      const response = await fetch(e.request);
      if (response.ok) await cache.put(e.request, response.clone()).catch(() => {});
      return response;
    } catch {
      return await cache.match(e.request) || Response.error();
    }
  })());
});
