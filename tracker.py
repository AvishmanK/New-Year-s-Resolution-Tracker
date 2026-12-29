# New Year's Resolution Tracker
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
# Level 1: Count unique check-in dates for each resolution.
# Level 2: Calculate longest and current daily streaks.
# Level 3: Calculate streaks with monthly freezes.
# Level 4: Calculate weekly goal streaks.
# Level 5: Clean messy logs and generate a report.
# Had ai help with planning code and guiding me and with debugging.
from datetime import date, timedelta

from data import CHECKINS, GOALS, RAW_LOG, TODAY


# -------- Level 1 --------
# How many different days have a check in for this resolution.
def days_done(checkins, resolution):
    dates = set()

    for day, name in checkins:
        if name == resolution:
            dates.add(day)

    return len(dates)


# -------- Level 2 --------
# (longest, current) streak of days in a row. A missed day breaks it.
def daily_streaks(checkins, resolution, today):
    dates = set()

    for day, name in checkins:
        if name == resolution:
            dates.add(date.fromisoformat(day))
    
    if len(dates) == 0:
        return (0, 0)
    
    sorted_dates = sorted(dates)

    longest = 1

    streak = 1

    for i in range(1, len(sorted_dates)):
        if sorted_dates[i] == sorted_dates[i - 1] + timedelta(days=1):
            streak += 1
        else:
            streak = 1

        longest = max(longest, streak)

    current_date = date.fromisoformat(today)

    if current_date not in dates:
        current_date -= timedelta(days=1)

    current = 0

    while current_date in dates:
        current += 1
        current_date -= timedelta(days=1)

    return (longest, current)


# -------- Level 3 --------
# Same as Level 2, with one freeze per calendar month.
def freeze_streaks(checkins, resolution, today):
    dates = set()

    for day, name in checkins:
        if name == resolution:
            dates.add(date.fromisoformat(day))
        
    if len(dates) == 0:
        return (0, 0)

    first_date = min(dates)
    today_date = date.fromisoformat(today)

    if today_date in dates:
        end_date = today_date

    else:
        end_date = today_date - timedelta(days=1)

    streak = 0
    longest = 0
    used_freezes = set()

    current_date = first_date

    while current_date <= end_date:
        if current_date in dates:
            streak += 1
            longest = max(longest, streak)

        else:
            month = (current_date.year, current_date.month)

            if month not in used_freezes:
                used_freezes.add(month)

            else:
                streak = 0
        
        current_date += timedelta(days = 1)

    return (longest, streak)


# -------- Level 4 --------
# (longest, current) streak of weeks in a row that met the goal.
def weekly_streaks(checkins, resolution, per_week, today):
    dates = set()

    for day, name in checkins:
        if name == resolution:
            dates.add(date.fromisoformat(day))

    if len(dates) == 0:
        return (0, 0)
#starting to use a dictionary
    week_days = {}

    for checkin_date in dates:
        monday = checkin_date - timedelta(days=checkin_date.weekday())

        if monday not in week_days:
            week_days[monday] = set()

        week_days[monday].add(checkin_date)

    today_date = date.fromisoformat(today)
    current_week = today_date - timedelta(days=today_date.weekday())

    first_week = min(week_days)

    streak = 0
    longest = 0

    week = first_week

    while week <= current_week:
        days = len(week_days.get(week, set()))

        if week == current_week and days < per_week:
            pass

        elif days >= per_week:
            streak += 1
            longest = max(longest, streak)

        else:
            streak = 0

        week += timedelta(days=7)

    return (longest, streak)


# -------- Level 5 --------
# Turn the messy log into check ins. Returns (checkins, bad_lines).
def clean_log(lines, goals, today):
    return None


# One row per resolution: (resolution, days, longest, current, unit).
def report(lines, goals, today):
    return None


if __name__ == "__main__":
    # Try your functions here.
    print(days_done(CHECKINS, "read"))
