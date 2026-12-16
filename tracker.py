# New Year's Resolution Tracker
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
#

from datetime import date, timedelta, datetime

from data import CHECKINS, GOALS, RAW_LOG, TODAY
from check import MORE_CHECKINS

def clean_datetimes(datetimes):
    clean_list = []
    for datetime in datetimes:
        clean_list.append(f"{datetime:%Y-%m-%d}")
    return clean_list

def convert_to_datetime(checkin_date):
    return datetime(int(checkin_date[0:4]), int(checkin_date[5:7]), int(checkin_date[8:]))

# -------- Level 1 --------
# How many different days have a check in for this resolution.
def days_done(checkins, resolution):
    done_days = len({checkin[0] for checkin in checkins if checkin[1] == resolution})
    return done_days


# -------- Level 2 --------
# (longest, current) streak of days in a row. A missed day breaks it.
def daily_streaks(checkins, resolution, today):
    days_sorted = sorted({convert_to_datetime(checkin[0]) for checkin in checkins if checkin[1] == resolution})
    longest = current = 0
    if days_sorted:
        longest = current = 1
    for prev_date, current_date in zip(days_sorted, days_sorted[1:]):

        if (current_date - prev_date).days == 1:
            current += 1
        else:
            current = 1
        if current > longest:
            longest = current
    date_today = convert_to_datetime(today)

    if days_sorted and (date_today - days_sorted[-1]).days > 1 : 
        current = 0
    return (longest, current)


# -------- Level 3 --------
# Same as Level 2, with one freeze per calendar month.
def freeze_streaks(checkins, resolution, today):
    days_sorted = sorted({convert_to_datetime(checkin[0]) for checkin in checkins if checkin[1] == resolution})
    longest = current = 0
    freeze_active = True
    # i = 0
    # clean_datetimes_list = clean_datetimes(days_sorted)
    if days_sorted:
        longest = current = 1
        # print(clean_datetimes_list[0], current, freeze_active)


    
    
    for prev_date, current_date in zip(days_sorted, days_sorted[1:]):
        # i+=1
        if current_date.month != prev_date.month:
            freeze_active = True
        if (current_date - prev_date).days == 1:
            current += 1
        elif not freeze_active:
            current = 1
        elif (current_date - prev_date).days == 2:
            if current_date.month == prev_date.month:
                freeze_active = False
            current+=1
        else:
            freeze_active = False
            current = 1
        if current > longest:
            longest = current

        # print(clean_datetimes_list[i], current, freeze_active)
    date_today = convert_to_datetime(today)
    if days_sorted and (date_today - days_sorted[-1]).days > 1 and (not freeze_active or (date_today - days_sorted[-1]).days > 2) : 
        current = 0
    return (longest, current)


# -------- Level 4 --------
# (longest, current) streak of weeks in a row that met the goal.
def weekly_streaks(checkins, resolution, per_week, today):
    days_sorted = sorted({convert_to_datetime(checkin[0]) for checkin in checkins if checkin[1] == resolution})

    weeks = dict()
    for date in days_sorted:
        week = date.isocalendar().week
        if week not in weeks:
            weeks[week] = []
        weeks[week].append(date)

    longest = current = 0
    clean_datetimes_list = clean_datetimes(days_sorted)
    print(clean_datetimes_list)
    print(weeks)
    date_today = convert_to_datetime(today)
    if weeks:
        if len(next(iter(weeks.values()))) >= per_week:
            longest = current = 1

    for prev_week, (current_week, current_days) in zip(weeks.keys(), dict(list(weeks.items())[1:]).items()):
        print(date_today.isocalendar().week,current_week )
        if (current_week - prev_week > 1 ):
            current = 0
        if (len(current_days) >= per_week):
            current += 1
        elif date_today.isocalendar().week != current_week and (date_today - current_days[0]).days < 300:
            current = 0
        if current > longest:
            longest = current

    return (longest, current)


# -------- Level 5 --------
# Turn the messy log into check ins. Returns (checkins, bad_lines).
def clean_log(lines, goals, today):
    return None


# One row per resolution: (resolution, days, longest, current, unit).
def report(lines, goals, today):
    return None


if __name__ == "__main__":
    # Try your functions here.
    # print(days_done(CHECKINS, "read"))
    # print(daily_streaks(CHECKINS,"read",TODAY))
    # print(freeze_streaks(CHECKINS, "code", TODAY))
    print(weekly_streaks(CHECKINS,"read",5,TODAY))
