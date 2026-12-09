import { json, bad, readJson, clean, isEmail, esc, db, notifyAdmin, sendMail, mailLayout, mailButton, siteUrl } from '../../lib/core.js';

// Free meditation by email: saves the contact, sends the letter, tells Tatiana.
export async function onRequestPost({ request, env }) {
  const b = await readJson(request);
  if (b.website) return json({ ok: true });
  const email = clean(b.email, 160).toLowerCase();
  const name = clean(b.name, 80);
  if (!isEmail(email)) return bad('Проверьте email.');

  await db(env).insert('leads', [{
    kind: 'gift', name, email, source: clean(b.source, 40) || 'site', utm: b.utm && typeof b.utm === 'object' ? b.utm : null,
  }]);

  const listen = env.MEDITATION_URL || `${siteUrl(env, request)}/meditatsiya`;
  await sendMail(env, {
    to: email,
    subject: 'Ваша медитация «Активация любви»',
    html: mailLayout(`${name ? esc(name) + ', в' : 'В'}аш подарок`,
      `<p style="margin:0 0 10px;line-height:1.6">Спасибо, что заглянули. Вот медитация «Активация любви». Слушайте в тишине, когда никто не отвлекает.</p>
      ${listen ? mailButton(listen, 'Слушать медитацию') : ''}
      <p style="margin:18px 0 0;line-height:1.6;color:#5A4756">Если захотите идти глубже, загляните в курсы Татьяны.</p>`),
  });

  await notifyAdmin(env, `🎁 <b>Медитация по email</b>\n${esc(name || 'Без имени')}\n${esc(email)}${b.source ? `\nИсточник: ${esc(b.source)}` : ''}`);
  return json({ ok: true });
}
