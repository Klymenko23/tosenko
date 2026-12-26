import { json, bad, readJson, clean, isEmail, esc, caller, sign, siteUrl, sendMail, mailLayout, mailButton } from '../../../lib/core.js';

// Student asks to add an email to the account: we send a confirmation link to that address.
export async function onRequestPost({ request, env }) {
  const who = await caller(env, request);
  if (!who) return bad('Войдите в кабинет ещё раз.', 401);
  const b = await readJson(request);
  const email = clean(b.email, 160).toLowerCase();
  if (!isEmail(email)) return bad('Проверьте email: похоже, в адресе ошибка.');
  if ((who.user.email || '').toLowerCase() === email) return json({ ok: true, same: true });
  if (!env.RESEND_API_KEY || !env.MAIL_FROM) return bad('Письма пока не подключены. Напишите нам в Telegram, привяжем почту вручную.', 503);
  const exp = Math.floor(Date.now() / 1000) + 86400;
  const s = await sign(env, ['email', who.user.id, email, exp]);
  const link = `${siteUrl(env, request)}/api/link/confirm?u=${who.user.id}&e=${encodeURIComponent(email)}&x=${exp}&s=${s}`;
  const sent = await sendMail(env, {
    to: email,
    subject: 'Подтвердите почту для кабинета',
    html: mailLayout('Подтвердите почту', `<p style="margin:0;line-height:1.6">Нажмите кнопку, чтобы привязать ${esc(email)} к вашему кабинету. Если вы покупали курсы с этой почты, они появятся в кабинете. Ссылка действует сутки.</p>${mailButton(link, 'Подтвердить почту')}<p style="margin:16px 0 0;color:#8A7884;font-size:13px">Если вы ничего не запрашивали, просто удалите это письмо.</p>`),
  });
  if (!sent) return bad('Не удалось отправить письмо. Попробуйте позже.', 502);
  return json({ ok: true });
}
