-- 55: Special occasions for the QA overview (the 🎃/🎄 marker next to a date).
create or replace function public.list_daily_themes(p_from date, p_to date)
returns table(theme_date date, name text, emoji text)
language sql stable security definer set search_path to 'public' as $$
  select theme_date, name, emoji from daily_themes
   where theme_date between p_from and p_to order by theme_date;
$$;
grant execute on function public.list_daily_themes(date, date) to anon, authenticated;
