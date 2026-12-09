import { json, tg, siteUrl } from '../../lib/core.js';

// One-time bot connection: open /api/setup?key=SETUP_KEY after deploy.
export async function onRequestGet({ request, env }) {
  const key = new URL(request.url).searchParams.get('key');
  if (!env.SETUP_KEY || key !== env.SETUP_KEY) return json({ ok: false }, 403);
  const site = siteUrl(env, request);
  const hook = await tg(env, 'setWebhook', {
    url: `${site}/api/tg`,
    secret_token: env.TG_WEBHOOK_SECRET || undefined,
    allowed_updates: ['message', 'callback_query'],
  });
  await tg(env, 'setMyName', { name: 'Татьяна Тосенко - Духовный наставник ✨' });
  await tg(env, 'setMyCommands', {
    commands: [
      { command: 'start', description: '🏠 Главное меню' },
      { command: 'gift', description: '🎁 Медитация в подарок' },
      { command: 'courses', description: '📚 Курсы Татьяны' },
      { command: 'sessions', description: '🔮 Тета-разбор и матрица' },
      { command: 'login', description: '👤 Войти в кабинет' },
    ],
  });
  await tg(env, 'setMyShortDescription', { short_description: 'Помощник Татьяны Тосенко 🌸 Медитация в подарок, курсы и запись на тета-разбор' });
  await tg(env, 'setMyDescription', {
    description: '✨ Помощник Татьяны Тосенко, мастера-практика ThetaHealing®.\n\n🎁 Медитация в подарок\n📚 Курсы и практики\n🔮 Запись на тета-разбор\n👤 Вход в личный кабинет\n\nНажмите «Старт» 👇',
  });
  await tg(env, 'setChatMenuButton', { menu_button: { type: 'commands' } });
  const me = await tg(env, 'getMe', {});
  return json({ ok: true, version: 2, webhook: hook, bot: me && me.result && me.result.username });
}
