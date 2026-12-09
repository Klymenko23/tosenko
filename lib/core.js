// Shared helpers for the server functions.

export const json = (data, status = 200, headers = {}) =>
  new Response(JSON.stringify(data), {
    status,
    headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store', ...headers },
  });

export const bad = (message, status = 400) => json({ ok: false, error: message }, status);

export async function readJson(request) {
  try {
    return await request.json();
  } catch {
    return {};
  }
}

export const clean = (v, max = 300) => (typeof v === 'string' ? v.trim().slice(0, max) : '');
export const isEmail = (v) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v);
export const esc = (s) => String(s ?? '').replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

export function siteUrl(env, request) {
  return (env.SITE_URL || new URL(request.url).origin).replace(/\/$/, '');
}

// Supabase (service role, server side only) ------------------------------
export function db(env) {
  const base = env.SUPABASE_URL.replace(/\/$/, '');
  const key = env.SUPABASE_SERVICE_KEY;
  // New Supabase secret keys (sb_secret_...) go only in the apikey header; old JWT keys also as Bearer.
  const headers = { apikey: key, 'content-type': 'application/json', ...(key.startsWith('eyJ') ? { authorization: `Bearer ${key}` } : {}) };

  async function call(path, init = {}) {
    const res = await fetch(base + path, { ...init, headers: { ...headers, ...(init.headers || {}) } });
    const text = await res.text();
    const data = text ? JSON.parse(text) : null;
    if (!res.ok) throw new Error(`${res.status} ${path}: ${text.slice(0, 300)}`);
    return data;
  }

  return {
    select: (table, query) => call(`/rest/v1/${table}?${query}`),
    insert: (table, rows, upsert = false) =>
      call(`/rest/v1/${table}`, {
        method: 'POST',
        headers: { prefer: `return=representation${upsert ? ',resolution=merge-duplicates' : ''}` },
        body: JSON.stringify(rows),
      }),
    update: (table, query, patch) =>
      call(`/rest/v1/${table}?${query}`, { method: 'PATCH', headers: { prefer: 'return=representation' }, body: JSON.stringify(patch) }),
    auth: call,
    base,
  };
}

// Finds a user by email or creates one, returns the auth user id.
export async function ensureUser(env, { email, name, telegram }) {
  const d = db(env);
  if (email) {
    const found = await d.select('profiles', `select=id&email=eq.${encodeURIComponent(email.toLowerCase())}&limit=1`);
    if (found.length) return found[0].id;
  }
  if (telegram) {
    const found = await d.select('profiles', `select=id&telegram_id=eq.${telegram.id}&limit=1`);
    if (found.length) return found[0].id;
  }
  const address = email ? email.toLowerCase() : `tg${telegram.id}@users.noreply.tosenkotheta.com`;
  const user = await d.auth('/auth/v1/admin/users', {
    method: 'POST',
    body: JSON.stringify({ email: address, email_confirm: true, user_metadata: { name: name || '' } }),
  });
  if (telegram) {
    await d.update('profiles', `id=eq.${user.id}`, {
      telegram_id: telegram.id,
      telegram_username: telegram.username || null,
      name: name || telegram.first_name || '',
    });
  }
  return user.id;
}

// One-time login link for an existing user.
export async function loginLink(env, request, userId, next = '/kabinet') {
  const d = db(env);
  const users = await d.auth(`/auth/v1/admin/users/${userId}`);
  const res = await d.auth('/auth/v1/admin/generate_link', {
    method: 'POST',
    body: JSON.stringify({ type: 'magiclink', email: users.email, options: { redirect_to: siteUrl(env, request) + next } }),
  });
  const hash = res.hashed_token || (res.properties && res.properties.hashed_token);
  return `${siteUrl(env, request)}${next}${next.includes('?') ? '&' : '?'}t=${hash}`;
}

// Who is calling: checks the visitor's access token with Supabase.
export async function caller(env, request) {
  const token = (request.headers.get('authorization') || '').replace(/^Bearer\s+/i, '');
  if (!token) return null;
  const res = await fetch(env.SUPABASE_URL.replace(/\/$/, '') + '/auth/v1/user', {
    headers: { apikey: env.SUPABASE_SERVICE_KEY, authorization: `Bearer ${token}` },
  });
  if (!res.ok) return null;
  const user = await res.json();
  const rows = await db(env).select('profiles', `select=*&id=eq.${user.id}`);
  return { user, profile: rows[0] || null };
}

// Telegram ------------------------------------------------------------------
export async function tg(env, method, payload) {
  if (!env.TG_BOT_TOKEN) return null;
  if (/^(send|copyMessage|forwardMessage)/.test(method) && payload && payload.protect_content === undefined) payload = { ...payload, protect_content: true };
  const res = await fetch(`https://api.telegram.org/bot${env.TG_BOT_TOKEN}/${method}`, {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify(payload),
  });
  return res.json();
}

export async function notifyAdmin(env, html) {
  // Everyone listed in TG_ADMIN_CHAT_ID plus every admin who has signed in through the bot.
  const ids = new Set(String(env.TG_ADMIN_CHAT_ID || '').split(',').map((s) => s.trim()).filter(Boolean));
  try {
    const admins = await db(env).select('profiles', 'select=telegram_id&is_admin=eq.true&telegram_id=not.is.null');
    admins.forEach((a) => ids.add(String(a.telegram_id)));
  } catch (e) {}
  await Promise.all([...ids].map((chat_id) => tg(env, 'sendMessage', { chat_id, text: html, parse_mode: 'HTML', disable_web_page_preview: true, protect_content: false })));
}

