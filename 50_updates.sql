-- 50: Saving progress (accounts, phase 3) + Pokédex fixes.
--
-- Every device already has an anonymous Supabase user. "Saving progress" keeps
-- that SAME user id, so nothing needs copying:
--   * Email: the client attaches an email to the anonymous user
--     (auth.updateUser + a 6-digit code). Signing in on another device moves that
--     device's anonymous progress into the account with a one-time merge ticket.
--   * Save code (no personal data): a "pikachu-zubat-onix-gengar-123" phrase.
--     Entering it on another device moves the saved progress onto that device.
-- Merging combines everything: Pokédex (earliest dates kept), gems, solves.

-- ---- Pokédex fixes ---------------------------------------------------------
-- Only real National Dex entries (1–1025) count; special forms like Wash Rotom
-- (id 10009) are left out of the totals.
create or replace function public.get_pokedex()
returns jsonb language plpgsql security definer set search_path to 'public' as $$
declare res jsonb;
begin
  if auth.uid() is null then return null; end if;
  perform _pokedex_backfill(auth.uid());
  select jsonb_build_object(
    'mine', coalesce((select jsonb_agg(jsonb_build_object(
              'id', p.id, 'name', p.name, 'gen', p.generation,
              'caught_on', d.caught_on, 'rolled_on', d.rolled_on) order by p.id)
            from pokedex d join pokemon p on p.id = d.pokemon_id
           where d.user_id = auth.uid() and p.id <= 1025), '[]'::jsonb),
    'per_gen', (select jsonb_object_agg(generation, n) from
                 (select generation, count(*) n from pokemon where id <= 1025 group by 1) g)
  ) into res;
  return res;
end $$;

-- Backfill only wins from before the Pokédex launched (28 Nov 2026, 15:00 UK).
create or replace function public._pokedex_backfill(p_user uuid)
returns void language sql security definer set search_path to 'public' as $$
  insert into pokedex (user_id, pokemon_id, caught_on)
  select p_user, x.pid, min(x.d) from (
    select _pokemon_id_by_name(t->>'name') pid, a.puzzle_date d
      from daily_attempts a
      join daily_puzzles dp on dp.puzzle_date = a.puzzle_date and dp.pool = a.pool
      cross join jsonb_array_elements(dp.tiles) t
     where a.user_id = p_user and a.outcome = 'win' and a.finished_at < '2026-11-28 15:00+00'
       and t->>'colour' = 'blue'
  ) x where x.pid is not null
  group by x.pid
  on conflict (user_id, pokemon_id) do update set caught_on = least(pokedex.caught_on, excluded.caught_on);
$$;

-- ---- Profiles --------------------------------------------------------------
create table if not exists public.profiles (
  user_id        uuid primary key,
  display_name   text,
  remind_streak  boolean not null default false,
  save_prompt_off date,
  updated_at     timestamptz not null default now()
);
alter table public.profiles enable row level security;

create table if not exists public.save_codes (
  user_id    uuid primary key,
  code_hash  text not null unique,
  created_at timestamptz not null default now()
);
alter table public.save_codes enable row level security;

create table if not exists public.merge_tickets (
  token      text primary key,
  from_user  uuid not null,
  created_at timestamptz not null default now()
);
alter table public.merge_tickets enable row level security;

create table if not exists public.restore_attempts (
  user_id    uuid not null,
  created_at timestamptz not null default now()
);
alter table public.restore_attempts enable row level security;

-- Move everything from one user to another (combine, never lose).
create or replace function public._merge_user(p_from uuid, p_to uuid)
returns void language plpgsql security definer set search_path to 'public' as $$
begin
  if p_from is null or p_to is null or p_from = p_to then return; end if;
  insert into pokedex (user_id, pokemon_id, caught_on, rolled_on)
  select p_to, pokemon_id, caught_on, rolled_on from pokedex where user_id = p_from
  on conflict (user_id, pokemon_id) do update set
    caught_on = case when pokedex.caught_on is null then excluded.caught_on
                     when excluded.caught_on is null then pokedex.caught_on
                     else least(pokedex.caught_on, excluded.caught_on) end,
    rolled_on = case when pokedex.rolled_on is null then excluded.rolled_on
                     when excluded.rolled_on is null then pokedex.rolled_on
                     else least(pokedex.rolled_on, excluded.rolled_on) end;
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

-- ---- Account status --------------------------------------------------------
create or replace function public.my_account()
returns jsonb language sql security definer set search_path to 'public' as $$
  select jsonb_build_object(
    'email', (select email from auth.users where id = auth.uid()),
    'has_code', exists (select 1 from save_codes where user_id = auth.uid()),
    'display_name', (select display_name from profiles where user_id = auth.uid()),
    'remind_streak', coalesce((select remind_streak from profiles where user_id = auth.uid()), false),
    'save_prompt_off', (select save_prompt_off from profiles where user_id = auth.uid()),
    'wins', (select count(*) from daily_attempts where user_id = auth.uid() and outcome = 'win'),
    'dex', (select count(*) from pokedex where user_id = auth.uid()),
    'gems', _gem_balance(auth.uid())
  ) where auth.uid() is not null;
$$;

