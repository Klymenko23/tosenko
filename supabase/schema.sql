-- Tosenko school: schema, access rules and starter data.
-- Run once in Supabase: SQL Editor -> New query -> paste -> Run.

create extension if not exists pgcrypto;

-- Profiles ------------------------------------------------------------
create table if not exists public.profiles (
  id uuid primary key references auth.users(id) on delete cascade,
  email text,
  name text,
  phone text,
  telegram_id bigint unique,
  telegram_username text,
  is_admin boolean not null default false,
  created_at timestamptz not null default now()
);

create or replace function public.handle_new_user()
returns trigger language plpgsql security definer set search_path = public as $$
begin
  insert into public.profiles (id, email, name)
  values (new.id, new.email, coalesce(new.raw_user_meta_data->>'name', ''))
  on conflict (id) do nothing;
  return new;
end $$;

drop trigger if exists on_auth_user_created on auth.users;
create trigger on_auth_user_created after insert on auth.users
  for each row execute function public.handle_new_user();

create or replace function public.is_admin()
returns boolean language sql stable security definer set search_path = public as $$
  select coalesce((select is_admin from public.profiles where id = auth.uid()), false);
$$;

-- Catalogue -------------------------------------------------------------
create table if not exists public.courses (
  id text primary key,
  title text not null,
  subtitle text,
  color text default '#6A3FD0',
  cover text,
  page text,
  position int not null default 0
);

create table if not exists public.lessons (
  id uuid primary key default gen_random_uuid(),
  course_id text not null references public.courses(id) on delete cascade,
  position int not null default 0,
  title text not null,
  body text,
  video_url text,
  audio_url text,
  is_free boolean not null default false,
  created_at timestamptz not null default now()
);
create index if not exists lessons_course_idx on public.lessons(course_id, position);

create table if not exists public.products (
  id text primary key,
  title text not null,
  amount numeric(10,2),
  currency text not null default 'UAH',
  active boolean not null default true
);

create table if not exists public.product_courses (
  product_id text references public.products(id) on delete cascade,
  course_id text references public.courses(id) on delete cascade,
  primary key (product_id, course_id)
);

-- People and money ------------------------------------------------------
create table if not exists public.enrollments (
  user_id uuid references auth.users(id) on delete cascade,
  course_id text references public.courses(id) on delete cascade,
  source text default 'manual',
  created_at timestamptz not null default now(),
  primary key (user_id, course_id)
);

create table if not exists public.progress (
  user_id uuid references auth.users(id) on delete cascade,
  lesson_id uuid references public.lessons(id) on delete cascade,
  done_at timestamptz not null default now(),
  primary key (user_id, lesson_id)
);

create table if not exists public.leads (
  id uuid primary key default gen_random_uuid(),
  kind text not null default 'gift',
  name text,
  email text,
  contact text,
  telegram_id bigint,
  telegram_username text,
  source text,
  utm jsonb,
  created_at timestamptz not null default now()
);
create index if not exists leads_created_idx on public.leads(created_at desc);

create table if not exists public.bookings (
  id uuid primary key default gen_random_uuid(),
  user_id uuid references auth.users(id) on delete set null,
  service text not null,
  price text,
  day_label text,
  time_label text,
  name text,
  contact text,
  note text,
  source text,
  status text not null default 'new',
  created_at timestamptz not null default now()
);

create table if not exists public.orders (
  id text primary key,
  product_id text references public.products(id),
  user_id uuid references auth.users(id) on delete set null,
  email text,
  name text,
  phone text,
  amount numeric(10,2),
  currency text,
  status text not null default 'pending',
  source text,
  raw jsonb,
  created_at timestamptz not null default now(),
  paid_at timestamptz
);

create table if not exists public.visits (
  id bigserial primary key,
  source text,
  page text,
  utm jsonb,
  country text,
  mobile boolean,
  created_at timestamptz not null default now()
);
create index if not exists visits_created_idx on public.visits(created_at desc);
alter table public.visits enable row level security;
drop policy if exists "visits admin" on public.visits;
create policy "visits admin" on public.visits for select using (public.is_admin());
grant all on public.visits to anon, authenticated, service_role;
grant all on sequence public.visits_id_seq to anon, authenticated, service_role;

-- Access rules ----------------------------------------------------------
alter table public.profiles enable row level security;
alter table public.courses enable row level security;
alter table public.lessons enable row level security;
alter table public.products enable row level security;
alter table public.product_courses enable row level security;
alter table public.enrollments enable row level security;
alter table public.progress enable row level security;
alter table public.leads enable row level security;
alter table public.bookings enable row level security;
alter table public.orders enable row level security;

drop policy if exists "own profile" on public.profiles;
create policy "own profile" on public.profiles for select using (id = auth.uid() or public.is_admin());
drop policy if exists "edit own profile" on public.profiles;
create policy "edit own profile" on public.profiles for update using (id = auth.uid())
  with check (id = auth.uid() and is_admin = public.is_admin());

drop policy if exists "courses public" on public.courses;
create policy "courses public" on public.courses for select using (true);
drop policy if exists "courses admin" on public.courses;
create policy "courses admin" on public.courses for all using (public.is_admin()) with check (public.is_admin());

drop policy if exists "lessons visible" on public.lessons;
create policy "lessons visible" on public.lessons for select using (
  is_free or public.is_admin()
  or exists (select 1 from public.enrollments e where e.user_id = auth.uid() and e.course_id = lessons.course_id)
);
drop policy if exists "lessons admin" on public.lessons;
create policy "lessons admin" on public.lessons for all using (public.is_admin()) with check (public.is_admin());

