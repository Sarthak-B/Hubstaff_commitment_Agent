# Hubstaff Commitment Agent

Every day at **12:00 PM IST**, GitHub Actions marks each employee's commitment sheet for the previous day:

1. Reads the **Control Panel** spreadsheet (employees, roster/leaves, settings).
2. Signs in to **Hubstaff** in a browser (Playwright, email + password) and reads everyone's tracked time from the team **Time & Activity** report.
3. Has an **LLM on Groq** read each person's **reporting sheet**, whatever its layout: did they report the day, and did they write a reason for low hours?
4. Colours columns B (Working Hours) and C (Reporting Sheet) by the rules in [RULES.md](RULES.md), and writes a line per person to **Run Log**.

```
GitHub Actions (cron 12:00 IST / Run-now menu / Actions tab)
        │
        ▼
 Control Panel ──► Hubstaff (Playwright) ──► Reporting sheets ──► Groq LLM ──► Commitment sheets
 (employees,       login + Time & Activity    (all tabs + notes)     (reason?)    (green/white/
  roster)          report page                                                  yellow/red)
```

Everything runs on GitHub. All credentials and settings live in **GitHub Secrets and Variables**. There is no `.env` file and nothing to install.

## Secrets and variables

Add these under repo **Settings → Secrets and variables → Actions**.

**Secrets**

