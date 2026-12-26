import { json, bad, readJson, clean, db, caller, ensureUser, sign, siteUrl } from '../../../lib/core.js';

// Admin: a personal sign-in link into the buyer's cabinet for an order (works every time, does not expire),
// with the order's courses opened there. For buyers who paid but landed in another cabinet.
export async function onRequestPost({ request, env }) {
  const who = await caller(env, request);
  if (!who || !who.profile || !who.profile.is_admin) return bad('Нет доступа.', 403);
  const b = await readJson(request);
  const id = clean(b.order, 80);
  if (!id) return bad('Нет номера заказа.');
  const d = db(env);
  const [order] = await d.select('orders', `select=*&id=eq.${encodeURIComponent(id)}`);
  if (!order) return bad('Заказ не найден.');
  if (order.status !== 'paid') return bad('Этот заказ не оплачен.');
  const userId = order.user_id || await ensureUser(env, { email: String(order.email || '').toLowerCase(), name: order.name });
  if (!order.user_id) await d.update('orders', `id=eq.${encodeURIComponent(order.id)}`, { user_id: userId });
  const products = (order.raw && order.raw.products) || [order.product_id];
  const links = await d.select('product_courses', `select=course_id&product_id=in.(${products.map(encodeURIComponent).join(',')})`);
  if (links.length) await d.insert('enrollments', links.map((l) => ({ user_id: userId, course_id: l.course_id, source: order.id })), true);
  const link = `${siteUrl(env, request)}/api/enter?u=${userId}&s=${await sign(env, ['enter', userId])}`;
  return json({ ok: true, link });
}
