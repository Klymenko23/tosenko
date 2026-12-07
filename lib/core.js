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
  return `${siteUrl(env, request)}${next}?t=${hash}`;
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
  const res = await fetch(`https://api.telegram.org/bot${env.TG_BOT_TOKEN}/${method}`, {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify(payload),
  });
  return res.json();
}

export async function notifyAdmin(env, html) {
  if (!env.TG_ADMIN_CHAT_ID) return;
  const ids = String(env.TG_ADMIN_CHAT_ID).split(',').map((s) => s.trim()).filter(Boolean);
  await Promise.all(ids.map((chat_id) => tg(env, 'sendMessage', { chat_id, text: html, parse_mode: 'HTML', disable_web_page_preview: true })));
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
