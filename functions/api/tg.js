import { json, esc, db, ensureUser, loginLink, tg, notifyAdmin, siteUrl, verify, mergeUsers } from '../../lib/core.js';

// Telegram bot: menu with screens, free meditation, login to the cabinet.

const TANYA = 'https://t.me/Tatyanatosenko';

function screens(env, site, name) {
  const back = [{ text: '⬅️ Назад', callback_data: 'menu' }];
  return {
    menu: {
      text: `✨ ${name ? `${esc(name)}, з` : 'З'}дравствуйте!\n\nЯ помощник <b>Татьяны Тосенко</b>, учителя кундалини-йоги и мастера тета-хилинг.\n\nЗдесь можно забрать медитацию в подарок, выбрать курс, присоединиться к Пространству Кундалини, записаться на тета-разбор и войти в личный кабинет 👇`,
      kb: [
        [{ text: '🎁 Медитация в подарок', callback_data: 'gift' }],
        [{ text: '📚 Курсы', callback_data: 'courses' }, { text: '🔮 Личная работа', callback_data: 'sessions' }],
        [{ text: '👤 Личный кабинет', callback_data: 'login' }, { text: '🌸 О Татьяне', callback_data: 'about' }],
        [{ text: '🧘‍♀️ Пространство Кундалини', callback_data: 'kundalini' }],
        [{ text: '💬 Написать Татьяне', url: TANYA }],
        [{ text: '🌐 Открыть сайт', url: site }],
      ],
    },
    courses: {
      text: `📚 <b>Курсы Татьяны</b>\n\n🔮 <b>Целитель. Раскрытие дара</b>\n13 эфиров с практиками духовного целительства: маятник, глубинные убеждения, тета-состояние.\n🎁 Книга «Раскрытие дара» в подарок\n💰 5 500 ₴ вместо 20 000 ₴\n\n🌸 <b>Тайна счастливой женщины</b>\nЭкспресс-курс о женской силе и кармических задачах.\n💰 550 ₴\n\n🟠 <b>Магия женского достатка</b>\n21 утренняя настройка: каждое утро в 06:00 новый подкаст в Telegram.\n💰 377 ₴\n\n🎧 <b>Сборник авторских тета-медитаций</b>\n10 медитаций: финансовая ёмкость, женская энергия, активация любви.\n💰 7 $ вместо 70 $\n\n🌙 <b>Женщина новой эпохи</b>\nТрёхдневный практикум о манифестации желаний и деньгах.\n💰 430 ₴`,
      kb: [
        [{ text: '🔮 Раскрытие дара', url: `${site}/rozkryttia-daru` }],
        [{ text: '🌸 Тайна', url: `${site}/tayemnytsia` }, { text: '🟠 Достаток', url: `${site}/dostatok` }],
        [{ text: '🎧 Медитации 7 $', url: `${site}/checkout?p=kvant` }, { text: '🌙 Новая эпоха', url: `${site}/checkout?p=epoha` }],
        [{ text: '🧘‍♀️ Кундалини', callback_data: 'kundalini' }],
        back,
      ],
    },
    sessions: {
      text: `🔮 <b>Личная работа с Татьяной</b>\n\nОнлайн в Zoom или Telegram.\n\n✨ Тета-разбор · 5 000 ₴\nНаходим убеждения, которые мешают, и меняем их на новые.\n\n🔢 Разбор матрицы судьбы · 3 500 ₴\nТаланты, предназначение и жизненные сценарии.\n\n🎨 Нейрографика под запрос · 2 000 ₴\n\nВыберите удобный день и время на сайте, Татьяна подтвердит запись лично 💌`,
      kb: [
        [{ text: '📅 Записаться', url: `${site}/zapys` }],
        [{ text: '💬 Задать вопрос Татьяне', url: TANYA }],
        back,
      ],
    },
    kundalini: {
      text: `🧘‍♀️ <b>Пространство Кундалини</b>\n\nПространство для женщин, где через кундалини-йогу вы возвращаете себе энергию, опору и внутреннюю гармонию. Практики, которые меняют состояние и жизнь.\n\n📅 Подписка на 30 дней: полный доступ к каналу с практиками и материалами.\n\n🔥 <s>3 999 ₴</s> → <b>2 799 ₴</b>`,
      kb: [
        [{ text: '✨ Оформить подписку', callback_data: 'buy_kundalini' }],
        back,
      ],
    },
    about: {
      text: `🌸 <b>Татьяна Тосенко</b>\n\nУчитель кундалини-йоги и мастер энергопрактик по методу тета-хилинг. Уже около 20 лет занимается духовными практиками.\n\nСвоё дело называет целительством души: помогает разбираться в кармических сценариях и глубинных убеждениях, понять, почему одни и те же ситуации повторяются и что можно изменить.\n\nСоединяет индивидуальные тета-сессии, кундалини-йогу и медитацию.`,
      kb: [
        [{ text: '⭐ Отзывы учениц', url: `${site}/vidguky` }],
        [{ text: '📖 Подробнее о Татьяне', url: `${site}/pro-mene` }],
        back,
      ],
    },
  };
}

