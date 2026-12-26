import { json, esc, db, ensureUser, loginLink, sendMail, mailLayout, mailButton, notifyAdmin, tg, isEmail, isTechEmail, setEmail } from '../../lib/core.js';
import { hmacMd5 } from '../../lib/md5.js';

export async function readBody(request) {
  const text = await request.text();
  try {
    return JSON.parse(text);
  } catch {
    // Some setups send the JSON as the single key of a form body.
    const params = new URLSearchParams(text);
    const first = [...params.keys()][0];
    try { return JSON.parse(first); } catch { return {}; }
  }
}

function answer(env, orderReference) {
  const time = Math.floor(Date.now() / 1000);
  const status = 'accept';
  return json({ orderReference, status, time, signature: hmacMd5(env.WFP_SECRET, [orderReference, status, time].join(';')) });
}

export function signedByWfp(env, b) {
  const expected = hmacMd5(env.WFP_SECRET, [b.merchantAccount, b.orderReference, b.amount, b.currency, b.authCode,
    b.cardPan, b.transactionStatus, b.reasonCode].join(';'));
  return Boolean(b.orderReference) && b.merchantSignature === expected;
}

// Payment result from WayForPay: opens access and sends the login link.
export async function onRequestPost({ request, env }) {
  const b = await readBody(request);
  if (!signedByWfp(env, b)) return json({ ok: false }, 403);
  await processPayment(env, request, b);
  return answer(env, b.orderReference);
}

// Opens access once per order; safe to call again (from the buyer's return too). Returns the buyer's user id when paid.
export async function processPayment(env, request, b) {
  const d = db(env);
  const [order] = await d.select('orders', `select=*&id=eq.${encodeURIComponent(b.orderReference)}`);
  if (!order) return null;
  if (b.transactionStatus !== 'Approved') {
    if (order.status !== 'paid') await d.update('orders', `id=eq.${encodeURIComponent(order.id)}`, { status: String(b.transactionStatus || 'failed').toLowerCase() });
    return order.status === 'paid' ? order.user_id : null;
  }
  if (order.status === 'paid') return order.user_id;

  const email = (b.email || order.email || '').toLowerCase();
  const userId = order.user_id || await ensureUser(env, { email, name: order.name });
  await d.update('orders', `id=eq.${encodeURIComponent(order.id)}`, { status: 'paid', paid_at: new Date().toISOString(), user_id: userId, raw: { ...(order.raw || {}), wfp: b } });

  // Paid from a Telegram-only cabinet: the email from the order becomes its login,
  // so signing in by email later opens the same cabinet instead of an empty new one.
  if (isEmail(email)) {
    const [acc] = await d.select('profiles', `select=email&id=eq.${encodeURIComponent(userId)}`).catch(() => []);
    if (acc && isTechEmail(acc.email)) {
      const taken = await d.select('profiles', `select=id&email=eq.${encodeURIComponent(email)}&limit=1`).catch(() => [{}]);
      if (!taken.length) await setEmail(env, userId, email).catch(() => null);
      else if (taken[0].id && taken[0].id !== userId) await notifyAdmin(env, `ℹ️ ${esc(email)} оплатила из кабинета через Telegram, а эта почта уже есть в другом кабинете. Пусть привяжет Telegram в «Настройках входа», кабинеты объединятся.`);
    }
  }

  const products = (order.raw && order.raw.products) || [order.product_id];
  const links = await d.select('product_courses', `select=course_id&product_id=in.(${products.map(encodeURIComponent).join(',')})`);
  if (links.length) {
    await d.insert('enrollments', links.map((l) => ({ user_id: userId, course_id: l.course_id, source: order.id })), true);
  }

  const link = await loginLink(env, request, userId).catch(() => null);
  const group = (products.includes('kundalini') || products.includes('test1')) ? (env.KUNDALINI_GROUP || 'https://t.me/+edcHuhu3ztxkMWUy') : '';
  if (group) {
    const [prof] = await d.select('profiles', `select=telegram_id&id=eq.${encodeURIComponent(userId)}`).catch(() => []);
    if (prof && prof.telegram_id) await tg(env, 'sendMessage', { chat_id: prof.telegram_id, text: '🧘‍♀️ Оплата прошла, добро пожаловать в Пространство Кундалини! Вход в группу по кнопке ниже.', reply_markup: { inline_keyboard: [[{ text: 'Войти в группу', url: group }]] } }).catch(() => null);
  }
  await sendMail(env, {
    to: email,
    subject: 'Доступ к курсу открыт',
    html: mailLayout('Спасибо, оплата прошла',
      (group ? `<p style="margin:0 0 10px;line-height:1.6">Добро пожаловать в Пространство Кундалини! Нажмите кнопку, чтобы войти в закрытую группу в Telegram.</p>
      ${mailButton(group, 'Войти в группу')}
      <p style="margin:14px 0 10px;line-height:1.6">Ссылка также лежит в личном кабинете.</p>` : `<p style="margin:0 0 10px;line-height:1.6">Курс уже ждёт вас в личном кабинете. Нажмите кнопку, чтобы войти без пароля.</p>`) + `
      ${link ? mailButton(link, 'Войти в кабинет') : ''}
      <p style="margin:18px 0 0;line-height:1.6;color:#5A4756">Номер заказа: ${esc(order.id)}</p>`),
  });
  await notifyAdmin(env, `💳 <b>Оплата</b>\n${esc(order.name)} · ${esc(email)}\n${esc(products.join(', '))}\n${esc(b.amount)} ${esc(b.currency)}`);
  return userId;
}
