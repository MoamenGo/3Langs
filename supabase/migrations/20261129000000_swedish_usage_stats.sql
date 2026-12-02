-- 3Lang, 2026-11-29
--
-- 1. Swedish replaced Spanish as the third course language (the app did the
--    same on its local data in schema v3 and skips old 'es' rows it pulls).
-- 2. Usage stats: how many devices and accounts use the app and for how long.
--    Every device counts, signed in or not, under a random device id. No
--    name, email or content is stored for guests. Learners can turn it off in
--    Settings. Only admins (listed in app_admins) can read the totals.

-- ---------------------------------------------------------------------------
-- 1. Spanish -> Swedish
-- ---------------------------------------------------------------------------
alter table public.user_settings
  drop constraint if exists user_settings_active_language_check;
update public.user_settings set active_language = 'sv' where active_language = 'es';
alter table public.user_settings
  add constraint user_settings_active_language_check
  check (active_language in ('de','nl','sv'));

-- A Spanish track becomes the Swedish track (same plan, level back to A0).
delete from public.language_tracks o
where o.lang = 'es'
  and exists (select 1 from public.language_tracks n
              where n.user_id = o.user_id and n.lang = 'sv');
alter table public.language_tracks drop constraint if exists language_tracks_lang_check;
update public.language_tracks
set lang = 'sv', current_level = 'A0', current_unit_id = null, updated_at = now()
where lang = 'es';
alter table public.language_tracks
  add constraint language_tracks_lang_check check (lang in ('de','nl','sv'));

delete from public.interference_events where lang = 'es' or other_lang = 'es';
alter table public.interference_events
  drop constraint if exists interference_events_lang_check,
  drop constraint if exists interference_events_other_lang_check;
alter table public.interference_events
  add constraint interference_events_lang_check check (lang in ('de','nl','sv')),
  add constraint interference_events_other_lang_check check (other_lang in ('de','nl','sv'));

delete from public.level_assessments where lang = 'es';
alter table public.level_assessments drop constraint if exists level_assessments_lang_check;
alter table public.level_assessments
  add constraint level_assessments_lang_check check (lang in ('de','nl','sv'));

delete from public.card_states where card_id like 'es.%';
delete from public.lesson_progress where lesson_id like 'es.%';

create or replace function public.handle_new_user()
returns trigger language plpgsql security definer set search_path = public as $$
begin
  insert into public.user_settings (user_id) values (new.id) on conflict do nothing;
  insert into public.language_tracks (user_id, lang, status, start_date)
  values (new.id, 'de', 'active',    current_date),
         (new.id, 'sv', 'scheduled', current_date + 14),
         (new.id, 'nl', 'scheduled', current_date + 56)
  on conflict do nothing;
  return new;
end $$;

-- ---------------------------------------------------------------------------
-- 2. Usage stats
-- ---------------------------------------------------------------------------
-- One row per device per day: seconds the app was open and in front, and how
-- many times it was opened. user_id is filled once the device signs in.
create table if not exists public.usage_daily (
  device_id   uuid not null,
  day         date not null,
  user_id     uuid references auth.users on delete set null,
  platform    text not null default 'unknown',
  app_version text,
  ui_language text,
  seconds     int  not null default 0 check (seconds between 0 and 86400),
  opens       int  not null default 0 check (opens >= 0),
  first_at    timestamptz not null default now(),
  last_at     timestamptz not null default now(),
  primary key (device_id, day)
);
create index if not exists usage_daily_day_idx on public.usage_daily (day);
create index if not exists usage_daily_user_idx on public.usage_daily (user_id, day);

-- Nobody reads or writes the table directly: the app reports through
-- track_usage() and admins read through admin_usage_summary().
alter table public.usage_daily enable row level security;

-- Called by the app about once a minute while it is open, by guests too.
-- Adds to today's row; a single call can add at most 15 minutes.
create or replace function public.track_usage(
  p_device   uuid,
  p_day      date,
  p_seconds  int,
  p_opens    int,
  p_platform text,
  p_version  text,
  p_ui       text
) returns void
language plpgsql security definer set search_path = public as $$
begin
  if p_device is null or p_day is null
     or p_day < current_date - 30 or p_day > current_date + 1 then
    return;
  end if;
  insert into public.usage_daily as u
    (device_id, day, user_id, platform, app_version, ui_language, seconds, opens)
  values (
    p_device, p_day, auth.uid(),
    left(coalesce(p_platform, 'unknown'), 20),
    left(p_version, 20),
    left(p_ui, 5),
    least(greatest(coalesce(p_seconds, 0), 0), 900),
    least(greatest(coalesce(p_opens, 0), 0), 20)
  )
  on conflict (device_id, day) do update set
    user_id     = coalesce(auth.uid(), u.user_id),
    platform    = excluded.platform,
    app_version = coalesce(excluded.app_version, u.app_version),
    ui_language = coalesce(excluded.ui_language, u.ui_language),
    seconds     = least(u.seconds + excluded.seconds, 86400),
    opens       = u.opens + excluded.opens,
    last_at     = now();