async function show(env, chat_id, screen, messageId) {
  const payload = { chat_id, text: screen.text, parse_mode: 'HTML', disable_web_page_preview: true, reply_markup: { inline_keyboard: screen.kb } };
  if (messageId) {
    const r = await tg(env, 'editMessageText', { ...payload, message_id: messageId });
    if (r && r.ok) return;
  }
  await tg(env, 'sendMessage', payload);
}

async function giveGift(env, site, chat_id, from, source) {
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
    chat_id, parse_mode: 'HTML',
    text: `💜 ${from.first_name ? esc(from.first_name) + ', с' : 'С'}пасибо, что вы здесь!\n\nВаш подарок: <b>медитация «Активация любви»</b> 💗\n\nСлушайте в тишине, когда никто не отвлекает. Лучше в наушниках ✨`,
    reply_markup: { inline_keyboard: [[{ text: '🎧 Слушать на сайте', url: `${site}/meditatsiya` }]] },
  });
  await tg(env, 'sendAudio', { chat_id, audio: env.MEDITATION_FILE_ID || `${site}/f/aktivatsiya-lyubvi.mp3`, title: 'Медитация «Активация любви»', performer: 'Татьяна Тосенко' });
  await tg(env, 'sendMessage', {
    chat_id, parse_mode: 'HTML',
    text: '🌱 Когда захотите идти глубже, загляните в курсы Татьяны или запишитесь на личный тета-разбор.',
    reply_markup: { inline_keyboard: [
      [{ text: '📚 Курсы', callback_data: 'courses' }, { text: '🔮 Личная работа', callback_data: 'sessions' }],
      [{ text: '🏠 Главное меню', callback_data: 'menu' }],
    ] },
  });
}

// Payment for Kundalini on the site, already signed in: after payment the bot sends the group link here.
async function buyKundalini(env, request, site, chat_id, from) {
  const userId = await ensureUser(env, { telegram: from, name: from.first_name });
  const link = await loginLink(env, request, userId, '/checkout?p=kundalini').catch(() => `${site}/checkout?p=kundalini`);
  await tg(env, 'sendMessage', {
    chat_id, parse_mode: 'HTML',
    text: '🧘‍♀️ <b>Пространство Кундалини, 30 дней</b>\n\n<s>3 999 ₴</s> → <b>2 799 ₴</b>\n\nНажмите кнопку и оплатите картой, Apple Pay или Google Pay. Сразу после оплаты я пришлю сюда ссылку на закрытую группу.',
    reply_markup: { inline_keyboard: [[{ text: '💳 Оплатить 2 799 ₴', url: link }], [{ text: '🏠 Главное меню', callback_data: 'menu' }]] },
  });
}

async function giveLogin(env, request, chat_id, from) {
  const userId = await ensureUser(env, { telegram: from, name: from.first_name });
  const link = await loginLink(env, request, userId);
  await tg(env, 'sendMessage', {
    chat_id, parse_mode: 'HTML',
    text: '🔐 <b>Вход в личный кабинет</b>\n\nНажмите кнопку ниже, и вы сразу окажетесь в кабинете. Ссылка одноразовая и действует сутки.',
    reply_markup: { inline_keyboard: [[{ text: '👤 Войти в кабинет', url: link }], [{ text: '🏠 Главное меню', callback_data: 'menu' }]] },
  });
}

// Link as copyable text: Telegram opens buttons in its own browser, this one goes into the usual browser.
async function giveBrowserLink(env, request, chat_id, from) {
  const userId = await ensureUser(env, { telegram: from, name: from.first_name });
  const link = await loginLink(env, request, userId);
  await tg(env, 'sendMessage', {
    chat_id, parse_mode: 'HTML', disable_web_page_preview: true,
    text: `🌐 <b>Вход в обычном браузере</b>\n\nНажмите на ссылку ниже, она скопируется. Вставьте её в адресную строку Chrome или Safari.\n\n<code>${link}</code>\n\nСсылка срабатывает один раз и действует сутки. После входа браузер запомнит вас.`,
  });
}

// Site login: the browser waits with a secret code, the student confirms here, the browser signs in by itself.
async function askSiteLogin(env, chat_id, nonce) {
  await tg(env, 'sendMessage', {
    chat_id, parse_mode: 'HTML',
    text: '🔐 <b>Вход на сайте</b>\n\nВы нажали «Войти через Telegram» на сайте Татьяны? Подтвердите, и браузер сам откроет ваш кабинет.\n\n<i>Нажимайте, только если вход начали вы сами.</i>',
    reply_markup: { inline_keyboard: [[{ text: '✅ Да, войти', callback_data: `lgok_${nonce}` }]] },
  });
}

async function confirmSiteLogin(env, cb, from, nonce) {
  const d = db(env);
  await d.insert('leads', [{ kind: 'login', contact: nonce, telegram_id: from.id, telegram_username: from.username || null,
    name: [from.first_name, from.last_name].filter(Boolean).join(' ') }]);
  await tg(env, 'editMessageText', {
    chat_id: cb.message.chat.id, message_id: cb.message.message_id, parse_mode: 'HTML',
    text: '✅ <b>Готово!</b>\n\nВернитесь в браузер, кабинет откроется сам через пару секунд.',
  });
}

