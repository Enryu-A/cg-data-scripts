#!/usr/bin/env python3
import json

def flag_monthday(datestr):
    """a date in this range is likely a month/day entered by a user, but stored as a month/year by Wikidata; check to make sure this isn't the case"""
    try:
        y,m,d = [int(x) for x in datestr.split('T')[0].rsplit('-', 2)]
        # is "year" in the range where it could actually be a day of the month?
        y_inrange = y in range(1,32)
        # is a month specified  and valid? (unspecified == 0)
        m_inrange = m in range(1,13)
        if y_inrange and m_inrange and d == 0:
            return True
        else:
            return False
    except:
        return False

def year_only(claim):
    """Return a CE year only for claims with Wikidata year precision."""
    if len(claim) < 3 or claim[2] != 9:
        return None
    try:
        year, month, day = claim[1].split('T')[0].rsplit('-', 2)
        if month == day == '00' and int(year) > 0:
            return int(year)
    except (AttributeError, ValueError):
        return None
    return None


def flagged_dates(claims):
    """Report possible abbreviated years alongside month/day mistakes."""
    # Compare the same property so a modern reprint does not flag a birth date.
    modern = set()
    for claim in claims:
        year = year_only(claim)
        if year is not None and 1900 <= year <= 2099:
            modern.add((claim[0], year % 100))
    for claim in claims:
        year = year_only(claim)
        if flag_monthday(claim[1]) or (
                year is not None and year < 100 and (claim[0], year) in modern):
            yield claim[1]


if __name__ == '__main__':
    with open('date_claims.json') as dates_file:
        dates_obj = json.load(dates_file)
    for item, claims in dates_obj.items():
        for date in flagged_dates(claims):
            print(item, date)
