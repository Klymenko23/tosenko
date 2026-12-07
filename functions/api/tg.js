import { json, esc, db, ensureUser, loginLink, tg, notifyAdmin, siteUrl } from '../../lib/core.js';

// Telegram bot: gives the free meditation, logs people into the cabinet.
export async function onRequestPost({ request, env }) {
  if (env.TG_WEBHOOK_SECRET && request.headers.get('x-telegram-bot-api-secret-token') !== env.TG_WEBHOOK_SECRET) {
    return new Response('forbidden', { status: 403 });
  }
  const update = await request.json().catch(() => ({}));
  const msg = update.message;
  if (!msg || !msg.from || !msg.text) return json({ ok: true });

  const from = msg.from;
  const chat_id = msg.chat.id;
  const site = siteUrl(env, request);
  const [cmd, arg = ''] = msg.text.trim().split(/\s+/);
  const payload = cmd === '/start' ? arg : '';

  try {
    if (payload.startsWith('login')) {
      const userId = await ensureUser(env, { telegram: from, name: from.first_name });
      const link = await loginLink(env, request, userId);
      await tg(env, 'sendMessage', {
        chat_id,
        text: 'Нажмите кнопку, чтобы войти в личный кабинет. Ссылка одноразовая и действует час.',
        reply_markup: { inline_keyboard: [[{ text: 'Войти в кабинет', url: link }]] },
      });
      return json({ ok: true });
    }

    if (payload.startsWith('gift') || cmd === '/gift') {
      const source = payload.split('_')[1] || 'site';
      const d = db(env);
      const known = await d.select('leads', `select=id&telegram_id=eq.${from.id}&kind=eq.gift&limit=1`);
      if (!known.length) {
        await d.insert('leads', [{
          kind: 'gift', name: [from.first_name, from.last_name].filter(Boolean).join(' '),
          telegram_id: from.id, telegram_username: from.username || null, source,
        }]);
        await notifyAdmin(env, `🎁 <b>Медитация в Telegram</b>\n${esc(from.first_name || '')}${from.username ? ` @${esc(from.username)}` : ''}\nИсточник: ${esc(source)}`);
      }
      await tg(env, 'sendMessage', {
        chat_id,
        text: `${from.first_name ? from.first_name + ', с' : 'С'}пасибо, что вы здесь! Вот ваш подарок: квантовая медитация на активацию женственности. Слушайте в тишине, когда никто не отвлекает.`,
      });
      if (env.MEDITATION_FILE_ID || env.MEDITATION_URL) {
        await tg(env, 'sendAudio', { chat_id, audio: env.MEDITATION_FILE_ID || env.MEDITATION_URL, title: 'Медитация на активацию женственности' });
      }
      await tg(env, 'sendMessage', {
        chat_id,
        text: 'Когда захотите идти глубже, загляните в курсы Татьяны.',
        reply_markup: { inline_keyboard: [[{ text: 'Курсы Татьяны', url: `${site}/#branches` }], [{ text: 'Записаться на сессию', url: `${site}/zapys` }]] },
      });
      return json({ ok: true });
    }

    if (cmd === '/id') {
      await tg(env, 'sendMessage', { chat_id, text: `Ваш id: ${chat_id}` });
      return json({ ok: true });
    }

    await tg(env, 'sendMessage', {
      chat_id,
      text: 'Здравствуйте! Я помощник Татьяны Тосенко. Что сделаем?',
      reply_markup: {
        inline_keyboard: [
          [{ text: 'Получить медитацию в подарок', url: `https://t.me/${env.TG_BOT_NAME}?start=gift` }],
          [{ text: 'Войти в кабинет', url: `https://t.me/${env.TG_BOT_NAME}?start=login` }],
          [{ text: 'Открыть сайт', url: site }],
        ],
      },
    });
  } catch (e) {
    await notifyAdmin(env, `⚠️ Ошибка бота: ${esc(e.message).slice(0, 500)}`);
    await tg(env, 'sendMessage', { chat_id, text: 'Что-то пошло не так. Попробуйте ещё раз через минуту.' });
  }
  return json({ ok: true });
}
