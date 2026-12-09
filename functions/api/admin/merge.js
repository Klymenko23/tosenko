import { json, bad, readJson, clean, caller, findProfile, mergeUsers, isTechEmail } from '../../../lib/core.js';

// Admin: joins two accounts of one student (for example Telegram and email).
export async function onRequestPost({ request, env }) {
  const who = await caller(env, request);
  if (!who || !who.profile || !who.profile.is_admin) return bad('Нет доступа.', 403);
  const b = await readJson(request);
  const a = await findProfile(env, clean(b.a, 160));
  const c = await findProfile(env, clean(b.b, 160));
  if (!a || !c) return bad(`Не нашли ${!a ? 'первый' : 'второй'} аккаунт. Проверьте почту или ник.`);
  if (a.id === c.id) return bad('Это один и тот же аккаунт.');
  // Keep the account with a real email so that both ways of signing in lead to it.
  const [keep, drop] = isTechEmail(a.email) && !isTechEmail(c.email) ? [c, a] : [a, c];
  if (!isTechEmail(keep.email) && !isTechEmail(drop.email)) return bad('У обоих аккаунтов своя почта. Объединять такие нельзя, откройте курс нужному вручную.');
  await mergeUsers(env, keep.id, drop.id);
  return json({ ok: true, kept: keep.email });
}
