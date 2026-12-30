import datetime as dt
from zoneinfo import ZoneInfo

from commitment_agent import extra_hours as xh

H = 3600
MIN = 7 * H + 20 * 60


def _w(worked, late=None):
    until = dt.datetime(2026, 12, 29, *late, tzinfo=ZoneInfo("Asia/Kolkata")) if late else None
    return xh.DayWork(dt.date(2026, 12, 28), worked, worked, until)


def test_hours_above_minimum_rounded_to_quarter():
    extra, off = xh.extra_seconds(9 * H + 37 * 60, MIN, "1. Tasks", "")
    assert not off and extra == 2 * H + 17 * 60
    assert xh.note_line(_w(9 * H + 37 * 60, (1, 40)), extra, off) == \
        "Extra 2.25 hours (Hubstaff 9:37 tracked, worked till 1:40 AM)"


def test_off_day_counts_every_hour():
    extra, off = xh.extra_seconds(5 * H + 2 * 60, MIN, "1. Tasks", "worked on a week off")
    assert off and extra == 5 * H + 2 * 60
    assert xh.note_line(_w(5 * H + 2 * 60), extra, off) == "Extra 5 hours (Hubstaff 5:02 tracked on an off day)"


def test_half_day_still_needs_the_full_minimum():
    assert xh.extra_seconds(6 * H + 29 * 60, MIN, "Half Day Due to Cllg Task", "")[0] == 0
    assert xh.extra_seconds(8 * H, MIN, "", "HALF DAY DUE TO COLLEGE WORK")[0] == 40 * 60


def test_nothing_below_a_quarter_hour():
    assert xh.note_line(_w(MIN + 5 * 60), 5 * 60, False) == ""


def test_merge_keeps_own_notes_and_replaces_previous_line():
    old = "Worked Late Night\nExtra 1.5 hours (Hubstaff 8:50 tracked)"
    assert xh.merge_note(old, "Extra 2 hours (Hubstaff 9:20 tracked)") == \
        "Worked Late Night\nExtra 2 hours (Hubstaff 9:20 tracked)"
    assert xh.merge_note(old, "") == "Worked Late Night"
    assert xh.merge_note("", "Extra 1 hours (Hubstaff 8:20 tracked)") == "Extra 1 hours (Hubstaff 8:20 tracked)"


def test_line_matches_hr_calc_pattern():
    import re
    # HR Calc: (?:EXTRA|OVERTIME)\s*[:\-]?\s*(\d+(?:\.\d+)?)\s*(?:HOURS?|HRS?|H)\b
    line = xh.note_line(_w(10 * H), 10 * H - MIN, False).upper()
    assert re.search(r"(?:EXTRA|OVERTIME)\s*[:\-]?\s*(\d+(?:\.\d+)?)\s*(?:HOURS?|HRS?|H)\b", line)[1] == "2.75"
    assert not re.search(r"(\d+(?:\.\d+)?)\s*(?:EXTRA|OVERTIME)\s*(?:HOURS?|HRS?|H)\b", line)


def test_one_hour_singular():
    assert xh.note_line(_w(MIN + H), H, False) == "Extra 1 hour (Hubstaff 8:20 tracked)"


def test_week_off_mentioned_for_tomorrow_is_not_an_off_day():
    tasks = "Today’s reporting: \r\nworking hrs: 8:30hrs\r\n\r\ntoday's tasks:\r\n- broadcast\r\n\r\ntomorrow's task-\r\n- weekoff\r"
    assert xh.extra_seconds(8 * H + 30 * 60, MIN, tasks, "") == (70 * 60, False)
    assert xh.extra_seconds(5 * H, MIN, "tomorrow's task - christmas holiday", "")[1] is False
    assert xh.extra_seconds(5 * H, MIN, "worked on a week off\ntomorrow's task - x", "")[1] is True
