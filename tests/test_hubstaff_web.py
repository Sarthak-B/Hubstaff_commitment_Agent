from commitment_agent.hubstaff_web import normalize_name, parse_rows


def test_reads_time_column_by_header():
    rows = [
        ["Member", "Activity", "Time", "Idle"],
        ["Riya  Sharma", "65%", "7:25:10", "0:10:00"],
        ["Aman Gupta", "40%", "5:06:00", "1:00:00"],
        ["Total", "", "12:31:10", ""],
    ]
    assert parse_rows(rows) == {"riya sharma": 7 * 3600 + 25 * 60 + 10, "aman gupta": 5 * 3600 + 6 * 60}


def test_falls_back_to_first_duration_and_sums_repeats():
    rows = [["Aman Gupta", "Project A", "2:00"], ["Aman Gupta", "Project B", "3:30:00"], ["", "", ""]]
    assert parse_rows(rows) == {"aman gupta": 5 * 3600 + 30 * 60}


def test_no_rows():
    assert parse_rows([["Member", "Time"]]) == {}


def test_normalize_name():
    assert normalize_name("  Riya   Sharma ") == "riya sharma"
