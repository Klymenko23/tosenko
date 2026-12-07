import { json, tg, siteUrl } from '../../lib/core.js';

// One-time bot connection: open /api/setup?key=SETUP_KEY after deploy.
export async function onRequestGet({ request, env }) {
  const key = new URL(request.url).searchParams.get('key');
  if (!env.SETUP_KEY || key !== env.SETUP_KEY) return json({ ok: false }, 403);
  const hook = await tg(env, 'setWebhook', {
    url: `${siteUrl(env, request)}/api/tg`,
    secret_token: env.TG_WEBHOOK_SECRET || undefined,
    allowed_updates: ['message'],
  });
  const me = await tg(env, 'getMe', {});
  return json({ ok: true, webhook: hook, bot: me && me.result && me.result.username });
}
