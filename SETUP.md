# Запуск сайта и школы

Всё бесплатно на старте. Порядок важен: база → бот → хостинг → почта → оплата.
Пока ключей нет, сайт работает как демо: формы показывают успех, но ничего не сохраняют.

## 1. База (Supabase)

1. supabase.com → New project. Регион: Frankfurt. Пароль базы сохранить.
2. SQL Editor → New query → вставить весь файл `supabase/schema.sql` → Run.
3. Project Settings → API: скопировать
   - Project URL → `SUPABASE_URL`
   - anon public → `SUPABASE_ANON_KEY`
   - service_role → `SUPABASE_SERVICE_KEY` (секрет, никому не показывать)
4. Authentication → URL Configuration:
   - Site URL: `https://tosenkotheta.com` (или адрес на Cloudflare, пока домен не подключён)
   - Redirect URLs: добавить `https://tosenkotheta.com/**` и `https://tosenko.pages.dev/**`
5. Authentication → Email Templates → Magic Link: заменить текст на русский, например
   «Войти в кабинет Татьяны Тосенко» и кнопку со ссылкой `{{ .ConfirmationURL }}`.

## 2. Бот (Telegram)

1. В Telegram: @BotFather → /newbot → имя «Татьяна Тосенко», ник например `tosenko_theta_bot`.
2. Токен → `TG_BOT_TOKEN`, ник без @ → `TG_BOT_NAME`.
3. Узнать свой id: после запуска написать боту `/id`. Числа → `TG_ADMIN_CHAT_ID`
   (несколько через запятую: Таня и ты).
4. Медитация: файл mp3 положить в любое публичное место (например Supabase → Storage →
   публичный bucket) и ссылку → `MEDITATION_URL`.
5. `TG_WEBHOOK_SECRET` и `SETUP_KEY`: любые длинные случайные строки.

## 3. Хостинг (Cloudflare Pages)

1. dash.cloudflare.com → Workers & Pages → Create → Pages → Connect to Git → репозиторий `Klymenko23/tosenko`.
2. Framework: None. Build command: пусто. Output directory: `public`.
3. Settings → Variables and Secrets: добавить все переменные из `.dev.vars.example`
   (секретные: SERVICE_KEY, BOT_TOKEN, RESEND, WFP_SECRET — тип Secret).
4. После деплоя открыть `https://АДРЕС/api/setup?key=ВАШ_SETUP_KEY` — бот подключится.
5. Custom domains → `tosenkotheta.com` (DNS домена переносится в Cloudflare или ставится CNAME).

## 4. Почта (Resend)

1. resend.com → Domains → добавить `tosenkotheta.com`, внести DNS-записи.
2. API Keys → ключ → `RESEND_API_KEY`. `MAIL_FROM` = `Татьяна Тосенко <hello@tosenkotheta.com>`.
3. Чтобы письма входа тоже шли с домена Тани: Supabase → Project Settings → Auth → SMTP:
   host `smtp.resend.com`, port 465, user `resend`, password = тот же ключ, sender = hello@tosenkotheta.com.

## 5. Оплата (WayForPay)

1. Кабинет мерчанта → Настройки магазина: Merchant login → `WFP_MERCHANT`, Merchant secret key → `WFP_SECRET`.
2. Домен магазина → `WFP_DOMAIN` (тот же, что в настройках WayForPay).
3. Цены меняются в Supabase → Table Editor → `products` (поле amount, валюта UAH/USD).
   Чтобы продукт продавался, `active` = true и цена заполнена.
4. Что открывается после оплаты: таблица `product_courses` (продукт → курсы).

## 6. Админка

1. Таня входит на сайт (Telegram или почта), чтобы появился её профиль.
2. Supabase → Table Editor → `profiles` → её строка → `is_admin` = true.
3. Адрес: `/admin`. Там контакты, записи, оплаты, ручная выдача курсов и уроки
   (название, ссылка на видео YouTube/Vimeo, текст, аудио).

## Как это работает

- **Подарок в Telegram**: кнопка ведёт в бота `?start=gift_tiktok` → контакт в `leads`, медитация в чат, Тане уведомление.
- **Подарок на почту**: `/api/lead` → `leads` + письмо с медитацией + уведомление.
- **Запись на сессию**: `/api/booking` → `bookings` + уведомление Тане, у ученицы видно в кабинете.
- **Вход**: бот присылает одноразовую ссылку (`?start=login`) или Supabase присылает ссылку на почту. Паролей нет.
- **Оплата**: `/api/pay` готовит подписанную форму → WayForPay → `/api/wfp` подтверждает → курс открывается,
  на почту уходит ссылка входа, Тане уведомление.
- **Источник**: ссылки с `?utm_source=tiktok` запоминаются, и в контактах видно, откуда человек.

## Обновление дизайна

Правки делаются в `src/`, потом `python3 src/gen.py && python3 src/hub.py && python3 src/build.py`,
результат в `public/`, коммит и пуш. Тексты на русском: `src/ru.json` (украинский → русский).
