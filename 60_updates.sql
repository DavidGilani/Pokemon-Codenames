-- 60_updates.sql : the easy first board for new visitors. A copy of the friendliest
-- Monday board so far (28 Dec 2026, Gen I: all 11 players solved it), stored as pool
-- 'starter' on a stand-in date so it never mixes with the dailies or the weekly run.
alter table public.daily_puzzles drop constraint if exists daily_puzzles_pool_check;
alter table public.daily_puzzles add constraint daily_puzzles_pool_check
  check (pool = any (array['gen1','mixed','evil','starter']));

insert into public.daily_puzzles (puzzle_date, pool, clues, hints, tiles)
select date '2020-02-01', 'starter', clues, hints, tiles from public.daily_puzzles
 where puzzle_date = '2026-12-28' and pool = 'gen1'
on conflict (puzzle_date, pool) do nothing;

do $mig$
declare d text; e text;
begin
  -- Pokédex catches are dated today, not the stand-in date.
  d := pg_get_functiondef('public.daily_record_catches(uuid,text[])'::regprocedure);
  e := replace(d, 'a.pool = ''evil'' then current_date', 'a.pool in (''evil'',''starter'') then current_date');
  if position('starter' in e) = 0 then raise exception 'daily_record_catches not patched'; end if; execute e;
  -- The stats tables are about dailies only.
  d := pg_get_functiondef('public.daily_completion_stats()'::regprocedure);
  e := replace(d, 'pool <> ''evil''', 'pool in (''gen1'',''mixed'')');
  if position('pool in (''gen1'',''mixed'')' in e) = 0 then raise exception 'daily_completion_stats not patched'; end if; execute e;
  d := pg_get_functiondef('public.daily_stats()'::regprocedure);
  e := replace(d, 'pool <> ''evil''', 'pool in (''gen1'',''mixed'')');
  if position('pool in (''gen1'',''mixed'')' in e) = 0 then raise exception 'daily_stats not patched'; end if; execute e;
  -- Someone who warms up on the easy board still counts as a NEW friend.
  d := pg_get_functiondef('public.record_referral(text,uuid)'::regprocedure);
  if position('starter' in d) = 0 then
    e := replace(d, 'where user_id = auth.uid() and outcome is not null and id <> a.id',
                    'where user_id = auth.uid() and outcome is not null and pool <> ''starter'' and id <> a.id');
    if position('starter' in e) = 0 then raise exception 'record_referral not patched'; end if; execute e;
  end if;
end $mig$;

-- QA page: do newcomers who start on the easy board stick around more?
create or replace function public.starter_stats() returns jsonb
language sql stable security definer set search_path = public as $$
  with firsts as (
    select distinct on (user_id) user_id, pool, outcome from daily_attempts
     order by user_id, started_at),
  since as (select min(started_at) t from daily_attempts where pool = 'starter'),
  n as (
    select f.pool = 'starter' easy, f.outcome,
           exists (select 1 from daily_attempts a where a.user_id = f.user_id and a.pool in ('gen1','mixed') and a.outcome is not null) daily,
           (select count(distinct a.started_at::date) from daily_attempts a where a.user_id = f.user_id) > 1 back
      from firsts f, since s
     where f.pool in ('starter','gen1','mixed')
       and (select min(started_at) from daily_attempts a where a.user_id = f.user_id) >= s.t)
  select coalesce(jsonb_agg(x), '[]'::jsonb) from (
    select jsonb_build_object('easy', easy, 'players', count(*), 'finished', count(outcome),
      'won', count(*) filter (where outcome = 'win'), 'daily', count(*) filter (where daily),
      'back', count(*) filter (where back)) x from n group by easy order by easy desc) q;
$$;
grant execute on function public.starter_stats() to anon, authenticated;
