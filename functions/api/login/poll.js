import { json, bad, readJson, clean, db, ensureUser, loginLink } from '../../../lib/core.js';

// The browser asks: has this login been confirmed in the bot? If yes, it gets a one-time sign-in token.
export async function onRequestPost({ request, env }) {
  const b = await readJson(request);
  const n = clean(b.n, 40);
  if (!/^[0-9a-f]{20}$/.test(n)) return bad('Неверный запрос.');
  const d = db(env);
  const since = new Date(Date.now() - 15 * 60 * 1000).toISOString();
  const [row] = await d.select('leads', `select=*&kind=eq.login&contact=eq.${n}&created_at=gte.${since}&limit=1`);
  if (!row || !row.telegram_id) return json({ ok: true, wait: true });
  await d.auth(`/rest/v1/leads?id=eq.${row.id}`, { method: 'DELETE' });
  const userId = await ensureUser(env, { telegram: { id: Number(row.telegram_id), username: row.telegram_username, first_name: row.name }, name: row.name });
  const link = await loginLink(env, request, userId);
  return json({ ok: true, hash: new URL(link).searchParams.get('t') });
}
