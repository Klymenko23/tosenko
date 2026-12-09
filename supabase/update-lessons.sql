-- Lessons: short description and duration. Profiles: students can change only their name and phone.
alter table public.lessons add column if not exists summary text;
alter table public.lessons add column if not exists duration text;

-- Email and Telegram of an account are changed only by the server (after confirmation),
-- otherwise someone could put another person's email into their profile and receive her courses.
revoke update on public.profiles from anon, authenticated;
grant update (name, phone) on public.profiles to authenticated;

create index if not exists profiles_email_idx on public.profiles (lower(email));
create index if not exists profiles_tg_user_idx on public.profiles (lower(telegram_username));