| Name | What |
|---|---|
| `GOOGLE_SERVICE_ACCOUNT_JSON` | The whole JSON key file of the Google service account |
| `HUBSTAFF_EMAIL` | Hubstaff login email (owner/manager account, 2-step verification off) |
| `HUBSTAFF_PASSWORD` | Hubstaff login password |
| `GROQ_API_KEY` | Groq API key from [console.groq.com/keys](https://console.groq.com/keys) |
| `DASHBOARD_PASSPHRASE` | A long passphrase you make up (12+ characters). It encrypts the dashboard data, and you type it into the dashboard to unlock it. |

**Variables**

| Name | Required | What |
|---|---|---|
| `CONTROL_PANEL_SPREADSHEET_ID` | yes | ID from the Control Panel sheet's URL |
| `TIMEZONE` | no | Default `Asia/Kolkata` |
| `HUBSTAFF_ORG_ID` | no | Found automatically after login |
| `HUBSTAFF_REPORT_URL` | no | Report page to read; `{org_id}` and `{date}` are filled in |
| `HUBSTAFF_TIME_COLUMN` | no | Header of the time column on that page; default `Time` |
| `GROQ_MODEL` | no | Default `openai/gpt-oss-120b` (needs a model with strict JSON output) |
| `REPORT_MAX_CHARS` | no | Most characters of each reporting sheet sent to Groq; default `16000` (fits the free tier) |
| `SHOW_DETAILS_IN_LOGS` | no | `true` shows names, hours and reasons in Actions logs and keeps screenshots. **Only set this if the repo is private.** |

## One-time setup

### 1. Google service account (Sheets access)
1. In [Google Cloud Console](https://console.cloud.google.com/), create a project and enable **Google Sheets API** (**APIs & Services → Library**).
2. Go to **IAM & Admin → Service Accounts → Create**. Open the new account, then **Keys → Add key → JSON**. Paste the whole file into the `GOOGLE_SERVICE_ACCOUNT_JSON` secret, then delete the file.
3. Share the following with the service account's email (`…@….iam.gserviceaccount.com`): every **commitment sheet** as **Editor**, every **reporting sheet** as **Viewer**, and the **Control Panel** as **Editor**.

### 2. Control Panel (the dashboard)
1. Create an empty Google Sheet, share it with the service account, and put its ID in the `CONTROL_PANEL_SPREADSHEET_ID` variable.
2. In the **Actions** tab, run **Set up Control Panel**. It creates these tabs:
   - **Employees**: Name · Department · Type (`Full-time`/`Intern`) · Hubstaff Name (as shown in Hubstaff; empty = same as Name) · Commitment Sheet URL · Commitment Tab (optional; empty = first tab) · Reporting Sheet URL · Active (`Yes`/`No`)
   - **Roster**: From Date · To Date · Department · Employee · Status · Label · Min Hours
     - Leave **Employee** empty to apply a row to the whole department. Put `ALL` in Department for a company holiday.
     - Status: `WEEK OFF`, `LEAVE`, `HOLIDAY`, `SUNDAY`, `OFF` (written in the sheet as an off day), `HALF DAY` (half the minimum), or `WORKING` with **Min Hours** for a special shift.
     - Label: text to write instead of the status, e.g. `Gandhi jayanti holiday`.
     - A person's own row beats a department row, which beats an `ALL` row.
   - **Settings**: minimum hours, yellows before red, how yellows are counted and reset, and colours.
   - **Run Log**: one line per person per run, with the reason found and any errors.
3. Optional **Run now** menu inside the sheet: paste [apps_script/RunNow.gs](apps_script/RunNow.gs) into **Extensions → Apps Script**, and add its two script properties.

### 3. Hubstaff
1. Use an **owner or manager** account, so the report shows everyone. **Turn off 2-step verification** on it. A dedicated automation account is best.
2. In the **Actions** tab, run **Check Hubstaff login** (pick a date). It signs in, opens the report, and prints how many members it read.
   - With `SHOW_DETAILS_IN_LOGS=true` (private repo only), it also prints each name with their time and attaches a screenshot of the page.
3. If it reads nothing or the wrong times, open the report you want in Hubstaff yourself (one day, grouped by member). Copy its URL into the `HUBSTAFF_REPORT_URL` variable, replacing the org number with `{org_id}` and both dates with `{date}`. If the time column isn't called "Time", set `HUBSTAFF_TIME_COLUMN`.
4. Names in the **Hubstaff Name** column must match the names in that report. Anyone missing from the report counts as 0 hours, and Run Log flags them.

### 4. Turn it on
The **Commitment sheets** workflow runs daily at 12:00 IST once this is on `main`. To run it by hand, go to **Actions → Commitment sheets → Run workflow**. You can set a date, department, employee, or *dry run* (decides and logs but writes nothing).

## Dashboard (FlexiFunnels)

[dashboard/dashboard.html](dashboard/dashboard.html) is a self-contained block. Paste the whole file into a FlexiFunnels **HTML element**. It talks to this repo through the GitHub API:

| Tab | What it does |
|---|---|
| **Roster & Leave** | Add leave, week off, holiday, half day or special shift for a person, a department or `ALL`. Remove entries. Runs the **Update roster** workflow, which edits the Control Panel's Roster tab. |
| **Run** | Run the automation now for a date, department or person, optionally as a dry run, and see recent workflow runs. |
| **Team** | Departments and their employees, from the Employees tab. |
| **Run Log** | Every marking with tracked time, colours and reasons, searchable. |

**How it stays private on a public page:**
- The HTML contains **no secrets**.
- Each person unlocks it with their own **GitHub token** and the **dashboard passphrase**. Both are kept only in that browser; tick off *Remember* on shared computers.
- Employee data reaches the page as an **encrypted** file (AES-256) on the `dashboard-data` branch. Without the passphrase, it's unreadable to anyone who finds it in the public repo.
- The **Refresh dashboard data** workflow re-exports it every 2 hours, after each daily run, after every roster change, and when you press **Refresh data**.

**Creating a GitHub token for the dashboard:** GitHub → Settings → Developer settings → **Fine-grained tokens** → Generate new token.
- **Repository access:** only `Hubstaff_commitment_Agent`.
- **Permissions:** **Actions: Read and write**, **Contents: Read-only**.
- Anyone with this token can start runs and change the roster, so give one only to people who should.

## Things to know
- **On-time reporting** is decided by what the reporting sheet contains when the job runs. The scheduled run is at 12:00, so that's correct. A **manual re-run later in the day** sees entries written after 12:00.
- **Re-running a date is safe.** The row is overwritten, and yellows are counted only from earlier days.
- **Off days already typed** in column B (e.g. `WEEK OFF`) are kept even without a roster row.
- **Failures:** if a person's sheet fails, or the Hubstaff login fails, the error goes to **Run Log**. Everyone else is still processed, and the GitHub run is marked failed, so you get an email.
- **Groq:** each run sends each reporting sheet's rows around the target date to Groq. The **free tier** allows about 8K tokens a minute, 10 requests a minute and **100 requests a day**. The agent waits and retries when Groq says to slow down, so a big team can take 20–40 minutes, and more than ~100 people a day needs Groq's paid Developer plan. If a reason sits far from the date in a huge sheet, raise `REPORT_MAX_CHARS` (needs the paid plan).
- **Public repo:** Actions logs and artifacts can be seen by others. By default the workflows print no names, hours or reasons, and keep no screenshots. Full details are always in the Control Panel's Run Log.

## Development
`pip install -e ".[dev]" && pytest`. The **Tests** workflow runs the same thing on every push.
