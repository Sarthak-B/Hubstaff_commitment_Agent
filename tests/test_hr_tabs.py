import re

from commitment_agent.hr_tabs import source_formula


def test_source_formula_for_other_layout():
    assert source_formula("Daily Reporting ", 2, "C", "G", "D") == (
        "=FILTER(HSTACK('Daily Reporting '!A2:A,'Daily Reporting '!C2:C,'Daily Reporting '!G2:G,"
        "'Daily Reporting '!D2:D),ISNUMBER('Daily Reporting '!A2:A),'Daily Reporting '!A2:A>=DATE(2020,1,1),"
        "LEN('Daily Reporting '!C2:C&'Daily Reporting '!G2:G)>0)")


def test_clean_tasks_regexes_do_what_they_say():
    f = source_formula("Daily Reporting ", 2, "C", "G", "D", clean_tasks=True)
    pats = [p.replace("\\\\", "\\") for p in re.findall(r'"(\(\?[a-z]+\)[^"]*|\^[^"]*)"', f)]
    text = "Today’s reporting: \nworking hrs: 7:30hrs  (hubstaff) \n\ntoday's tasks:\n- replay broadcast\n- sms\n\ntomorrow's task-\n-  next event"
    out = text
    for p in pats:
        flags = 0
        m = re.match(r"\(\?([a-z]+)\)", p)
        if m:
            flags = (re.I if "i" in m[1] else 0) | (re.S if "s" in m[1] else 0) | (re.M if "m" in m[1] else 0)
            p = p[m.end():]
        out = re.sub(p, "", out, flags=flags)
    assert out == "- replay broadcast\n- sms"