end $$;

revoke all on function public.track_usage(uuid, date, int, int, text, text, text) from public;
grant execute on function public.track_usage(uuid, date, int, int, text, text, text)
  to anon, authenticated;

-- Who may see the stats. Add your own account after you sign up once:
--   insert into public.app_admins (user_id)
--   select id from auth.users where email = 'you@example.com';
create table if not exists public.app_admins (
  user_id uuid primary key references auth.users on delete cascade,
  added_at timestamptz not null default now()
);
alter table public.app_admins enable row level security;

create or replace function public.is_app_admin()
returns boolean language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.app_admins where user_id = auth.uid());
$$;
revoke all on function public.is_app_admin() from public;
grant execute on function public.is_app_admin() to authenticated;

-- Everything the stats page shows, in one call. p_tz is the admin's time zone
-- for "today" (devices report their own local day).
create or replace function public.admin_usage_summary(p_tz text default 'Africa/Cairo')
returns jsonb language plpgsql stable security definer set search_path = public as $$
declare
  today date := (now() at time zone coalesce(p_tz, 'UTC'))::date;
  result jsonb;
begin
  if not public.is_app_admin() then
    raise exception 'not allowed' using errcode = '42501';
  end if;

  select jsonb_build_object(
    'today', today,
    'devices_total', (select count(distinct device_id) from usage_daily),
    'accounts_total', (select count(*) from auth.users),
    'accounts_new_7d', (select count(*) from auth.users
                        where created_at >= now() - interval '7 days'),
    'active_today', (select count(distinct device_id) from usage_daily where day = today),
    'active_7d',  (select count(distinct device_id) from usage_daily where day > today - 7),
    'active_30d', (select count(distinct device_id) from usage_daily where day > today - 30),
    'accounts_active_7d', (select count(distinct user_id) from usage_daily
                           where day > today - 7 and user_id is not null),
    'minutes_today', (select coalesce(sum(seconds), 0) / 60 from usage_daily where day = today),
    'minutes_7d',  (select coalesce(sum(seconds), 0) / 60 from usage_daily where day > today - 7),
    'minutes_30d', (select coalesce(sum(seconds), 0) / 60 from usage_daily where day > today - 30),
    'minutes_total', (select coalesce(sum(seconds), 0) / 60 from usage_daily),
    'daily', (
      select coalesce(jsonb_agg(jsonb_build_object(
               'day', d.day,
               'devices', coalesce(x.devices, 0),
               'minutes', coalesce(x.minutes, 0)) order by d.day), '[]'::jsonb)
      from generate_series(today - 29, today, interval '1 day') as d(day)
      left join (
        select day, count(distinct device_id) as devices, sum(seconds) / 60 as minutes
        from usage_daily where day > today - 30 group by day
      ) x on x.day = d.day::date
    ),
    'platforms', (
      select coalesce(jsonb_agg(jsonb_build_object('platform', platform, 'devices', n)
                                order by n desc), '[]'::jsonb)
      from (select platform, count(distinct device_id) as n
            from usage_daily where day > today - 30 group by platform) p
    ),
    'versions', (
      select coalesce(jsonb_agg(jsonb_build_object('version', app_version, 'devices', n)
                                order by n desc), '[]'::jsonb)
      from (select coalesce(app_version, '?') as app_version, count(*) as n
            from (select distinct on (device_id) device_id, app_version
                  from usage_daily where day > today - 30
                  order by device_id, day desc) latest
            group by 1) v
    ),
    'accounts', (
      select coalesce(jsonb_agg(a order by a->>'last_day' desc nulls last), '[]'::jsonb)
      from (
        select jsonb_build_object(
          'email', u.email,
          'joined', u.created_at::date,
          'last_day', max(d.day),
          'days_30d', count(distinct d.day) filter (where d.day > today - 30),
          'minutes_30d', coalesce(sum(d.seconds) filter (where d.day > today - 30), 0) / 60,
          'minutes_total', coalesce(sum(d.seconds), 0) / 60
        ) as a
        from auth.users u
        left join usage_daily d on d.user_id = u.id
        group by u.id, u.email, u.created_at
        order by max(d.day) desc nulls last
        limit 200
      ) t
    )
  ) into result;
  return result;
end $$;
revoke all on function public.admin_usage_summary(text) from public;
grant execute on function public.admin_usage_summary(text) to authenticated;
