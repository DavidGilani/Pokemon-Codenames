-- 56_updates.sql : The Evil Dozen - 12 bonus boards, playable any time until
-- the end of 2026, with gems for each one solved.
--
-- The boards sit in daily_puzzles as pool 'evil' on stand-in dates
-- 2020-01-01..12 (board number = day of month), so the normal engine, attempts,
-- comments and QA feedback all work, and the nightly generator (which only looks
-- at dates near today) never sees them. Board content: daily_tools/evil_boards.py.

alter table public.daily_puzzles drop constraint if exists daily_puzzles_pool_check;
alter table public.daily_puzzles add constraint daily_puzzles_pool_check
  check (pool = any (array['gen1','mixed','evil']));

-- When the event closes (UTC = UK time in winter). Change this to extend it.
insert into public.app_config (key, value) values ('evil_ends', '2027-01-01T00:00:00Z')
on conflict (key) do nothing;

-- One gem payment per player per board, whatever happens.
create unique index if not exists gem_ledger_evil_once on public.gem_ledger (user_id, ref)
  where reason in ('evil', 'evil_all');

create or replace function public._evil_ends() returns timestamptz
language sql stable security definer set search_path = public as $$
  select value::timestamptz from app_config where key = 'evil_ends';
$$;

-- The event at a glance: every board with this player's FIRST result on it.
create or replace function public.list_evil() returns jsonb
language sql stable security definer set search_path = public as $$
  with mine as (
    select distinct on (puzzle_date) puzzle_date, outcome, hints_used
      from daily_attempts
     where user_id = auth.uid() and pool = 'evil' and outcome is not null
     order by puzzle_date, finished_at),
  paid as (select ref, delta from gem_ledger where user_id = auth.uid() and reason = 'evil'),
  solvers as (
    select puzzle_date, count(distinct user_id) n from daily_attempts
     where pool = 'evil' and outcome = 'win' group by 1)
  select jsonb_build_object(
    'open', now() < _evil_ends(),
    'ends', _evil_ends(),
    'gems', coalesce((select sum(delta) from gem_ledger where user_id = auth.uid() and reason in ('evil','evil_all')), 0),
    'boards', (select coalesce(jsonb_agg(jsonb_build_object(
        'n', extract(day from dp.puzzle_date)::int, 'date', dp.puzzle_date,
        'outcome', m.outcome, 'hints', m.hints_used, 'gems', coalesce(p.delta, 0),
        'solvers', coalesce(s.n, 0)) order by dp.puzzle_date), '[]'::jsonb)
      from daily_puzzles dp
      left join mine m on m.puzzle_date = dp.puzzle_date
      left join paid p on p.ref = dp.puzzle_date::text
      left join solvers s on s.puzzle_date = dp.puzzle_date
     where dp.pool = 'evil'));
$$;

-- One sealed board, only while the event is on.
create or replace function public.get_evil_puzzle(p_date date)
returns table(puzzle_date date, tiles jsonb, sealed text)
language sql security definer set search_path = public as $$
  select q.puzzle_date, q.tiles, q.sealed from get_daily_qa(p_date, 'evil') q
   where now() < _evil_ends();
$$;

-- Pay out for a solved board: 15 gems, or 25 with no extra clues, and a one-off
-- 100 for solving all of them. Only a player's FIRST finished go at a board
-- counts, because the answers are shown afterwards. A day's grace covers anyone
-- who is mid-board when the event closes.
create or replace function public.claim_evil_gems(p_id uuid) returns jsonb
language plpgsql security definer set search_path = public as $$
declare a daily_attempts; v_uid uuid := auth.uid(); v_first uuid; v_gems int := 0; v_bonus int := 0; n int;
begin
  if v_uid is null or now() > _evil_ends() + interval '1 day' then return null; end if;
  select * into a from daily_attempts
   where id = p_id and user_id = v_uid and pool = 'evil' and outcome = 'win' and blues_found = 9;
  if not found then return null; end if;
  perform pg_advisory_xact_lock(hashtext('gems:' || v_uid::text));
  select id into v_first from daily_attempts
   where user_id = v_uid and pool = 'evil' and puzzle_date = a.puzzle_date and outcome is not null
   order by finished_at, id limit 1;
  if v_first = a.id then
    insert into gem_ledger (user_id, delta, reason, ref)
    values (v_uid, case when coalesce(a.hints_used, 0) = 0 then 25 else 15 end, 'evil', a.puzzle_date::text)
    on conflict do nothing;
    get diagnostics n = row_count;
    if n = 1 then v_gems := case when coalesce(a.hints_used, 0) = 0 then 25 else 15 end; end if;
    if (select count(*) from gem_ledger where user_id = v_uid and reason = 'evil')
       >= (select count(*) from daily_puzzles where pool = 'evil') then
      insert into gem_ledger (user_id, delta, reason, ref) values (v_uid, 100, 'evil_all', 'all')
      on conflict do nothing;
      get diagnostics n = row_count;
      if n = 1 then v_bonus := 100; end if;
    end if;
  end if;
  return jsonb_build_object('gems', v_gems, 'bonus', v_bonus, 'balance', _gem_balance(v_uid));
