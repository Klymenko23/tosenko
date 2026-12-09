// Sends visitors from the technical *.pages.dev address to the main domain (taken from SITE_URL).
export async function onRequest({ request, env, next }) {
  const url = new URL(request.url);
  let main = '';
  try { main = new URL(env.SITE_URL || '').host; } catch (e) {}
  const isPagesDev = url.hostname.endsWith('.pages.dev');
  if (main && isPagesDev && url.host !== main && request.method === 'GET' && !url.pathname.startsWith('/api/')) {
    return Response.redirect(`https://${main}${url.pathname}${url.search}`, 301);
  }
  return next();
}
