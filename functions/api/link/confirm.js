import { db, verify, mergeUsers, setEmail, siteUrl, notifyAdmin, esc } from '../../../lib/core.js';

// Email confirmation: joins an account that already uses this email and makes the email the login.
export async function onRequestGet({ request, env }) {
  const q = new URL(request.url).searchParams;
  const u = q.get('u') || '', e = (q.get('e') || '').toLowerCase(), x = Number(q.get('x') || 0);
  const site = siteUrl(env, request);
  const back = (k) => Response.redirect(`${site}/kabinet?linked=${k}#profile`, 302);
  if (!/^[0-9a-f-]{36}$/.test(u) || !e || x < Date.now() / 1000) return back('expired');
  if (!(await verify(env, ['email', u, e, x], q.get('s')))) return back('expired');
  const d = db(env);
  try {
    const other = await d.select('profiles', `select=id&email=eq.${encodeURIComponent(e)}&limit=1`);
    if (other[0] && other[0].id !== u) await mergeUsers(env, u, other[0].id);
    await setEmail(env, u, e);
    await notifyAdmin(env, `🔗 Ученица привязала почту ${esc(e)}`);
    return back('email');
  } catch (err) {
    await notifyAdmin(env, `⚠️ Привязка почты ${esc(e)}: ${esc(err.message).slice(0, 300)}`);
    return back('error');
  }
}
