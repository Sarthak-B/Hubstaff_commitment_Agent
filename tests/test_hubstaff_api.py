from commitment_agent.hubstaff_api import normalize_name, sum_tracked


def test_sums_project_rows_per_member():
    names = {1: "Riya  Sharma", 2: "Aman Gupta"}
    rows = [
        {"user_id": 1, "tracked": 3600},
        {"user_id": 1, "tracked": 1800},
        {"user_id": 2, "tracked": 600},
        {"user_id": 3, "tracked": 999},  # unknown user: ignored
    ]
    assert sum_tracked(rows, names) == {"riya sharma": 5400, "aman gupta": 600}


def test_no_rows():
    assert sum_tracked([], {1: "A"}) == {}


def test_normalize_name():
    assert normalize_name("  Riya   Sharma ") == "riya sharma"


def test_sum_late_night_totals_and_last_end_in_local_time():
    from commitment_agent.hubstaff_api import sum_late_night

    names = {1: "Riya Sharma"}
    slots = [  # 18:30 UTC = 00:00 IST
        {"user_id": 1, "starts_at": "2026-12-27T18:30:00Z", "tracked": 600},
        {"user_id": 1, "starts_at": "2026-12-27T22:20:00Z", "tracked": 300},  # 03:50 IST, ends 03:55
        {"user_id": 1, "starts_at": "2026-12-27T19:00:00Z", "tracked": 0},
        {"user_id": 9, "starts_at": "2026-12-27T19:00:00Z", "tracked": 600},
    ]
    late = sum_late_night(slots, names, "Asia/Kolkata")
    assert list(late) == ["riya sharma"]
    assert late["riya sharma"].seconds == 900
    assert late["riya sharma"].until.strftime("%H:%M") == "03:55"


def test_late_off_label_detection():
    from commitment_agent.sheets import is_off_label

    assert is_off_label("WEEK OFF") and is_off_label("CL")
    assert not is_off_label("05:00:00 + 04:00:00") and not is_off_label("05:01:00") and not is_off_label("green")
