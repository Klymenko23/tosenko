// WayForPay sends the buyer back with a POST; static pages only accept GET.
export async function onRequest({ request }) {
  const url = new URL(request.url);
  const p = url.searchParams.get('p') || '';
  return Response.redirect(`${url.origin}/dyakuyu?p=${encodeURIComponent(p)}`, 303);
}
