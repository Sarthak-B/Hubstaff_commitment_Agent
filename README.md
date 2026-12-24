# Hubstaff Commitment Agent

Every day at **12:00 PM IST** the agent reads each employee's **Hubstaff** hours and **reporting sheet**, then updates their **commitment sheet** for the previous day.

```
 Dashboard (FlexiFunnels)          GitHub Actions, daily 12:00 IST
 employees + roster/leave  ──►  1. Hubstaff (Playwright login) ── hours
 (saved as GitHub Variables)    2. Reporting sheet (Groq LLM) ─── reported? reason?
                                3. Commitment sheet ◄── green / white+note / yellow / red
```

Rules: [RULES.md](RULES.md). Everything runs on GitHub, so there's nothing to install and no `.env` file.

## Secrets and variables

Set these in repo **Settings → Secrets and variables → Actions**.

**Secrets**

| Name | What |
|---|---|
| `GOOGLE_SERVICE_ACCOUNT_JSON` | The whole JSON key file of a Google service account (see below) |
| `HUBSTAFF_EMAIL` | Hubstaff login email (owner/manager, 2-step verification off) |
| `HUBSTAFF_PASSWORD` | Hubstaff password |
| `GROQ_API_KEY` | From [console.groq.com/keys](https://console.groq.com/keys) |

**Variables:** `EMPLOYEES` and `ROSTER` are **created and edited by the dashboard**; don't edit them by hand. Everything else is optional:

| Name | Default | What |
|---|---|---|
| `TIMEZONE` | `Asia/Kolkata` | |
| `FULL_TIME_MIN` / `INTERN_MIN` | `7:20` / `6:00` | Minimum hours |
| `MAX_YELLOWS` | `2` | Yellows before every violation turns red |
| `ESCALATION_SCOPE` | `shared` | `shared`: hours and reporting yellows count together. `separate`: counted apart |
| `ESCALATION_RESET` | `monthly` | `monthly`: count restarts each month. `never`: the whole sheet counts |
| `NOTE_ON_GREEN` | `no` | `yes`: copy remarks as a note even on green days |
| `GROQ_MODEL` | `openai/gpt-oss-120b` | |
| `REPORT_MAX_CHARS` | `16000` | Characters of each reporting sheet sent to Groq |
| `HUBSTAFF_ORG_ID`, `HUBSTAFF_REPORT_URL`, `HUBSTAFF_TIME_COLUMN` | auto / built-in / `Time` | Only if **Check Hubstaff login** shows wrong times |
| `SHOW_DETAILS_IN_LOGS` | off | `true` lists names, hours and reasons on each run's summary page. **Private repo only.** |

## Setup

1. **Google service account** (lets the agent open the sheets):
   - In [Google Cloud Console](https://console.cloud.google.com/), create a project and enable **Google Sheets API**.
   - Go to **IAM & Admin → Service Accounts → Create**, then **Keys → Add key → JSON**. Paste the whole file into the `GOOGLE_SERVICE_ACCOUNT_JSON` secret.
   - Share each person's **commitment sheet as Editor** and **reporting sheet as Viewer** with the service account email (`client_email` in the JSON).
2. **Hubstaff:** add the email and password secrets. Then, in the **Actions** tab, run **Check Hubstaff login** to confirm it reads the report.
3. **Groq:** add `GROQ_API_KEY`.
4. **Dashboard:**
   - Paste [dashboard/dashboard.html](dashboard/dashboard.html) into a FlexiFunnels **HTML element**.
   - Unlock it with a GitHub token (below).
   - Add your employees, with name, department, full-time or intern, Hubstaff name, commitment sheet link and reporting sheet link.
5. **Done.** The **Commitment sheets** workflow runs daily at 12:00 IST. From the dashboard's **Run** tab you can also run it for any date, department or person, or as a dry run.

### Dashboard token
Go to GitHub → Settings → Developer settings → **Fine-grained tokens** → Generate new token:
- **Repository access:** only `Hubstaff_commitment_Agent`.
- **Permissions:** **Actions: Read and write**, **Variables: Read and write**.

The token is kept only in the browser that uses it. The HTML contains no secrets. Anyone with such a token can edit employees and the roster and start runs, so give one only to people who should.

### Roster & leave
In the dashboard, add leave, week off, holiday, half day, or a special shift (`WORKING` with minimum hours) for a person, a department or `ALL`, over a date range. A person's own entry beats a department entry, which beats `ALL`. Add entries **before 12:00 PM** so that day's run uses them.

## Things to know
- **On-time reporting** is judged by what the reporting sheet contains when the job runs at 12:00. A manual re-run later in the day sees later entries.
- **Re-running a date is safe.** The row is overwritten, and yellows are counted only from earlier days.
- **Off days already typed** in column B (e.g. `WEEK OFF`) are kept.
- **Missing from Hubstaff:** anyone not in that day's Hubstaff report counts as 0 hours. Check the Hubstaff name if that looks wrong.
- **Failures:** if a person's sheet fails, everyone else is still processed. The run is marked failed, and GitHub emails you.
- **Groq free tier:** about 8K tokens a minute and 100 requests a day. The agent waits when asked, so a large team takes 20–40 minutes, and more than ~100 people a day needs the paid plan.
- **Public repo:** run logs are visible to others, so by default they show no names, hours or reasons. The commitment sheets themselves are the record.

## Development
`pip install -e ".[dev]" && pytest`. **Tests** runs on every push to `main`.
