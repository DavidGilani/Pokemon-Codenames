-- 59_updates.sql : load a batch of new boards from the repo. Internal only: no
-- grants to players. Used after pushing daily_tools/board_batch.json to main.
--
--   1. select net.http_get('https://raw.githubusercontent.com/DavidGilani/Pokemon-Codenames/<commit sha>/daily_tools/board_batch.json');
--      -> returns a request id. Use the commit sha, not "main", which can be cached.
--   2. a few seconds later:  select public._load_board_batch(<request id>);
--      -> returns how many boards were added. Dates that already have a board are
--         left alone unless you pass true as a second argument.
create or replace function public._load_board_batch(p_req bigint, p_overwrite boolean default false)
returns int language plpgsql security definer set search_path = public as $$
declare v jsonb; n int;
begin
  select content::jsonb into v from net._http_response where id = p_req and status_code = 200;
  if v is null then raise exception 'No finished download with id %', p_req; end if;
  if exists (select 1 from jsonb_array_elements(v) b where b->>'pool' not in ('gen1','mixed')
               or jsonb_array_length(b->'tiles') <> 25 or (b->>'date')::date <= current_date
               or (select count(*) from jsonb_array_elements(b->'tiles') t where t->>'colour' = 'blue') <> 9) then
    raise exception 'A board in this batch looks wrong; nothing loaded';
  end if;
  insert into daily_puzzles (puzzle_date, pool, clues, hints, tiles)
  select (b->>'date')::date, b->>'pool', b->'clues', b->'hints', b->'tiles' from jsonb_array_elements(v) b
  on conflict (puzzle_date, pool) do update set clues = excluded.clues, hints = excluded.hints, tiles = excluded.tiles
    where p_overwrite;
  get diagnostics n = row_count;
  return n;
end $$;
revoke all on function public._load_board_batch(bigint, boolean) from public, anon, authenticated;
