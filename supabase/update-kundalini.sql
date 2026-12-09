-- Пространство Кундалини: оплата на сайте, после оплаты ссылка на закрытую группу
insert into public.courses (id, title, subtitle, color, page, position) values
  ('kundalini', 'Пространство Кундалини', '30 дней практик в закрытой группе', '#F2B92A', '/kabinet', 8)
on conflict (id) do update set title = excluded.title, subtitle = excluded.subtitle, color = excluded.color;
insert into public.products (id, title, amount, currency, active) values
  ('kundalini', 'Пространство Кундалини, 30 дней', 2799, 'UAH', true)
on conflict (id) do update set title = excluded.title, amount = excluded.amount, currency = excluded.currency, active = true;
insert into public.product_courses (product_id, course_id) values ('kundalini', 'kundalini') on conflict do nothing;
delete from public.lessons where course_id = 'kundalini';
insert into public.lessons (course_id, position, title, body) values
  ('kundalini', 0, 'Вход в закрытую группу', 'Добро пожаловать в Пространство Кундалини! Нажмите на ссылку, чтобы войти в группу с практиками:
https://t.me/+edcHuhu3ztxkMWUy');
