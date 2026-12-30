from commitment_agent.hr_tabs import source_formula


def test_source_formula_for_other_layout():
    assert source_formula("Daily Reporting ", 2, "C", "G", "D") == (
        "=FILTER(HSTACK('Daily Reporting '!A2:A,'Daily Reporting '!C2:C,'Daily Reporting '!G2:G,"
        "'Daily Reporting '!D2:D),ISNUMBER('Daily Reporting '!A2:A),"
        "LEN('Daily Reporting '!C2:C&'Daily Reporting '!G2:G)>0)")
