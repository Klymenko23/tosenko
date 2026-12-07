import { json, readJson, clean, db } from '../../lib/core.js';

// Counts a visit once per browser session, with where the visitor came from.
export async function onRequestPost({ request, env }) {
  const b = await readJson(request);
  const ua = request.headers.get('user-agent') || '';
  if (/bot|crawl|spider|preview|headless/i.test(ua)) return json({ ok: true });
  await db(env).insert('visits', [{
    source: clean(b.source, 20) || 'direct',
    page: clean(b.page, 120),
    utm: b.utm && typeof b.utm === 'object' ? b.utm : null,
    country: request.headers.get('cf-ipcountry') || null,
    mobile: /mobile|iphone|android/i.test(ua),
  }]).catch(() => {});
  return json({ ok: true });
}
