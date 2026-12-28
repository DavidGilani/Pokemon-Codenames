-- 58_updates.sql : comment alert emails.
--  * "Comment reported" only goes out for a real player report, not when the
--    owner hides a comment on the QA page (only a report changes reported_at).
--  * Evil Dozen emails show the board number without its stand-in 2020 date.
do $mig$
declare d text;
begin
  d := pg_get_functiondef('public._notify_comment()'::regprocedure);
  if position('reported_at is distinct' in d) = 0 then
    d := replace(d, 'old.status = ''visible'' and new.status = ''hidden'' then',
      'old.status = ''visible'' and new.status = ''hidden'' and new.reported_at is distinct from old.reported_at then');
    if position('reported_at is distinct' in d) = 0 then raise exception 'report check not patched'; end if;
  end if;
  if position('when new.pool = ''evil'' then ''''' in d) = 0 then
    d := replace(d, '''Puzzle: '' || to_char(new.puzzle_date, ''Dy DD Mon YYYY'') || '' – '' || v_pool',
      '''Puzzle: '' || case when new.pool = ''evil'' then '''' else to_char(new.puzzle_date, ''Dy DD Mon YYYY'') || '' – '' end || v_pool');
    if position('when new.pool = ''evil'' then ''''' in d) = 0 then raise exception 'date not patched'; end if;
  end if;
  execute d;
end $mig$;
