import { json, bad, readJson, clean, isEmail, esc, db, caller, ensureUser, loginLink, sendMail, mailLayout, mailButton } from '../../../lib/core.js';

// Admin: open a course for someone by email (for payments outside the site).
export async function onRequestPost({ request, env }) {
  const who = await caller(env, request);
  if (!who || !who.profile || !who.profile.is_admin) return bad('Нет доступа.', 403);
  const b = await readJson(request);
  const email = clean(b.email, 160).toLowerCase();
  const course = clean(b.course, 40);
  if (!isEmail(email) || !course) return bad('Укажите email и курс.');
  const d = db(env);
  const [c] = await d.select('courses', `select=id,title&id=eq.${encodeURIComponent(course)}`);
  if (!c) return bad('Нет такого курса.');
  const userId = await ensureUser(env, { email, name: clean(b.name, 80) });
  await d.insert('enrollments', [{ user_id: userId, course_id: c.id, source: 'admin' }], true);
  if (b.notify) {
    const link = await loginLink(env, request, userId).catch(() => null);
    await sendMail(env, {
      to: email,
      subject: `Доступ к курсу «${c.title}» открыт`,
      html: mailLayout('Доступ открыт', `<p style="margin:0;line-height:1.6">Курс «${esc(c.title)}» уже в вашем личном кабинете.</p>${link ? mailButton(link, 'Войти в кабинет') : ''}`),
    });
  }
  return json({ ok: true });
}