end $$;

-- For the QA page: how each board is doing.
create or replace function public.evil_stats() returns jsonb
language sql stable security definer set search_path = public as $$
  select coalesce(jsonb_agg(x order by (x->>'n')::int), '[]'::jsonb) from (
    select jsonb_build_object(
      'n', extract(day from dp.puzzle_date)::int, 'date', dp.puzzle_date,
      'players', count(distinct a.user_id) filter (where a.outcome is not null),
      'wins', count(distinct a.user_id) filter (where a.outcome = 'win'),
      'mistakes', round(avg(a.mistakes) filter (where a.outcome is not null), 1),
      'hints', round(avg(a.hints_used) filter (where a.outcome is not null), 1),
      'status', case
        when not exists (select 1 from daily_feedback f where f.puzzle_date = dp.puzzle_date and f.pool = 'evil' and not f.superseded) then 'blue'
        when exists (select 1 from daily_feedback f where f.puzzle_date = dp.puzzle_date and f.pool = 'evil' and not f.superseded
                      and f.note is not null and f.note not like 'auto:%' and not f.addressed) then 'red'
        else 'green' end) x
      from daily_puzzles dp
      left join daily_attempts a on a.puzzle_date = dp.puzzle_date and a.pool = 'evil'
     where dp.pool = 'evil' group by dp.puzzle_date) q;
$$;

-- Merging two devices: don't let the same board pay out twice (or trip the index).
do $mig$
declare d text;
begin
  d := pg_get_functiondef('public._merge_user(uuid,uuid)'::regprocedure);
  if position('evil' in d) = 0 then
    d := replace(d, '  update gem_ledger      set user_id = p_to where user_id = p_from;',
      E'  delete from gem_ledger g where g.user_id = p_from and g.reason in (''evil'',''evil_all'')\n'
      || E'    and exists (select 1 from gem_ledger k where k.user_id = p_to and k.ref = g.ref and k.reason in (''evil'',''evil_all''));\n'
      || '  update gem_ledger      set user_id = p_to where user_id = p_from;');
    if position('evil' in d) = 0 then raise exception '_merge_user not patched'; end if;
    execute d;
  end if;

  -- Pokédex: catches on evil boards are dated today, not the stand-in date.
  d := pg_get_functiondef('public.daily_record_catches(uuid,text[])'::regprocedure);
  if position('evil' in d) = 0 then
    d := replace(d, 'select auth.uid(), pid, a.puzzle_date, 1',
      'select auth.uid(), pid, case when a.pool = ''evil'' then current_date else a.puzzle_date end, 1');
    if position('evil' in d) = 0 then raise exception 'daily_record_catches not patched'; end if;
    execute d;
  end if;

  -- Comment alert emails: name evil boards properly.
  d := pg_get_functiondef('public._notify_comment()'::regprocedure);
  if position('evil' in d) = 0 then
    d := replace(d, 'case when new.pool = ''gen1'' then',
      'case when new.pool = ''evil'' then ''Evil Dozen board '' || extract(day from new.puzzle_date)::int when new.pool = ''gen1'' then');
    if position('evil' in d) = 0 then raise exception '_notify_comment not patched'; end if;
    execute d;
  end if;

  -- QA stats: the per-day completions and "days played" are about dailies only.
  d := pg_get_functiondef('public.daily_completion_stats()'::regprocedure);
  if position('evil' in d) = 0 then
    d := replace(d, 'where outcome is not null and puzzle_date <= current_date',
      'where outcome is not null and pool <> ''evil'' and puzzle_date <= current_date');
    if position('evil' in d) = 0 then raise exception 'daily_completion_stats not patched'; end if;
    execute d;
  end if;
  d := pg_get_functiondef('public.daily_stats()'::regprocedure);
  if position('evil' in d) = 0 then
    d := replace(d, 'from att where outcome is not null group by 1) t',
      'from att where outcome is not null and pool <> ''evil'' group by 1) t');
    if position('evil' in d) = 0 then raise exception 'daily_stats not patched'; end if;
    execute d;
  end if;
end $mig$;

revoke all on function public._evil_ends() from public, anon, authenticated;
grant execute on function public.list_evil(), public.get_evil_puzzle(date), public.claim_evil_gems(uuid), public.evil_stats() to anon, authenticated;
