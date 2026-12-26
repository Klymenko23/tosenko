import { json, bad, readJson, clean, isEmail, db, siteUrl, notifyAdmin, esc, caller } from '../../lib/core.js';
import { hmacMd5 } from '../../lib/md5.js';

// Builds a signed WayForPay payment for a product and stores a pending order.
export async function onRequestPost({ request, env }) {
  const b = await readJson(request);
  const email = clean(b.email, 160).toLowerCase();
  const name = clean(b.name, 80);
  const phone = clean(b.phone, 40);
  if (!name) return bad('Укажите имя.');
  if (!isEmail(email)) return bad('Проверьте email.');
  const d = db(env);
  // A signed-in student gets the course in the same cabinet, even if she types another email.
  const me = await caller(env, request).catch(() => null);
  const userId = me ? me.user.id : null;
  const ids = [clean(b.product, 40)];
  if (b.bump) ids.push('bump');
  const rows = await d.select('products', `select=*&id=in.(${ids.map(encodeURIComponent).join(',')})&active=eq.true`);
  const items = ids.map((id) => rows.find((r) => r.id === id)).filter((r) => r && r.amount);
  if (!items.length || items[0].id !== ids[0]) return bad('Этот продукт сейчас недоступен.');
  const currency = items[0].currency;
  const list = items.filter((i) => i.currency === currency);
  const amount = list.reduce((s, i) => s + Number(i.amount), 0);

  const site = siteUrl(env, request);
  if (!env.WFP_MERCHANT || !env.WFP_SECRET) {
    // Until online payment is connected: save the request and hand the buyer to Tatyana in Telegram.
    const id = `TT-${Date.now().toString(36)}-${Math.random().toString(36).slice(2, 7)}`;
    await d.insert('orders', [{ id, product_id: ids[0], user_id: userId, email, name, phone, amount, currency, status: 'pending',
      source: clean(b.source, 20) || 'direct', raw: { products: list.map((i) => i.id), manual: true } }]).catch(() => {});
    await notifyAdmin(env, `🛒 <b>Хотят купить</b>\n${esc(list.map((i) => i.title).join(', '))} · ${amount} ${currency}\n${esc(name)}\n${esc(email)}${phone ? `\n${esc(phone)}` : ''}`);
    const text = encodeURIComponent(`Здравствуйте! Хочу купить: ${list.map((i) => i.title).join(', ')}. Меня зовут ${name}.`);
    return json({ ok: true, redirect: `https://t.me/Tatyanatosenko?text=${text}` });
  }
  const domain = env.WFP_DOMAIN || new URL(site).host;
  const orderReference = `TT-${Date.now().toString(36)}-${Math.random().toString(36).slice(2, 7)}`;
  const orderDate = Math.floor(Date.now() / 1000);
  const fields = {
    merchantAccount: env.WFP_MERCHANT,
    merchantAuthType: 'SimpleSignature',
    merchantDomainName: domain,
    orderReference,
    orderDate,
    amount: amount.toFixed(2),
    currency,
    productName: list.map((i) => i.title),
    productPrice: list.map((i) => Number(i.amount).toFixed(2)),
    productCount: list.map(() => 1),
    clientFirstName: name,
    clientEmail: email,
    clientPhone: phone,
    language: 'RU',
    returnUrl: `${site}/api/return?p=${encodeURIComponent(ids[0])}&o=${encodeURIComponent(orderReference)}&k=${hmacMd5(env.WFP_SECRET, 'return;' + orderReference)}`,
    serviceUrl: `${site}/api/wfp`,
  };
  const signString = [fields.merchantAccount, fields.merchantDomainName, orderReference, orderDate, fields.amount, currency,
    ...fields.productName, ...fields.productCount, ...fields.productPrice].join(';');
  fields.merchantSignature = hmacMd5(env.WFP_SECRET, signString);

  await d.insert('orders', [{
    id: orderReference, product_id: ids[0], user_id: userId, email, name, phone, amount, currency, status: 'pending',
    source: clean(b.source, 20) || 'direct', raw: { products: list.map((i) => i.id) },
  }]);

  return json({ ok: true, action: 'https://secure.wayforpay.com/pay', fields });
}
