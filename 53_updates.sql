-- 53: QA page stats for the new features (Pokédex, gems, friend links, streak
-- saves, rolls, saved progress). Counts only – no personal details.
create or replace function public.feature_stats()
returns jsonb language sql security definer set search_path to 'public' as $$
  select jsonb_build_object(
    'since', '2026-11-28',
    -- Pokédex
    'dex_players_7d', (select count(distinct a.user_id) from pokedex_catch_log l
                         join daily_attempts a on a.id = l.attempt_id where l.created_at > now() - interval '7 days'),
    'dex_players_all', (select count(distinct a.user_id) from pokedex_catch_log l
                         join daily_attempts a on a.id = l.attempt_id),
    'catch_wins_7d', (select count(*) from pokedex_catch_log where created_at > now() - interval '7 days'),
    'shiny', (select count(*) from pokedex where catch_count >= 10),
    'shiny_players', (select count(distinct user_id) from pokedex where catch_count >= 10),
    'gen1_complete', (select count(*) from (select user_id from pokedex where pokemon_id <= 151
                       group by 1 having count(*) = 151) x),
    'pokedex_opens_7d', (select count(distinct user_id) from daily_events where event = 'pokedex_open' and created_at > now() - interval '7 days'),
    -- Sharing & friends
    'shares_7d', (select count(*) from daily_events where event in ('share','copy') and created_at > now() - interval '7 days'),
    'sharers_7d', (select count(distinct user_id) from daily_events where event in ('share','copy') and created_at > now() - interval '7 days'),
    'friend_finishes', (select count(*) from referrals),
    'friend_finishes_new', (select count(*) from referrals where is_new),
    'referrers', (select count(distinct referrer) from referrals),
    -- Gems
    'gems_earned', (select coalesce(sum(delta), 0) from gem_ledger where delta > 0),
    'gems_spent', (select coalesce(-sum(delta), 0) from gem_ledger where delta < 0),
    'streak_saves', (select count(*) from gem_ledger where reason = 'streak_save'),
    'rolls', (select count(*) from gem_ledger where reason = 'roll'),
    'gem_holders', (select count(*) from (select user_id from gem_ledger group by 1 having sum(delta) > 0) x),
    -- Saved progress
    'saved_email', (select count(*) from auth.users where coalesce(email, '') <> ''),
    'saved_code', (select count(*) from save_codes),
    'named', (select count(*) from profiles where display_name is not null),
    'reminders', (select count(*) from profiles where remind_streak),
    'prompt_snoozed', (select count(*) from profiles where save_prompt_off is not null)
  );
$$;
grant execute on function public.feature_stats() to anon, authenticated;

-- Let the site log Pokédex opens.
create or replace function public.log_daily_event(p_event text, p_pool text default null, p_date date default null)
returns void language sql security definer set search_path to 'public' as $$
  insert into public.daily_events (user_id, event, pool, puzzle_date)
  select auth.uid(), p_event, p_pool, p_date
  where p_event in ('share','copy','tutorial_start','tutorial_complete',
                    'tutorial_skip','tutorial_exit','tutorial_board_done','pokedex_open')
     or p_event ~ '^tutorial_step_[1-9][0-9]?$';
$$;