drop policy if exists "products public" on public.products;
create policy "products public" on public.products for select using (true);
drop policy if exists "products admin" on public.products;
create policy "products admin" on public.products for all using (public.is_admin()) with check (public.is_admin());
drop policy if exists "product courses public" on public.product_courses;
create policy "product courses public" on public.product_courses for select using (true);

drop policy if exists "own enrollments" on public.enrollments;
create policy "own enrollments" on public.enrollments for select using (user_id = auth.uid() or public.is_admin());
drop policy if exists "enrollments admin" on public.enrollments;
create policy "enrollments admin" on public.enrollments for all using (public.is_admin()) with check (public.is_admin());

drop policy if exists "own progress" on public.progress;
create policy "own progress" on public.progress for all using (user_id = auth.uid()) with check (user_id = auth.uid());

drop policy if exists "leads admin" on public.leads;
create policy "leads admin" on public.leads for select using (public.is_admin());

drop policy if exists "own bookings" on public.bookings;
create policy "own bookings" on public.bookings for select using (user_id = auth.uid() or public.is_admin());
drop policy if exists "bookings admin" on public.bookings;
create policy "bookings admin" on public.bookings for update using (public.is_admin()) with check (public.is_admin());

drop policy if exists "own orders" on public.orders;
create policy "own orders" on public.orders for select using (user_id = auth.uid() or public.is_admin());

-- Table privileges (new projects do not grant them automatically; access is still limited by the rules above)
grant usage on schema public to anon, authenticated, service_role;
grant all on all tables in schema public to anon, authenticated, service_role;
grant all on all sequences in schema public to anon, authenticated, service_role;
grant execute on all functions in schema public to anon, authenticated, service_role;
alter default privileges in schema public grant all on tables to anon, authenticated, service_role;
alter default privileges in schema public grant all on sequences to anon, authenticated, service_role;
alter default privileges in schema public grant execute on functions to anon, authenticated, service_role;

-- Starter data ----------------------------------------------------------
insert into public.courses (id, title, subtitle, color, page, position) values
  ('dostatok', 'Женская магия изобилия', 'Экспресс-курс на 21 день', '#F7941D', '/dostatok', 1),
  ('tayemnytsia', 'Тайна счастливой женщины', 'Экспресс-курс', '#D62F73', '/tayemnytsia', 2),
  ('rozkryttia-daru', 'Раскрытие дара', '13 занятий о предназначении', '#6A3FD0', '/rozkryttia-daru', 3),
  ('skarb-1', 'Сокровищница: Женщина-магнит', 'Базовый пакет практик', '#F2B92A', '/skarbnytsia', 4),
  ('skarb-2', 'Сокровищница: Новая ветка вероятности 2027', 'Расширенный пакет практик', '#F2B92A', '/skarbnytsia', 5),
  ('skarb-3', 'Сокровищница: Я — Творец', 'VIP-практики', '#6A3FD0', '/skarbnytsia', 6),
  ('kvant', 'Квантовые медитации-активации', '10 тета-медитаций', '#D62F73', '/kabinet', 7)
on conflict (id) do nothing;

insert into public.products (id, title, amount, currency, active) values
  ('dostatok', 'Женская магия изобилия', 377, 'UAH', true),
  ('tayemnytsia', 'Тайна счастливой женщины', 550, 'UAH', true),
  ('dar', 'Курс «Целитель. Раскрытие дара»', 5500, 'UAH', true),
  ('kvant', 'Сборник «Квантовые медитации-активации»', 470, 'UAH', true),
  ('skarb-a', 'Сокровищница: Базовый «Женщина-магнит»', 666, 'UAH', true),
  ('skarb-b', 'Сокровищница: Расширенный «Новая ветка вероятности 2027»', 998, 'UAH', true),
  ('skarb-c', 'Сокровищница: VIP «Я — Творец»', 3740, 'UAH', true),
  ('bump', 'Медитация «Активация женственности»', null, 'UAH', false)
on conflict (id) do nothing;

insert into public.product_courses (product_id, course_id) values
  ('dostatok', 'dostatok'),
  ('tayemnytsia', 'tayemnytsia'),
  ('dar', 'rozkryttia-daru'),
  ('kvant', 'kvant'),
  ('skarb-a', 'skarb-1'),
  ('skarb-b', 'skarb-1'), ('skarb-b', 'skarb-2'),
  ('skarb-c', 'skarb-1'), ('skarb-c', 'skarb-2'), ('skarb-c', 'skarb-3'), ('skarb-c', 'rozkryttia-daru')
on conflict do nothing;

insert into public.lessons (course_id, position, title, body, is_free)
select 'dostatok', 1, 'Добро пожаловать', 'Вводный урок курса. Замените этот текст и добавьте видео в разделе «Уроки» админки.', true
where not exists (select 1 from public.lessons where course_id = 'dostatok');

-- Lessons: short description and duration. Profiles: students can change only their name and phone.
alter table public.lessons add column if not exists summary text;
alter table public.lessons add column if not exists duration text;

-- Email and Telegram of an account are changed only by the server (after confirmation),
-- otherwise someone could put another person's email into their profile and receive her courses.
revoke update on public.profiles from anon, authenticated;
grant update (name, phone) on public.profiles to authenticated;

create index if not exists profiles_email_idx on public.profiles (lower(email));
create index if not exists profiles_tg_user_idx on public.profiles (lower(telegram_username));
