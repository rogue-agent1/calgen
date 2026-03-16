#!/usr/bin/env python3
"""Generate text calendars for any month/year."""
import calendar, argparse, datetime
def main():
    p = argparse.ArgumentParser()
    now = datetime.date.today()
    p.add_argument("-y", "--year", type=int, default=now.year)
    p.add_argument("-m", "--month", type=int, default=now.month)
    p.add_argument("--full-year", action="store_true")
    p.add_argument("--start-monday", action="store_true")
    a = p.parse_args()
    c = calendar.TextCalendar(0 if a.start_monday else 6)
    if a.full_year: print(c.formatyear(a.year))
    else: print(c.formatmonth(a.year, a.month))
if __name__ == "__main__": main()
