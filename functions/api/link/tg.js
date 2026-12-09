import { json, bad, caller, sign } from '../../../lib/core.js';

// Student signed in by email asks to add Telegram: returns a one-time bot link.
export async function onRequestPost({ request, env }) {
  const who = await caller(env, request);
  if (!who) return bad('Войдите в кабинет ещё раз.', 401);
  if (!env.TG_BOT_NAME) return bad('Бот пока не подключён.', 503);
  const id = who.user.id.replace(/-/g, '');
  const exp = Math.floor(Date.now() / 1000 + 1800).toString(36).padStart(7, '0');
  const s = (await sign(env, ['tg', id, exp])).slice(0, 16);
  return json({ ok: true, url: `https://t.me/${env.TG_BOT_NAME}?start=link_${id}${exp}${s}` });
}
