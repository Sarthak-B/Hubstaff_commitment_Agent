"""Copies the HR Overview + HR Calc tabs of one reporting sheet into another.

The tabs are copied with their formatting, then every formula is written again so its references
point at the new sheet's own tabs. HR Calc's source formula is rebuilt for the new sheet's
Daily Reporting columns (date in A, tasks / notes / links where given).
"""

from __future__ import annotations

import logging

import gspread

from .extra_hours import reporting_tab

log = logging.getLogger(__name__)

TABS = ["HR Calc", "HR Overview"]
OLD_LABEL = "Aditya  ·  AI Associate"
NOTES_HEADER = "Notes (extra hours)"


def _grid(sh: gspread.Spreadsheet, title: str) -> list[list[dict]]:
    meta = sh.fetch_sheet_metadata(params={
        "includeGridData": "true", "ranges": f"'{title}'",
        "fields": "sheets(data.rowData.values(userEnteredValue,dataValidation))",
    })
    return [rd.get("values", []) for rd in (meta["sheets"][0].get("data") or [{}])[0].get("rowData", [])]


def source_formula(dr: str, first_row: int, tasks: str, notes: str, links: str, clean_tasks: bool = False) -> str:
    """HR Calc!A8: date, tasks, notes, links of every dated row (dates before 2020 are typos)."""
    q = f"'{dr}'!"
    col = lambda c: f"{q}{c}{first_row}:{c}"
    task_col = col(tasks)
    if clean_tasks:
        # Free-form daily reports: drop carriage returns, the "Today's reporting / working hrs /
        # today's tasks" header lines and everything from "tomorrow's task" on.
        # "- task" lines become "1. task", which HR Calc turns into bullets.
        task_col = (f'ARRAYFORMULA(REGEXREPLACE(REGEXREPLACE(REGEXREPLACE(REGEXREPLACE('
                    f'SUBSTITUTE({col(tasks)},CHAR(13),""),'
                    f'"(?is)\\n\\s*tomorrow.?s tasks?.*$",""),'
                    f'"(?im)^\\s*(today.?s reporting|working hrs|today.?s tasks?)[^\\n]*(\\n|$)",""),'
                    f'"^\\s+|\\s+$",""),'
                    f'"(?m)^[ \\t]*[-•*][ \\t]*","1. "))')
    return (f"=FILTER(HSTACK({col('A')},{task_col},{col(notes)},{col(links)}),"
            f"ISNUMBER({col('A')}),{col('A')}>=DATE(2020,1,1),LEN({col(tasks)}&{col(notes)})>0)")


def rebuild_source(gc: gspread.Client, dest_url: str, tasks: str, notes: str, links: str, first_row: int,
                   clean_tasks: bool) -> None:
    dst = gc.open_by_url(dest_url)
    dst.worksheet("HR Calc").update_acell(
        "A8", source_formula(reporting_tab(dst).title, first_row, tasks, notes, links, clean_tasks))


def copy_tabs(gc: gspread.Client, source_url: str, dest_url: str, label: str,
              tasks: str = "B", notes: str = "C", links: str = "D", first_row: int = 6,
              clean_tasks: bool = False) -> None:
    src, dst = gc.open_by_url(source_url), gc.open_by_url(dest_url)
    existing = {ws.title for ws in dst.worksheets()}
    if existing & set(TABS):
        raise ValueError(f"The destination already has {sorted(existing & set(TABS))}: delete them first")
    dr = reporting_tab(dst)

    # The notes column must be free (or already ours) before anything is written to it.
    ncol = gspread.utils.a1_to_rowcol(f"{notes}1")[1]
    values = dr.col_values(ncol)
    header_row = first_row - 1
    filled = [v for i, v in enumerate(values, start=1) if str(v).strip() and i != header_row]
    if filled:
        log.info("Column %s of Daily Reporting already has notes: kept as they are", notes)
    if header_row >= 1 and not (len(values) >= header_row and str(values[header_row - 1]).strip()):
        dr.update_acell(f"{notes}{header_row}", NOTES_HEADER)

    new_ids = {}
    for title in TABS:
        res = src.worksheet(title).copy_to(dst.id)
        ws = dst.get_worksheet_by_id(res["sheetId"])
        ws.update_title(title)
        new_ids[title] = ws.id

    formula_a8 = source_formula(dr.title, first_row, tasks, notes, links, clean_tasks)
    requests = []
    for title in TABS:
        ws = dst.get_worksheet_by_id(new_ids[title])
        updates = []
        for r, row in enumerate(_grid(src, title), start=1):
            for c, v in enumerate(row, start=1):
                uev = v.get("userEnteredValue", {})
                a1 = gspread.utils.rowcol_to_a1(r, c)
                if "formulaValue" in uev:
                    f = uev["formulaValue"]
                    if title == "HR Calc" and a1 == "A8":
                        f = formula_a8
                    updates.append({"range": a1, "values": [[f.replace(OLD_LABEL, label)]]})
                elif "stringValue" in uev and "Notes column of Daily Reporting" in uev["stringValue"]:
                    updates.append({"range": a1, "values": [[uev["stringValue"].replace(
                        "the Notes column of Daily Reporting", f"column {notes} ({NOTES_HEADER}) of Daily Reporting")]]})
                if "dataValidation" in v:
                    requests.append({"setDataValidation": {
                        "range": {"sheetId": ws.id, "startRowIndex": r - 1, "endRowIndex": r,
                                  "startColumnIndex": c - 1, "endColumnIndex": c},
                        "rule": v["dataValidation"]}})
        if updates:
            ws.batch_update(updates, value_input_option="USER_ENTERED")
    if requests:
        dst.batch_update({"requests": requests})