// Joins this Telegram to an account opened by email (link from the cabinet profile).
async function linkTelegram(env, request, chat_id, from, payload) {
  const m = payload.match(/^link_([0-9a-f]{32})([0-9a-z]{7})([0-9a-f]{16})$/);
  const fail = (t) => tg(env, 'sendMessage', { chat_id, text: t });
  if (!m) return fail('😔 Ссылка для привязки неверная. Откройте её заново из профиля в кабинете.');
  const [, id, exp, sig] = m;
  if (parseInt(exp, 36) < Date.now() / 1000 || !(await verify(env, ['tg', id, exp], sig, 16))) {
    return fail('⏳ Ссылка устарела. Нажмите «Привязать Telegram» в профиле ещё раз.');
  }
  const uid = id.replace(/^(.{8})(.{4})(.{4})(.{4})(.{12})$/, '$1-$2-$3-$4-$5');
  const d = db(env);
  const [me] = await d.select('profiles', `select=id,telegram_id&id=eq.${uid}`);
  if (!me) return fail('😔 Аккаунт не найден. Войдите в кабинет и попробуйте ещё раз.');
  if (me.telegram_id && Number(me.telegram_id) !== from.id) return fail('К этому кабинету уже привязан другой Telegram. Напишите Татьяне, поможем.');
  const [other] = await d.select('profiles', `select=id&telegram_id=eq.${from.id}`);
  if (other && other.id !== uid) await mergeUsers(env, uid, other.id);
  await d.update('profiles', `id=eq.${uid}`, { telegram_id: from.id, telegram_username: from.username || null });
  const link = await loginLink(env, request, uid);
  await tg(env, 'sendMessage', {
    chat_id, parse_mode: 'HTML',
    text: '✅ <b>Telegram привязан к кабинету</b>\n\nТеперь можно входить в один клик через бота, а все курсы собраны в одном месте.',
    reply_markup: { inline_keyboard: [[{ text: '👤 Открыть кабинет', url: link }], [{ text: '🏠 Главное меню', callback_data: 'menu' }]] },
  });
}

export async function onRequestPost({ request, env }) {
  if (env.TG_WEBHOOK_SECRET && request.headers.get('x-telegram-bot-api-secret-token') !== env.TG_WEBHOOK_SECRET) {
    return new Response('forbidden', { status: 403 });
  }
  const update = await request.json().catch(() => ({}));
  const site = siteUrl(env, request);
  const cb = update.callback_query;
  const msg = update.message;
  const from = cb ? cb.from : msg && msg.from;
  const chat_id = cb ? cb.message && cb.message.chat.id : msg && msg.chat.id;
  if (!from || !chat_id) return json({ ok: true });
  const S = screens(env, site, from.first_name);

  try {
    if (cb) {
      await tg(env, 'answerCallbackQuery', { callback_query_id: cb.id });
      const action = cb.data || 'menu';
      if (S[action]) await show(env, chat_id, S[action], cb.message.message_id);
      else if (action === 'gift') await giveGift(env, site, chat_id, from, 'bot');
      else if (action === 'login') await giveLogin(env, request, chat_id, from);
      else if (/^lgok_[0-9a-f]{20}$/.test(action)) await confirmSiteLogin(env, cb, from, action.slice(5));
      else if (action === 'loginlink') await giveBrowserLink(env, request, chat_id, from);
      else if (action === 'buy_kundalini') await buyKundalini(env, request, site, chat_id, from);
      return json({ ok: true });
    }

    const text = (msg.text || '').trim();
    const [cmd, arg = ''] = text.split(/\s+/);
    const payload = cmd === '/start' ? arg : '';

    if (/^login_[0-9a-f]{20}$/.test(payload)) await askSiteLogin(env, chat_id, payload.slice(6));
    else if (payload.startsWith('link_')) await linkTelegram(env, request, chat_id, from, payload);
    else if (payload.startsWith('login') || cmd === '/login') await giveLogin(env, request, chat_id, from);
    else if (payload.startsWith('gift') || cmd === '/gift') await giveGift(env, site, chat_id, from, payload.split('_')[1] || 'site');
    else if (cmd === '/courses') await show(env, chat_id, S.courses);
    else if (cmd === '/sessions') await show(env, chat_id, S.sessions);
    else if (cmd === '/id') await tg(env, 'sendMessage', { chat_id, text: `🆔 Ваш id: ${chat_id}` });
    else await show(env, chat_id, S.menu);
  } catch (e) {
    await notifyAdmin(env, `⚠️ Ошибка бота: ${esc(e.message).slice(0, 500)}`);
    await tg(env, 'sendMessage', { chat_id, text: '😔 Что-то пошло не так. Попробуйте ещё раз через минуту.' });
  }
  return json({ ok: true });
}
