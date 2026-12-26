import { verify, loginLink, siteUrl } from '../../lib/core.js';

// Personal sign-in link a student can keep: each open makes a fresh one-time sign-in and opens the cabinet.
export async function onRequestGet({ request, env }) {
  const q = new URL(request.url).searchParams;
  const u = q.get('u') || '';
  const site = siteUrl(env, request);
  if (!/^[0-9a-f-]{36}$/.test(u) || !(await verify(env, ['enter', u], q.get('s')))) return Response.redirect(`${site}/reyestratsiia`, 302);
  try {
    return Response.redirect(await loginLink(env, request, u, '/kabinet'), 302);
  } catch (e) {
    return Response.redirect(`${site}/reyestratsiia`, 302);
  }
}
