# Татьяна Тосенко — сайт и школа

```
public/      готовый сайт (собирается из src/, руками не править)
src/         исходники страниц: python3 src/build.py
functions/   серверная часть (Cloudflare Pages Functions): заявки, запись, оплата, бот
lib/         общие модули серверной части
supabase/    схема базы данных
```

Сборка страниц: `python3 src/gen.py && python3 src/hub.py && python3 src/build.py`

Настройка с нуля: см. SETUP.md
