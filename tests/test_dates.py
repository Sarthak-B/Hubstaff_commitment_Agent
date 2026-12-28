import datetime as dt

import pytest

from commitment_agent.dates import format_like, infer_years, parse_with_year_flag

D = dt.date(2026, 12, 27)


@pytest.mark.parametrize("sample,expected", [
    ("27- July - 2026", "27- December - 2026"),
    ("26 - December - 2026", "27 - December - 2026"),
    ("24 Apr 2023", "27 Dec 2026"),
    ("28 December", "27 December"),
    ("05/01/2027", "27/12/2026"),
    ("3/1", "27/12"),
    ("6 Jan 27", "27 Dec 26"),
    ("8 January 27", "27 December 26"),
    ("8/1/27", "27/12/26"),
    ("28-Dec-26", "27-Dec-26"),
    ("1 November 24", "27 December 26"),
])
def test_new_rows_copy_the_sheets_date_style(sample, expected):
    assert format_like(sample, D) == expected


def test_year_flag():
    assert parse_with_year_flag("28 December") == (dt.date(2024, 12, 28), False)
    assert parse_with_year_flag("29 February") == (dt.date(2024, 2, 29), False)
    assert parse_with_year_flag("6 Jan 27") == (dt.date(2027, 1, 6), True)
    assert parse_with_year_flag("WEEK OFF") == (None, False)


def test_yearless_rows_get_years_in_order():
    rows = [parse_with_year_flag(s) for s in ["24 Apr 2023", "31 Dec", "1 Jan", "27 Dec", "28 Dec", "1 Jan"]]
    assert infer_years(rows, dt.date(2026, 12, 28)) == [
        dt.date(2023, 4, 24), dt.date(2023, 12, 31), dt.date(2024, 1, 1),
        dt.date(2024, 12, 27), dt.date(2024, 12, 28), dt.date(2025, 1, 1)]


def test_sheet_with_no_years_ends_near_today():
    rows = [parse_with_year_flag(s) for s in ["30/11", "1/12", "27/12", "3/1"]]
    assert infer_years(rows, dt.date(2026, 12, 28))[-2:] == [dt.date(2026, 12, 27), dt.date(2027, 1, 3)]


def test_leap_day_without_a_year():
    rows = [parse_with_year_flag(s) for s in ["4/10", "27/2", "28/2", "29/2", "1/3", "27/12", "3/1", "27/12", "3/1", "27/12", "3/1"]]
    out = infer_years(rows, dt.date(2026, 12, 28))
    assert out[3] == dt.date(2024, 2, 29) and out[-1] == dt.date(2027, 1, 3) and len(set(out)) == len(out)
