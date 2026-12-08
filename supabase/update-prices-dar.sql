-- Prices, new products and lessons of «Раскрытие дара»
insert into public.courses (id, title, subtitle, color, page, position) values
  ('kvant', 'Квантовые медитации-активации', '10 тета-медитаций', '#D62F73', '/kabinet', 7)
on conflict (id) do nothing;
update public.courses set title = 'Целитель. Раскрытие дара', subtitle = '13 эфиров и рабочая тетрадь' where id = 'rozkryttia-daru';
insert into public.products (id, title, amount, currency, active) values
  ('dar', 'Курс «Целитель. Раскрытие дара»', 5500, 'UAH', true),
  ('kvant', 'Сборник «Квантовые медитации-активации»', 470, 'UAH', true)
on conflict (id) do update set title = excluded.title, amount = excluded.amount, currency = excluded.currency, active = true;
update public.products set amount = 377, currency = 'UAH', active = true where id = 'dostatok';
update public.products set amount = 550, currency = 'UAH', active = true where id = 'tayemnytsia';
insert into public.product_courses (product_id, course_id) values ('dar', 'rozkryttia-daru'), ('kvant', 'kvant') on conflict do nothing;
delete from public.lessons where course_id = 'rozkryttia-daru';
insert into public.lessons (course_id, position, title, body, video_url) values
  ('rozkryttia-daru', 0, 'Рабочая тетрадь «Раскрытие дара»', 'Ваша книга-подарок к курсу. Откройте и сохраните себе:
https://tosenko.pages.dev/f/raskrytie-dara-3a470fb804dfd485.pdf', null),
  ('rozkryttia-daru', 1, '1-й эфир. Начало', null, 'https://youtu.be/KX5BIGP6lEs'),
  ('rozkryttia-daru', 2, '2-й эфир. Часть 1', null, 'https://youtu.be/jgc72jr2LZA'),
  ('rozkryttia-daru', 3, '2-й эфир. Часть 2', null, 'https://youtu.be/IWcVhPtF_c4'),
  ('rozkryttia-daru', 4, '2-й эфир. Часть 3', null, 'https://youtu.be/OwIAFvgB9U0'),
  ('rozkryttia-daru', 5, '3-й эфир. Нейродрево', null, 'https://youtu.be/8In5N5kqAI8'),
  ('rozkryttia-daru', 6, '4-й эфир. Матрица', null, 'https://youtu.be/O4xHi4Tv3Sw'),
  ('rozkryttia-daru', 7, '5-й эфир. Чакральная система', null, 'https://youtu.be/rRqoRiW2tOY'),
  ('rozkryttia-daru', 8, '6-й эфир. Тета-исцеление', null, 'https://youtu.be/w0GwcwYWlsw'),
  ('rozkryttia-daru', 9, '7-й эфир. Коды, вибрация слова, активация ДНК', null, 'https://youtu.be/mpynTl1e-og'),
  ('rozkryttia-daru', 10, 'Медитация очищения эгрегора и заблудших душ', 'Девочки, слушайте эту медитацию', 'https://youtu.be/QT-kSt0yT0U'),
  ('rozkryttia-daru', 11, '8-й эфир. Магия Луны. Часть 1', null, 'https://youtu.be/hFZ9IH2fTSk'),
  ('rozkryttia-daru', 12, '8-й эфир. Магия Луны. Часть 2', null, 'https://youtu.be/wZy_TjKZ3t4'),
  ('rozkryttia-daru', 13, '9-й эфир. Магнетизм', null, 'https://youtu.be/N5JgICvjYa8'),
  ('rozkryttia-daru', 14, '10-й эфир. Маятник', null, 'https://youtu.be/RInlDHzDa5E'),
  ('rozkryttia-daru', 15, '11-й эфир. Часть 1', null, 'https://youtu.be/0jloDpIJMu8'),
  ('rozkryttia-daru', 16, '11-й эфир. Часть 2', null, 'https://youtu.be/fj268usQ-Nw'),
  ('rozkryttia-daru', 17, '12-й эфир. Целительство', null, 'https://youtu.be/aKY7R2kkzPE'),
  ('rozkryttia-daru', 18, '13-й эфир. Завершение', null, 'https://youtu.be/wTz-WcZXljY');
