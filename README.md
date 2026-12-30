# Hubstaff Commitment Agent

Every morning the agent emails a **reminder at 10:15 AM IST** to anyone whose reporting sheet doesn't have yesterday's entry yet. At **11:15 AM IST** it reads each employee's **Hubstaff** hours and **reporting sheet**, then updates their **commitment sheet** for the previous day, so every sheet is done before 12:00.

```
 Dashboard (FlexiFunnels)          GitHub Actions: reminders 10:15, marking 11:15 IST
 employees + roster/leave  ──►  1. Hubstaff API (token) ─────────── hours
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
| `HUBSTAFF_API_TOKEN` | Hubstaff organization API token, assigned to an owner or manager (see Setup) |
| `GROQ_API_KEY` | From [console.groq.com/keys](https://console.groq.com/keys) |
| `REMINDER_APP_PASSWORD` | Gmail **app password** of the reminder sender (`REMINDER_FROM`, default hr@flexifunnels.com) |
| `ROSTER_IMPORT_PRIVATE_KEY` | Already set. Decrypts roster imports; its public half is in the dashboard HTML (see Roster import) |

**Variables:** `EMPLOYEES` and `ROSTER` are **created and edited by the dashboard**; don't edit them by hand. Everything else is optional:

| Name | Default | What |
|---|---|---|
| `TIMEZONE` | `Asia/Kolkata` | |
| `REMIND_TIME` / `RUN_TIME` | `10:15` / `11:15` | Reminder emails / marking. `RUN_TIME` is the real reporting deadline |
| `LATE_NIGHT_UNTIL` | `06:00` | Work from midnight until this time is added to the day before when that day is short (see RULES.md) |
| `REMINDER_FROM` | `hr@flexifunnels.com` | Sender of the reminder emails |
| `FULL_TIME_MIN` / `INTERN_MIN` | `7:20` / `6:00` | Minimum hours |
| `MAX_YELLOWS` | `2` | Yellows before every violation turns red |
| `ESCALATION_SCOPE` | `shared` | `shared`: hours and reporting yellows count together. `separate`: counted apart |
| `ESCALATION_RESET` | `monthly` | `monthly`: count restarts each month. `never`: the whole sheet counts |
| `NOTE_ON_GREEN` | `no` | `yes`: copy remarks as a note even on green days |
| `GROQ_MODEL` | `openai/gpt-oss-120b` | Reads reporting sheets and roster sheets |
| `GROQ_VISION_MODEL` | `qwen/qwen3.8-27b` | Reads roster photos |
| `REPORT_MAX_CHARS` | `16000` | Characters of each reporting sheet sent to Groq |
| `HUBSTAFF_ORG_ID` | auto | Only if the token sees more than one organization |
| `SHOW_DETAILS_IN_LOGS` | off | `true` lists names, hours and reasons on each run's summary page. **Private repo only.** |

## Setup

1. **Google service account** (lets the agent open the sheets):
   - In [Google Cloud Console](https://console.cloud.google.com/), create a project and enable **Google Sheets API**.
   - Go to **IAM & Admin → Service Accounts → Create**, then **Keys → Add key → JSON**. Paste the whole file into the `GOOGLE_SERVICE_ACCOUNT_JSON` secret.
   - Share each person's **commitment sheet as Editor** and **reporting sheet as Viewer** with the service account email (`client_email` in the JSON).
2. **Hubstaff:** in Hubstaff go to **Settings → Organization → API tokens**, create a token **assigned to an owner or manager** (a token sees only what its member can see) with expiry **Never**, and put it in the `HUBSTAFF_API_TOKEN` secret. Then, in the **Actions** tab, run **Check Hubstaff login** to confirm it reads the team's hours.
3. **Groq:** add `GROQ_API_KEY`.
4. **Dashboard:**
   - Paste the two lines of [dashboard/dashboard.html](dashboard/dashboard.html) into a FlexiFunnels **HTML element**. (The full code is in
     `dashboard/source.html`; don't paste that: FlexiFunnels rewrites long inline scripts and breaks them.) The page then loads the dashboard from this repo through jsDelivr,
     so later changes appear by themselves within a minute or two.
   - Unlock it once with a GitHub token (below), then in **Settings** turn on **Access on every device** with a dashboard password.
     From then on, any device only needs that password.
   - Add your employees, with name, department, full-time or intern, Hubstaff name, commitment sheet link and reporting sheet link.
5. **Reminders:** sign in to the sender account (hr@flexifunnels.com), turn on 2-Step Verification, create an **app password** (Google Account → Security → App passwords) and put it in the `REMINDER_APP_PASSWORD` secret. Emails are taken from Hubstaff, matched by each employee's **Hubstaff name**. Run **Send reminders** (dry run) in the Actions tab to see how many would be sent and how many have no matching Hubstaff email.
6. **Done.** The **Commitment sheets** workflow sends reminders at 10:15 and marks the sheets at 11:15 IST every day. From the dashboard's **Run** tab you can also run it for any date, department or person, or as a dry run.

### Dashboard token
Go to GitHub → Settings → Developer settings → **Fine-grained tokens** → Generate new token:
- **Repository access:** only `Hubstaff_commitment_Agent`.
- **Permissions:** **Actions: Read and write**, **Variables: Read and write**, **Contents: Read and write** (Contents is used only for roster imports).

With password access on, the token is stored in `dashboard/access.json`, encrypted with the dashboard password (PBKDF2-SHA256, 600,000 rounds + AES-GCM). The repo is public, so use a long password; change it or turn access off in Settings. Without it, the token is kept only in the browser that uses it. The HTML contains no secrets. Anyone with such a token can edit employees and the roster and start runs, so give one only to people who should.

### Roster & leave
In the dashboard, add leave, week off, holiday, half day, or a special shift (`WORKING` with minimum hours) for a person, a department or `ALL`, over a date range. A person's own entry beats a department entry, which beats `ALL`. Add entries **before 11:15 AM** so that day's run uses them.

### Roster import (Google Sheet link or photo)
On **Roster & Leave**, choose **Google Sheet** or **Photo**. The **Import roster** workflow reads it with Groq (any layout; codes like WO, L, H, HD), matches names to your employees, and sends back proposed entries. You review them and save the ones you keep. Names that aren't employees are listed and skipped.
- A roster sheet must be shared with the service account email as **Viewer**.
- Because the repo is public, the request, the photo and the result are encrypted: the dashboard makes a key per import and wraps it with the public key in the HTML. Only the workflow (with `ROSTER_IMPORT_PRIVATE_KEY`) and your browser can read them. Files pass through the `roster-imports` branch and are deleted after use.
- To replace the key pair: generate an RSA key (`openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:3072`), put the private PEM in the secret, and the public key (base64 SPKI) in `IMPORT_PUBKEY` in the dashboard HTML.

## Extra hours (Aditya Bahuguna)
The **Extra hours** workflow writes one person's extra Hubstaff hours into the Notes column of their reporting sheet's **Daily Reporting** tab, as `Extra 2.25 hours (Hubstaff 9:37 tracked, worked till 1:40 AM)`. Its HR Calc / HR Overview tabs read that line.
- A day's hours: Hubstaff time that day, with work from midnight to 6:00 AM counted for the night before.
- Extra: hours above `EXTRA_MIN` (7:20); every hour on a week off or holiday (from the row's notes or tasks). Half days are treated like normal days. Rounded to 0.25 h; nothing under 0.25 h.
- Runs at about 07:15, 12:15 and 19:15 IST and redoes the last 4 days each time. Re-running replaces its own line and keeps everything else in the cell. Run it by hand with a date range to backfill.
- Variables: `EXTRA_SHEET_URL`, `EXTRA_HUBSTAFF_NAME`, `EXTRA_MIN`. The sheet must be shared with the service account as Editor.

## Things to know
- **On-time reporting** is judged by what the reporting sheet contains when marking starts at 11:15. A manual re-run later in the day sees later entries.
- **Reminders** go only to people with a reporting and commitment link, not on an off day, whose reporting sheet doesn't mention yesterday's date anywhere yet.
- **Start times:** GitHub often starts scheduled runs hours late, so the workflow is scheduled several times between 05:20 and 10:10 IST. The first one waits until the exact times; the others see it and stop. The Mac's launch agent starts one at 10:00 as a backup. A manual run from the dashboard always runs right away and sends no reminders.
- **Re-running a date is safe.** The row is overwritten, and yellows are counted only from earlier days.
- **Off days already typed** in column B (e.g. `WEEK OFF`) are kept.
- **Missing from Hubstaff:** anyone with no tracked time that day counts as 0 hours. Check the Hubstaff name (exactly as in Hubstaff, case and spacing ignored) if that looks wrong.
- **Failures:** if a person's sheet fails, everyone else is still processed. The run is marked failed, and GitHub emails you.
- **Groq free tier:** about 8K tokens a minute and 100 requests a day. The agent waits when asked, so a large team takes 20–40 minutes, and more than ~100 people a day needs the paid plan.
- **Public repo:** run logs are visible to others, so by default they show no names, hours or reasons. The commitment sheets themselves are the record.

## Development
Edit `dashboard/source.html`, then run `python scripts/build_dashboard.py` to regenerate `dashboard/main.js` (a test fails if you forget).

`pip install -e ".[dev]" && pytest`. **Tests** runs on every push to `main`.
