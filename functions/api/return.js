import { loginLink, db } from '../../lib/core.js';
import { hmacMd5 } from '../../lib/md5.js';
import { readBody, signedByWfp, processPayment } from './wfp.js';

const wait = (ms) => new Promise((r) => setTimeout(r, ms));

// WayForPay sends the buyer back here after paying. A paid order signs the buyer straight
// into the cabinet that holds the course; anything else lands on the thank-you page.
export async function onRequest({ request, env }) {
  const url = new URL(request.url);
  const p = url.searchParams.get('p') || '';
  const ref = url.searchParams.get('o') || '';
  const key = url.searchParams.get('k') || '';
  const thanks = `${url.origin}/dyakuyu?p=${encodeURIComponent(p)}`;
  if (!env.WFP_SECRET) return Response.redirect(thanks, 303);
  try {
    let userId = null;
    // 1) The POST WayForPay sends, when it carries a valid signature.
    if (request.method === 'POST') {
      const b = await readBody(request).catch(() => ({}));
      if (signedByWfp(env, b) && b.transactionStatus === 'Approved') userId = await processPayment(env, request, b);
    }
    // 2) The order this link was made for (the key proves the link came from our checkout):
    //    wait a few seconds for WayForPay's confirmation to mark it paid.
    if (!userId && ref && key === hmacMd5(env.WFP_SECRET, 'return;' + ref)) {
      const d = db(env);
      for (let i = 0; i < 6 && !userId; i++) {
        const [order] = await d.select('orders', `select=status,user_id,paid_at&id=eq.${encodeURIComponent(ref)}`);
        if (!order) break;
        if (order.status === 'paid' && order.user_id && Date.now() - new Date(order.paid_at).getTime() < 2 * 3600e3) userId = order.user_id;
        else if (order.status !== 'pending' && order.status !== 'created' && order.status !== 'paid') break;
        else await wait(1500);
      }
    }
    if (userId) return Response.redirect(await loginLink(env, request, userId, '/kabinet'), 303);
  } catch (e) { /* fall back to the thank-you page */ }
  return Response.redirect(thanks, 303);
}
