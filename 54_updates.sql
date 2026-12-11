-- 54: Share-message test. The result card shows one of several share messages
-- (picked at random, kept the same for that puzzle on that device). We log when
-- a message is SEEN and when the player SHARES with it showing, then compare.
--   nudge_seen_<variant>   – result card opened with that message
--   nudge_share_<variant>  – Share/Copy pressed while that message was showing
create or replace function public.log_daily_event(p_event text, p_pool text default null, p_date date default null)
returns void language sql security definer set search_path to 'public' as $$
  insert into public.daily_events (user_id, event, pool, puzzle_date)
  select auth.uid(), p_event, p_pool, p_date
  where p_event in ('share','copy','tutorial_start','tutorial_complete',
                    'tutorial_skip','tutorial_exit','tutorial_board_done','pokedex_open')
     or p_event ~ '^tutorial_step_[1-9][0-9]?$'
     or p_event ~ '^nudge_(seen|share)_[a-z]{2,12}$';
$$;

-- Results per message: puzzles where it was seen, how many of those were shared,
-- and how many friends then finished from a link shared that day.
create or replace function public.nudge_stats()
returns jsonb language sql security definer set search_path to 'public' as $$
  with seen as (
    select distinct substring(event from 'nudge_seen_(.*)') v, user_id, puzzle_date, pool
      from daily_events where event like 'nudge\_seen\_%'
  ), shared as (
    select distinct substring(event from 'nudge_share_(.*)') v, user_id, puzzle_date, pool
      from daily_events where event like 'nudge\_share\_%'
  ), friends as (
    select s.v, count(*) n
      from shared s join referrals r on r.referrer = s.user_id and r.puzzle_date = s.puzzle_date
     group by 1
  )
  select coalesce(jsonb_agg(jsonb_build_object(
           'variant', x.v, 'seen', x.seen, 'shared', x.shared, 'friends', coalesce(f.n, 0))
           order by x.v), '[]'::jsonb)
    from (select se.v, count(*) seen,
                 count(sh.v) shared
            from seen se left join shared sh using (v, user_id, puzzle_date, pool)
           group by se.v) x
    left join friends f on f.v = x.v;
$$;
grant execute on function public.nudge_stats() to anon, authenticated;
