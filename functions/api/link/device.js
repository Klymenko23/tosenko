import { json, bad, caller, loginLink } from '../../../lib/core.js';

// Signed-in student asks for a one-time link to open the cabinet in another browser or device.
export async function onRequestPost({ request, env }) {
  const who = await caller(env, request);
  if (!who) return bad('Войдите в кабинет ещё раз.', 401);
  const url = await loginLink(env, request, who.user.id);
  return json({ ok: true, url });
}