// Email ---------------------------------------------------------------------
export async function sendMail(env, { to, subject, html }) {
  if (!env.RESEND_API_KEY || !env.MAIL_FROM) return false;
  const res = await fetch('https://api.resend.com/emails', {
    method: 'POST',
    headers: { authorization: `Bearer ${env.RESEND_API_KEY}`, 'content-type': 'application/json' },
    body: JSON.stringify({ from: env.MAIL_FROM, to: [to], subject, html }),
  });
  return res.ok;
}

export function mailLayout(title, inner) {
  return `<!doctype html><html lang="ru"><body style="margin:0;background:#FBF7F4;font-family:Arial,sans-serif;color:#2A1626">
<div style="max-width:520px;margin:0 auto;padding:32px 20px">
<div style="font-size:18px;font-weight:bold;margin-bottom:24px">Татьяна Тосенко</div>
<div style="background:#FFFFFF;border-radius:20px;padding:28px">
<h1 style="margin:0 0 14px;font-size:22px;line-height:1.25">${title}</h1>
${inner}
</div>
<p style="font-size:12px;color:#8A7884;margin-top:20px">Вы получили это письмо, потому что оставили адрес на сайте Татьяны Тосенко.</p>
</div></body></html>`;
}

export const mailButton = (href, text) =>
  `<p style="margin:22px 0 6px"><a href="${href}" style="display:inline-block;background:#D62F73;color:#FFFFFF;text-decoration:none;font-weight:bold;padding:14px 26px;border-radius:999px">${text}</a></p>`;

// Signed short tokens (links that prove who asked) ---------------------------
async function hmacHex(env, text) {
  const secret = env.LINK_SECRET || env.SUPABASE_SERVICE_KEY || '';
  const key = await crypto.subtle.importKey('raw', new TextEncoder().encode(secret), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const sig = await crypto.subtle.sign('HMAC', key, new TextEncoder().encode(text));
  return [...new Uint8Array(sig)].map((b) => b.toString(16).padStart(2, '0')).join('');
}

export async function sign(env, parts) {
  return hmacHex(env, parts.join('|'));
}

export async function verify(env, parts, sig, len = 64) {
  if (!sig) return false;
  const good = (await hmacHex(env, parts.join('|'))).slice(0, len);
  if (good.length !== sig.length) return false;
  let diff = 0;
  for (let i = 0; i < good.length; i++) diff |= good.charCodeAt(i) ^ sig.charCodeAt(i);
  return diff === 0;
}

export const isTechEmail = (e) => /@users\.noreply\.tosenkotheta\.com$/i.test(e || '');

// Finds a student by email, @username or Telegram id.
export async function findProfile(env, who) {
  const d = db(env);
  const v = String(who || '').trim();
  if (!v) return null;
  if (isEmail(v)) {
    const r = await d.select('profiles', `select=*&email=eq.${encodeURIComponent(v.toLowerCase())}&limit=1`);
    return r[0] || null;
  }
  if (/^\d{5,15}$/.test(v)) {
    const r = await d.select('profiles', `select=*&telegram_id=eq.${v}&limit=1`);
    return r[0] || null;
  }
  const nick = v.replace(/^@/, '').replace(/^https?:\/\/t\.me\//i, '');
  if (!/^\w{3,40}$/.test(nick)) return null;
  const r = await d.select('profiles', `select=*&telegram_username=ilike.${encodeURIComponent(nick)}&limit=1`);
  return r[0] || null;
}

// Moves courses, progress, orders and bookings of one account into another and removes the empty one.
export async function mergeUsers(env, keepId, dropId) {
  if (!keepId || !dropId || keepId === dropId) return null;
  const d = db(env);
  const [keep] = await d.select('profiles', `select=*&id=eq.${keepId}`);
  const [drop] = await d.select('profiles', `select=*&id=eq.${dropId}`);
  if (!keep || !drop) return null;
  const en = await d.select('enrollments', `select=course_id,source,created_at&user_id=eq.${dropId}`);
  if (en.length) await d.insert('enrollments', en.map((e) => ({ ...e, user_id: keepId })), true);
  const pr = await d.select('progress', `select=lesson_id,done_at&user_id=eq.${dropId}`);
  if (pr.length) await d.insert('progress', pr.map((p) => ({ ...p, user_id: keepId })), true);
  await d.update('orders', `user_id=eq.${dropId}`, { user_id: keepId });
  await d.update('bookings', `user_id=eq.${dropId}`, { user_id: keepId });
  const patch = {};
  if (!keep.name && drop.name) patch.name = drop.name;
  if (!keep.phone && drop.phone) patch.phone = drop.phone;
  if (drop.is_admin) patch.is_admin = true;
  if (drop.telegram_id && !keep.telegram_id) {
    await d.update('profiles', `id=eq.${dropId}`, { telegram_id: null });
    patch.telegram_id = drop.telegram_id;
    patch.telegram_username = drop.telegram_username;
  }
  if (Object.keys(patch).length) await d.update('profiles', `id=eq.${keepId}`, patch);
  await d.auth(`/auth/v1/admin/users/${dropId}`, { method: 'DELETE' });
  return drop;
}

// Gives an account a real email so the student can also sign in by email.
export async function setEmail(env, userId, email) {
  const d = db(env);
  email = email.toLowerCase();
  await d.auth(`/auth/v1/admin/users/${userId}`, { method: 'PUT', body: JSON.stringify({ email, email_confirm: true }) });
  await d.update('profiles', `id=eq.${userId}`, { email });
}
