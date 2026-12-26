import { loginLink } from '../../lib/core.js';
import { readBody, signedByWfp, processPayment } from './wfp.js';

// WayForPay sends the buyer back with a POST. A signed, approved payment signs the buyer
// straight into the cabinet; anything else lands on the thank-you page.
export async function onRequest({ request, env }) {
  const url = new URL(request.url);
  const p = url.searchParams.get('p') || '';
  const thanks = `${url.origin}/dyakuyu?p=${encodeURIComponent(p)}`;
  if (request.method !== 'POST' || !env.WFP_SECRET) return Response.redirect(thanks, 303);
  try {
    const b = await readBody(request);
    if (signedByWfp(env, b) && b.transactionStatus === 'Approved') {
      const userId = await processPayment(env, request, b);
      if (userId) {
        const link = await loginLink(env, request, userId, `/kabinet?paid=${encodeURIComponent(p)}`);
        return Response.redirect(link, 303);
      }
    }
  } catch (e) { /* fall back to the thank-you page */ }
  return Response.redirect(thanks, 303);
}
