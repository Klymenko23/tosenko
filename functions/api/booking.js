import { json, bad, readJson, clean, esc, db, caller, notifyAdmin } from '../../lib/core.js';

// Session booking from the site: saved for the cabinet and sent to Tatiana.
export async function onRequestPost({ request, env }) {
  const b = await readJson(request);
  if (b.website) return json({ ok: true });
  const row = {
    service: clean(b.service, 80),
    price: clean(b.price, 30),
    day_label: clean(b.day, 60),
    time_label: clean(b.time, 20),
    name: clean(b.name, 80),
    contact: clean(b.contact, 120),
    note: clean(b.note, 1000),
    source: clean(b.source, 20) || 'direct',
  };
  if (!row.service || !row.day_label || !row.time_label || !row.name || row.contact.length < 4) return bad('Заполните запись полностью.');
  const who = await caller(env, request).catch(() => null);
  if (who) row.user_id = who.user.id;
  const [saved] = await db(env).insert('bookings', [row]);

  const tgLink = row.contact.startsWith('@') ? `\n<a href="https://t.me/${esc(row.contact.slice(1))}">Написать в Telegram</a>` : '';
  await notifyAdmin(env,
    `📅 <b>Новая запись</b>\n${esc(row.service)} (${esc(row.price)})\n${esc(row.day_label)}, ${esc(row.time_label)} по Киеву\n\n${esc(row.name)}\n${esc(row.contact)}${row.note ? `\n\nЗапрос: ${esc(row.note)}` : ''}${tgLink}`);
  return json({ ok: true, id: saved && saved.id });
}
