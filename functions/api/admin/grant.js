import { json, bad, readJson, clean, isEmail, esc, db, caller, ensureUser, loginLink, sendMail, mailLayout, mailButton, findProfile, isTechEmail, tg } from '../../../lib/core.js';

// Admin: open a course for a student by email, @username or Telegram id.
export async function onRequestPost({ request, env }) {
  const who = await caller(env, request);
  if (!who || !who.profile || !who.profile.is_admin) return bad('Нет доступа.', 403);
  const b = await readJson(request);
  const raw = clean(b.who || b.email, 160);
  const course = clean(b.course, 40);
  if (!raw || !course) return bad('Укажите почту или ник и курс.');
  const d = db(env);
  const [c] = await d.select('courses', `select=id,title&id=eq.${encodeURIComponent(course)}`);
  if (!c) return bad('Нет такого курса.');
  let person = await findProfile(env, raw);
  if (!person) {
    if (!isEmail(raw)) return bad('Не нашли ученицу с таким ником. Пусть один раз зайдёт в кабинет через бота, или укажите её почту.');
    const id = await ensureUser(env, { email: raw.toLowerCase(), name: clean(b.name, 80) });
    [person] = await d.select('profiles', `select=*&id=eq.${id}`);
  }
  await d.insert('enrollments', [{ user_id: person.id, course_id: c.id, source: 'admin' }], true);
  let sent = '';
  if (b.notify) {
    const link = await loginLink(env, request, person.id).catch(() => null);
    if (person.telegram_id) {
      const r = await tg(env, 'sendMessage', {
        chat_id: person.telegram_id, parse_mode: 'HTML',
        text: `🎉 <b>Доступ открыт</b>\n\nКурс «${esc(c.title)}» уже в вашем личном кабинете.`,
        reply_markup: link ? { inline_keyboard: [[{ text: '👤 Открыть кабинет', url: link }]] } : undefined,
      }).catch(() => null);
      if (r && r.ok) sent = 'telegram';
    }
    if (!sent && person.email && !isTechEmail(person.email)) {
      const ok = await sendMail(env, {
        to: person.email,
        subject: `Доступ к курсу «${c.title}» открыт`,
        html: mailLayout('Доступ открыт', `<p style="margin:0;line-height:1.6">Курс «${esc(c.title)}» уже в вашем личном кабинете.</p>${link ? mailButton(link, 'Войти в кабинет') : ''}`),
      });
      if (ok) sent = 'email';
    }
  }
  return json({ ok: true, sent, name: person.name || '', email: isTechEmail(person.email) ? '' : person.email, telegram: person.telegram_username || '' });
}
