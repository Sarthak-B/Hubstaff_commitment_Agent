import datetime as dt

from commitment_agent.dates import date_patterns, format_commitment_date, mentions_date, parse_any_date
from commitment_agent.rules import DayInput, Mark, Settings, decide, parse_hhmm

FT = parse_hhmm("7:20")
INTERN = parse_hhmm("6:00")


def test_full_hours_and_report_is_green_with_no_hours_written():
    r = decide(DayInput(tracked_seconds=FT + 60, min_seconds=FT, report_updated=True))
    assert (r.hours.mark, r.hours.value) == (Mark.GREEN, "")
    assert r.report.mark == Mark.GREEN
    assert r.violations == []


def test_exactly_minimum_is_green():
    assert decide(DayInput(FT, FT, True)).hours.mark == Mark.GREEN


def test_short_hours_with_reason_is_white_with_note():
    r = decide(DayInput(parse_hhmm("5:06"), FT, True, reason="Late to office- Have to go to clg"))
    assert (r.hours.mark, r.hours.value, r.hours.note) == (Mark.WHITE, "05:06:00", "Late to office- Have to go to clg")
    assert r.report.mark == Mark.GREEN


def test_short_hours_no_reason_first_and_second_are_yellow_then_red():
    marks = [decide(DayInput(parse_hhmm("5:00"), FT, True, prior_hours_violations=n)).hours.mark for n in range(4)]
    assert marks == [Mark.YELLOW, Mark.YELLOW, Mark.RED, Mark.RED]


def test_intern_threshold_is_six_hours():
    assert decide(DayInput(parse_hhmm("6:00"), INTERN, True)).hours.mark == Mark.GREEN
    assert decide(DayInput(parse_hhmm("5:59"), INTERN, True)).hours.mark == Mark.YELLOW


def test_report_missing_no_reason_is_violation():
    r = decide(DayInput(FT, FT, report_updated=False))
    assert r.hours.mark == Mark.GREEN
    assert r.report.mark == Mark.YELLOW


def test_shared_counter_both_cells_same_day():
    # one prior violation: hours becomes the 2nd (yellow), reporting the 3rd (red)
    r = decide(DayInput(parse_hhmm("4:00"), FT, False, prior_report_violations=1))
    assert (r.hours.mark, r.report.mark) == (Mark.YELLOW, Mark.RED)


def test_separate_counters():
    s = Settings(escalation_scope="separate")
    r = decide(DayInput(parse_hhmm("4:00"), FT, False, prior_hours_violations=2, prior_report_violations=0), s)
    assert (r.hours.mark, r.report.mark) == (Mark.RED, Mark.YELLOW)


def test_off_day_writes_label_and_white():
    r = decide(DayInput(0, FT, False, off_label="WEEK OFF"))
    assert (r.hours.value, r.hours.mark, r.report.mark) == ("WEEK OFF", Mark.WHITE, Mark.WHITE)
    assert r.violations == []


def test_commitment_date_round_trip():
    d = dt.date(2026, 9, 6)
    assert format_commitment_date(d) == "6- September - 2026"
    assert parse_any_date("6- September - 2026") == d
    assert parse_any_date("2- October - 2026") == dt.date(2026, 10, 2)
    assert parse_any_date("Gandhi jayanti holiday") is None


def test_date_mentions():
    pats = date_patterns(dt.date(2026, 12, 23))
    for text in ["23/12/2026", "23-12-26", "Dec 23", "23rd December", "2026-12-23", "23 Dec work"]:
        assert mentions_date(text, pats), text
    for text in ["13/12/2026", "Dec 3", "123 December"]:
        assert not mentions_date(text, pats), text
