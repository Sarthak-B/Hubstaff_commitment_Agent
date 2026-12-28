# Commitment Sheet Rules (spec)

Source of truth for how the automation marks each employee's commitment sheet.
Implemented in [src/commitment_agent/rules.py](src/commitment_agent/rules.py); tests in [tests/test_rules.py](tests/test_rules.py).
Defaults marked ⚙ can be changed with GitHub repo variables (see README).

## Schedule
- **10:15 AM IST** ⚙: reminder email to everyone whose reporting sheet doesn't mention yesterday yet.
- **11:15 AM IST** ⚙: marks **yesterday** for every active employee; done before 12:00.
- Whatever is in the reporting sheet at 11:15 AM counts as "updated on time".

## Commitment sheet layout
One continuous sheet per employee, header in row 1, one row per date. A missing date row is added at the bottom.

| Column | Header | Content |
|---|---|---|
| A | Date | `6- September - 2026` |
| B | Working Hours | Hubstaff result |
| C | Reporting Sheet | Reporting sheet status |

## Thresholds ⚙
- Full-time: **7:20**
- Intern: **6:00**
- Roster can override per day: `HALF DAY` = half, or `WORKING` + Min Hours.

## Column B — Working Hours
| Situation | Value | Colour | Note |
|---|---|---|---|
| Hours ≥ minimum | *(empty)* | **Green** | — |
| Hours < minimum, reason found | `05:06:00` | **White** | Reason |
| Hours < minimum, no reason | `05:06:00` | **Yellow** → **Red** | — |
| Off day (roster or already typed) | `WEEK OFF` / label | White | — |

## Column C — Reporting Sheet
| Situation | Colour |
|---|---|
| Updated for that date | **Green** |
| Not updated, reason found | White + note |
| Not updated, no reason | **Yellow** → **Red** |
| Off day | White, empty |

## Escalation
- First **2** ⚙ violations are yellow; every violation after that is red.
- ⚙ `ESCALATION_SCOPE=shared` (default): yellow cells in B and C count together. `separate`: each column has its own count.
- ⚙ `ESCALATION_RESET=monthly` (default): the count restarts on the 1st of each month. `never`: the whole sheet counts.
- The count is read from the sheet's colours, so a manager manually clearing a yellow also lowers the count.

## Reasons
- An LLM on Groq reads every tab of the reporting sheet, including cell notes, and looks for an explanation for that date: late, left early, outage, college, illness, and so on. A reason written for a date range that includes the day also counts. Ordinary task descriptions are not reasons.
- ⚙ `NOTE_ON_GREEN=no` (default): remarks on days with enough hours are not copied.
