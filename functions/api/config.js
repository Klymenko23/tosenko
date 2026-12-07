// Public settings for the browser: only safe, public values.
export async function onRequestGet({ env }) {
  const cfg = {
    supabaseUrl: env.SUPABASE_URL || '',
    supabaseKey: env.SUPABASE_ANON_KEY || '',
    bot: env.TG_BOT_NAME || '',
    pay: Boolean(env.WFP_MERCHANT && env.WFP_SECRET),
  };
  return new Response(`window.TT_CONFIG=${JSON.stringify(cfg)};`, {
    headers: { 'content-type': 'application/javascript; charset=utf-8', 'cache-control': 'public, max-age=300' },
  });
}
