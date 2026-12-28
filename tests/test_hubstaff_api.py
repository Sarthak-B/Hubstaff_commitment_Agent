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
