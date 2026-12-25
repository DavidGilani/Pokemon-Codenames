-- 57_updates.sql : evil boards 1 and 2 are shown swapped (EVIL_NO in app.js), so
-- comment alert emails use the same numbers. No board, result or gem data moves.
do $mig$
declare d text;
begin
  d := pg_get_functiondef('public._notify_comment()'::regprocedure);
  if position('when 1 then 2' in d) = 0 then
    d := replace(d, '|| extract(day from new.puzzle_date)::int',
      '|| (case extract(day from new.puzzle_date)::int when 1 then 2 when 2 then 1 else extract(day from new.puzzle_date)::int end)');
    if position('when 1 then 2' in d) = 0 then raise exception '_notify_comment not patched'; end if;
    execute d;
  end if;
end $mig$;
