-- 51: No gems for sharing (only for friends who finish from your link), and
-- catch counts + shinies in the Pokédex.
--
-- * claim_share_gems now gives nothing (kept so older open tabs don't error).
-- * pokedex.catch_count = how many winning dailies have caught that Pokémon.
--   10+ catches = shiny. Rolled Pokémon don't add to the count.
-- * Past wins are counted once here for everyone, so the per-visit backfill is
--   no longer needed (it becomes a no-op).

create or replace function public.claim_share_gems()
returns jsonb language sql security definer set search_path to 'public' as $$
  select jsonb_build_object('awarded', 0, 'balance', _gem_balance(auth.uid()));
$$;

alter table public.pokedex add column if not exists catch_count integer not null default 0;

-- Which winning attempts have already been turned into catches (so a re-finish
-- or a double tap can't count twice).
create table if not exists public.pokedex_catch_log (
  attempt_id uuid primary key,
  created_at timestamptz not null default now()
);
alter table public.pokedex_catch_log enable row level security;
-- Attempts already recorded under the old function (since launch) count as done.
insert into public.pokedex_catch_log (attempt_id)
select id from public.daily_attempts where outcome = 'win' and finished_at >= '2026-11-28 15:00+00'
on conflict do nothing;

-- One-off: count every winning daily that included each Pokémon as an answer
-- (hint targets weren't recorded before 28 Nov, so those all count).
with c as (
  select a.user_id, _pokemon_id_by_name(t->>'name') pid, min(a.puzzle_date) first_d, count(*) n
    from daily_attempts a
    join daily_puzzles dp on dp.puzzle_date = a.puzzle_date and dp.pool = a.pool
    cross join jsonb_array_elements(dp.tiles) t
   where a.outcome = 'win' and t->>'colour' = 'blue' and a.user_id is not null
   group by 1, 2
)
insert into pokedex (user_id, pokemon_id, caught_on, catch_count)
select user_id, pid, first_d, n from c where pid is not null
on conflict (user_id, pokemon_id) do update set
  catch_count = excluded.catch_count,
  caught_on = coalesce(least(pokedex.caught_on, excluded.caught_on), excluded.caught_on);

create or replace function public._pokedex_backfill(p_user uuid)
returns void language sql as $$ select null::void; $$;

-- Record a win's catches: new ones are added, ones already caught get +1.
-- Returns [{id, name, count, new}] for the Pokémon caught this time.
create or replace function public.daily_record_catches(p_id uuid, p_hinted text[] default '{}')
returns jsonb language plpgsql security definer set search_path to 'public' as $$
declare a record; res jsonb;
begin
  select * into a from daily_attempts where id = p_id and user_id = auth.uid() and outcome = 'win';
  if not found then return '[]'::jsonb; end if;
  -- once per attempt
  insert into pokedex_catch_log (attempt_id) values (p_id) on conflict do nothing;
  if not found then return '[]'::jsonb; end if;
  with blues as (
    select distinct _pokemon_id_by_name(t->>'name') pid
      from daily_puzzles dp, jsonb_array_elements(dp.tiles) t
     where dp.puzzle_date = a.puzzle_date and dp.pool = a.pool and t->>'colour' = 'blue'
       and not (lower(t->>'name') = any (select lower(x) from unnest(coalesce(p_hinted,'{}')) x))
  ), ins as (
    insert into pokedex (user_id, pokemon_id, caught_on, catch_count)
    select auth.uid(), pid, a.puzzle_date, 1 from blues where pid is not null
    on conflict (user_id, pokemon_id) do update set
      catch_count = pokedex.catch_count + 1,
      caught_on = coalesce(pokedex.caught_on, excluded.caught_on)
    returning pokemon_id, catch_count
  )
  select coalesce(jsonb_agg(jsonb_build_object('id', p.id, 'name', p.name,
           'count', ins.catch_count, 'new', ins.catch_count = 1) order by p.id), '[]'::jsonb) into res
    from ins join pokemon p on p.id = ins.pokemon_id;
  return res;
end $$;

create or replace function public.get_pokedex()
returns jsonb language plpgsql security definer set search_path to 'public' as $$
declare res jsonb;
begin
  if auth.uid() is null then return null; end if;
  select jsonb_build_object(
    'mine', coalesce((select jsonb_agg(jsonb_build_object(
              'id', p.id, 'name', p.name, 'gen', p.generation,
              'caught_on', d.caught_on, 'rolled_on', d.rolled_on, 'count', d.catch_count) order by p.id)
            from pokedex d join pokemon p on p.id = d.pokemon_id
           where d.user_id = auth.uid() and p.id <= 1025), '[]'::jsonb),
    'per_gen', (select jsonb_object_agg(generation, n) from
                 (select generation, count(*) n from pokemon where id <= 1025 group by 1) g)
  ) into res;
  return res;
end $$;

-- Merging two devices adds their catch counts together.
create or replace function public._merge_user(p_from uuid, p_to uuid)
returns void language plpgsql security definer set search_path to 'public' as $$
begin
  if p_from is null or p_to is null or p_from = p_to then return; end if;
  insert into pokedex (user_id, pokemon_id, caught_on, rolled_on, catch_count)
  select p_to, pokemon_id, caught_on, rolled_on, catch_count from pokedex where user_id = p_from
  on conflict (user_id, pokemon_id) do update set
    caught_on = case when pokedex.caught_on is null then excluded.caught_on
                     when excluded.caught_on is null then pokedex.caught_on
                     else least(pokedex.caught_on, excluded.caught_on) end,
    rolled_on = case when pokedex.rolled_on is null then excluded.rolled_on
                     when excluded.rolled_on is null then pokedex.rolled_on
                     else least(pokedex.rolled_on, excluded.rolled_on) end,
    catch_count = pokedex.catch_count + excluded.catch_count;
  delete from pokedex where user_id = p_from;
  update gem_ledger      set user_id = p_to where user_id = p_from;
  update daily_attempts  set user_id = p_to where user_id = p_from;
  update daily_events    set user_id = p_to where user_id = p_from;
  update referrals set referrer = p_to where referrer = p_from
    and not exists (select 1 from referrals r2 where r2.referrer = p_to and r2.friend = referrals.friend and r2.puzzle_date = referrals.puzzle_date);
  insert into profiles (user_id, display_name, remind_streak)
  select p_to, display_name, remind_streak from profiles where user_id = p_from
  on conflict (user_id) do update set display_name = coalesce(profiles.display_name, excluded.display_name);
end $$;

-- Tutorial now has 10 steps: allow step numbers up to 99 in the event log.
create or replace function public.log_daily_event(p_event text, p_pool text default null, p_date date default null)
returns void language sql security definer set search_path to 'public' as $$
  insert into public.daily_events (user_id, event, pool, puzzle_date)
  select auth.uid(), p_event, p_pool, p_date
  where p_event in ('share','copy','tutorial_start','tutorial_complete',
                    'tutorial_skip','tutorial_exit','tutorial_board_done')
     or p_event ~ '^tutorial_step_[1-9][0-9]?$';
$$;
