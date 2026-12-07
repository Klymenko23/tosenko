-- Statistics: visits and sources for bookings and payments.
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
alter table public.bookings add column if not exists source text;
alter table public.orders add column if not exists source text;
grant all on public.visits to anon, authenticated, service_role;
grant all on sequence public.visits_id_seq to anon, authenticated, service_role;