-- Display name (optional) + streak-reminder opt-in. Names go through the same
-- filter as comments.
create or replace function public.update_profile(p_name text, p_remind boolean)
returns jsonb language plpgsql security definer set search_path to 'public' as $$
declare n text := nullif(btrim(coalesce(p_name, '')), '');
begin
  if auth.uid() is null then return null; end if;
  if n is not null then
    if length(n) < 2 or length(n) > 20 then return jsonb_build_object('ok', false, 'error', 'Names must be 2–20 characters.'); end if;
    if n !~ '^[A-Za-z0-9 _.''-]+$' then return jsonb_build_object('ok', false, 'error', 'Use letters, numbers, spaces, - _ . or '' only.'); end if;
    if not _comment_is_clean(n) then return jsonb_build_object('ok', false, 'error', 'Please pick a different name.'); end if;
  end if;
  insert into profiles (user_id, display_name, remind_streak, updated_at)
  values (auth.uid(), n, coalesce(p_remind, false), now())
  on conflict (user_id) do update set display_name = excluded.display_name,
    remind_streak = excluded.remind_streak, updated_at = now();
  return jsonb_build_object('ok', true);
end $$;

-- "Not now" on the save prompt: hide it for 7 days.
create or replace function public.snooze_save_prompt()
returns void language sql security definer set search_path to 'public' as $$
  insert into profiles (user_id, save_prompt_off) values (auth.uid(), current_date + 7)
  on conflict (user_id) do update set save_prompt_off = current_date + 7;
$$;

-- ---- Save codes (no personal data) ----------------------------------------
-- The client makes the phrase; only its hash is stored. Re-calling replaces it.
create or replace function public.set_save_code(p_code text)
returns boolean language plpgsql security definer set search_path to 'public' as $$
begin
  if auth.uid() is null or length(coalesce(p_code, '')) < 16 then return false; end if;
  insert into save_codes (user_id, code_hash) values (auth.uid(), md5(lower(btrim(p_code))))
  on conflict (user_id) do update set code_hash = excluded.code_hash, created_at = now();
  return true;
end $$;

-- Enter a save code on this device: the saved progress moves here, and the code
-- now belongs to this device's user. Limited to 10 tries an hour per device.
create or replace function public.restore_save_code(p_code text)
returns jsonb language plpgsql security definer set search_path to 'public' as $$
declare src uuid; tries int;
begin
  if auth.uid() is null then return null; end if;
  select count(*) into tries from restore_attempts where user_id = auth.uid() and created_at > now() - interval '1 hour';
  if tries >= 10 then return jsonb_build_object('ok', false, 'error', 'Too many tries – please wait an hour.'); end if;
  insert into restore_attempts (user_id) values (auth.uid());
  select user_id into src from save_codes where code_hash = md5(lower(btrim(coalesce(p_code, ''))));
  if src is null then return jsonb_build_object('ok', false, 'error', 'That save code wasn''t recognised.'); end if;
  if src = auth.uid() then return jsonb_build_object('ok', true, 'same', true); end if;
  perform _merge_user(src, auth.uid());
  delete from save_codes where user_id = auth.uid();
  update save_codes set user_id = auth.uid() where user_id = src;
  return jsonb_build_object('ok', true);
end $$;

-- ---- Signing in on another device -----------------------------------------
-- Before signing in, the anonymous device takes a ticket; after signing in, the
-- account claims it and this device's anonymous progress is combined into it.
create or replace function public.create_merge_ticket()
returns text language plpgsql security definer set search_path to 'public' as $$
declare t text := md5(random()::text || clock_timestamp()::text || auth.uid()::text);
begin
  if auth.uid() is null then return null; end if;
  delete from merge_tickets where from_user = auth.uid() or created_at < now() - interval '1 day';
  insert into merge_tickets (token, from_user) values (t, auth.uid());
  return t;
end $$;

create or replace function public.claim_merge_ticket(p_token text)
returns boolean language plpgsql security definer set search_path to 'public' as $$
declare src uuid;
begin
  if auth.uid() is null then return false; end if;
  delete from merge_tickets where token = p_token and created_at > now() - interval '1 day'
  returning from_user into src;
  if src is null then return false; end if;
  perform _merge_user(src, auth.uid());
  return true;
end $$;

-- ---- Delete my account -----------------------------------------------------
create or replace function public.delete_my_account()
returns boolean language plpgsql security definer set search_path to 'public' as $$
declare u uuid := auth.uid();
begin
  if u is null then return false; end if;
  delete from pokedex where user_id = u;
  delete from gem_ledger where user_id = u;
  delete from referrals where referrer = u or friend = u;
  delete from ref_codes where user_id = u;
  delete from save_codes where user_id = u;
  delete from merge_tickets where from_user = u;
  delete from profiles where user_id = u;
  delete from daily_attempts where user_id = u;
  delete from daily_events where user_id = u;
  update daily_comments set user_id = null where user_id = u;
  delete from auth.users where id = u;
  return true;
end $$;

grant execute on function public.my_account(), public.update_profile(text, boolean),
  public.snooze_save_prompt(), public.set_save_code(text), public.restore_save_code(text),
  public.create_merge_ticket(), public.claim_merge_ticket(text), public.delete_my_account()
  to anon, authenticated;
revoke execute on function public._merge_user(uuid, uuid) from public, anon, authenticated;
