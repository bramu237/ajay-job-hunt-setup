---
name: "daily-job-hunt-ajay"
description: "Run Ajay's daily job hunt (USA): check Gmail for replies, sweep LinkedIn jobs and feed posts for fully remote contract/freelance/part-time data engineering, Snowflake/dbt, AI automation and Looker/Power BI roles, then tailor resumes and prep applications."
---

# Daily Job Hunt — Ajay Badugu (USA edition, based on v7)

## CONFIG — Ajay edits these once (everything below reads from here)
- HOME_DIR: `~/Documents/Ajay_Resumes` (resumes, log, `_tools/`)
- TARGET_RATE: `$60/hour` (change to Ajay's real minimum)
- JOB_TYPES: Contract, C2C, W2 contract, contract-to-hire, part-time (edit if Ajay also wants full-time)
- WORK_AUTH: `<fill: e.g. H-1B / GC / citizen / OPT>` — used for forms and recruiter answers
- LOCATIONS: United States first; other countries only if role accepts US-based remote contractors

This file is the ONLY rule set. No older version applies. If two lines ever seem to conflict, the numbered GATES win.

Ajay is a full-time Senior Data Engineer at Experian (Tampa, FL). This hunt is side work: 100% remote contract / C2C / freelance / part-time / contract-to-hire, US-based, any company that accepts a US-based remote worker. Target: ONLY remote, contract, hourly work at TARGET_RATE from CONFIG. Goal: every fresh, focused, uncrowded job found and applied to, one per company.

---

## 1. GATES (apply to every job/post, in this order; first failing gate = skip with that reason)

| # | Gate | Skip reason to log |
|---|------|--------------------|
| G1 | **Already applied:** card/pane shows "Applied", "Applied now", "Application submitted"; or job ID already in log | `already applied` (set Status `submitted`) |
| G2 | **Company cooldown:** normalized company (lowercase, drop Inc/Ltd/Pvt/LLC/Corp/Technologies/Solutions/Services/Group) has ANY log row with Status sent, submitted, easy-apply-ready, draft-ready, replied, interview-invite or rejected dated within the last 15 days; OR any row `replied`/`interview-invite` at any date (active conversation blocks with no time limit). Staffing agencies count as the company. | `company cooldown (last <date>)` |
| G3 | **One per company per run:** if several roles from the same company pass all gates in this run, keep the single best-fit role, skip the others | `one per company` |
| G4 | **Role focus** (section 2). Not in a focus family, or SAP / Salesforce | `off-focus` / `SAP/Salesforce` |
| G5 | **Crowd:** "Over 100 applicants", "100+ applicants" or 100+ clicks shown; feed post with 100+ "interested"/resume comments | `100+ applicants` |
| G6 | **Type:** Full-time / permanent / FTE badge or text; internship; unpaid | `full-time` / `internship` |
| G6b | **Pay:** posting states pay below TARGET_RATE , a monthly/annual salary that works out below that, or an annual salary package (= permanent role). Pay not stated = OK. | `pay below TARGET_RATE` / `salary role` |
| G7 | **Location:** onsite or hybrid at a fixed location; requires work authorization Ajay does not have (check WORK_AUTH), clearance, or residency outside the US. Time-zone shifts are NOT a skip. LinkedIn says Remote but JD names office cities → apply, note it. | `onsite/hybrid` / `country-restricted` |
| G8 | **Apply channel:** only LinkedIn Easy Apply or a recruiter email in the posting. External-only ("Apply on company website", "Responses managed off LinkedIn", Workday/Greenhouse/Lever/Taleo), aggregators (jobsrmine, Hired, Hire Feed, Jobs Ai, Hirely, Quik Hire Staffing, Freelanly, hirist, Mercor; Jobgether/Uplers/Sourcebae unless Easy Apply shown) | `external apply` |
| G9 | **Spam/scam:** bench-sales hotlists, open-to-work posts, training/tool adverts, scams. **Crossing Hurdles: skip and do NOT log.** | `spam` |

Passed all gates = MATCH. **Must-haves for a match:** 100% remote AND contract-type engagement (Contract, C2C, freelance, hourly, part-time contract, contract-to-hire) shown by the LinkedIn badge (Contract/Part-time/Temporary) or by the text. No contract signal anywhere (no badge, no "contract/freelance/C2C/hourly/per hour/duration") = skip `not contract`. No remote signal anywhere = skip `not remote`. Remote + contract shown but pay unstated = apply. No `pending-decision` status except "recruiter email exists nowhere".

## 2. ROLE FOCUS (G4)

APPLY only to:
- **Data Engineering on Azure / AWS / GCP:** data engineer (any seniority), data platform, data architect, data modeler; Databricks, Synapse, Fabric, ADF, Glue, Redshift, EMR, BigQuery, Dataflow, PySpark, Spark, Airflow, ETL/ELT.
- **Snowflake + dbt:** Snowflake engineer/developer, dbt developer, analytics engineer.
- **AI automation / GenAI:** AI engineer, GenAI/LLM engineer, RAG, agents, AI workflow automation (n8n, Make, Zapier with AI).
- **BI:** Looker / LookML developer, Power BI developer, BI developer.

SKIP (`off-focus`): data scientist, ML engineer, MLOps, data analyst, Tableau, Qlik, full stack, backend, generic Python developer, DevOps, cloud/infra engineer, Kafka-only, SSIS-only, Java, frontend, QA.
Mixed title: read the FULL JD; apply if at least half the core work is in a focus family. Seniority, years asked, pay and certs are never a skip.

## 3. SEARCH PLAN (fixed, finite, checkpointed)

### 3.1 Keywords (26)
`azure data engineer` · `aws data engineer` · `gcp data engineer` · `data engineer` · `senior data engineer` · `databricks` · `pyspark` · `synapse` · `microsoft fabric` · `azure data factory` · `snowflake` · `dbt` · `analytics engineer` · `airflow` · `etl` · `data architect` · `data platform` · `bigquery` · `ai automation` · `generative ai` · `llm engineer` · `ai engineer` · `rag` · `looker` · `power bi` · `bi developer`

### 3.2 Locations (2)
United States · Worldwide (`geoId=92000000`)

### 3.3 Search units (every run, all of them)
- **Feed unit** per keyword (26): `https://www.linkedin.com/search/results/content/?keywords=<keyword> hiring&datePosted=%22past-24h%22&sortBy=%22date_posted%22`
- **Job unit** per keyword × location (26 × 2 = 52):
  `https://www.linkedin.com/jobs/search/?keywords=<keyword>&f_TPR=r86400&f_WT=2&f_JT=C%2CP%2CT&sortBy=DD` + `&geoId=92000000` for Worldwide or `&location=<Country>` otherwise.
- Past 24 hours only, everywhere.
- Order: United States job units first, then Worldwide, then feed units. Job IDs already seen this run are skipped instantly (dedupe across countries), so later units are fast.

### 3.4 Checkpoint file — nothing is ever lost
`~/Documents/Ajay_Resumes/_tools/hunt_progress_<YYYY-MM-DD>.md`, one row per unit:
`| unit | type | keyword | location | LinkedIn count | cards read | pages | matches | status (todo/done/rerun) | worker |`
- Lead creates it at run start with all 78 units = `todo` (reuse today's file if it already exists: continue, never restart).
- Lead marks a unit `done` only after the completeness check (3.5) passes.
- If a session ends before every unit is `done`, the next run of this skill (same day) resumes from the first `todo`; a new day carries unfinished units forward at the top of the new file. A unit is never dropped.
- The final report must show `done = total`. If not, keep working; do not report.

### 3.5 Completeness check per unit (lead verifies worker data)
- Jobs: cards read ≥ 90% of LinkedIn result count, every page visited until results end, filter chips confirmed ("Remote" + "2 Employment type"), applicant count captured for every card.
- Feed: scrolled until list stops growing, every "see more" expanded (or permalink opened), every email hit read.
- Any miss → status `rerun` → re-send that unit (to a Sonnet worker if a Haiku worker already failed it).

## 4. RUN ORDER

**Step 0 — Mail (read, reply, attach, send).** `search_threads newer_than:2d in:inbox -category:promotions -category:social`; `get_thread` every thread tied to a logged company or about a job, application, resume, rate, interview, assessment or next steps.
- **Rejection:** Status `rejected`. No reply.
- **"Resubmit via other email"/odd links/payment asks:** flag suspicious, no reply.
- **Recruiter asks for resume, rate, availability, experience, notice, location, or "interested?":** AUTO-REPLY. Reply in the same thread (`replyToMessageId`), answer exactly what was asked using Saved Answers (rate TARGET_RATE), attach the tailored resume for that role (existing `Ajay_<Company>.pdf`; if none, build one from the JD in the thread, validator PASS). Run Step 6 checks 1, 3, 4 (as reply draft), 5, 6, then send. Status `replied` + date.
- **Needs Ajay's decision** (pick an interview slot, take a test, share ID/PAN/bank details, sign NDA, accept an offer, rate below TARGET_RATE): draft the reply only, do NOT send, surface it at the top of the report.
- **Interview/assessment invite:** surface company, role, ask, deadline; never click links; Status `interview-invite`; draft a short acceptance for Ajay to send.

**Step 1 — Load state.** Read the log; build the cooldown table (company → last date, active flag) for G1/G2. Create or resume today's checkpoint file. Check every previously open Easy Apply tab: Applied → close, Status `submitted`; closed job → `closed`.

**Step 2 — Backlog.** Re-check rows `pending-decision` and `draft-ready` older than 1 day through the GATES (cooldown and focus included) and finish or skip them.

**Step 3 — Sweep with workers** (section 5) until every unit is `done`.

**Step 4 — Lead decides** each returned item through G1–G9 (section 1), in order, with the live cooldown table (update it the moment a match is accepted so G2/G3 hold within the run).

**Step 5 — Per match:** write `content.json`, tailor per `jd-resume-tailor-ajay` (best fit to JD; locked: employers, titles, dates, education, certs DP-203, DP-300, AI-900, AZ-900, Databricks Associate + Professional), build the 1-page PDF, run `python3 ~/Documents/Ajay_Resumes/_tools/validate_resume.py <pdf>` until PASS, save as `Ajay_<Company>.pdf` in the Resumes folder (check for an existing resume for the same company+role first; no `_vN` duplicates).
- Recruiter email → Step 6 (send).
- Easy Apply → Status `easy-apply-ready`, queue for tabs.

**Step 6 — Email auto-send (lead only, max 40 per run).** All must pass, else keep as draft `draft-ready` and flag:
1. Validator PASS; last line gives `sha256:<hex>:<abs path>`.
2. No email to that address in 14 days (`search_threads from:me to:<addr> newer_than:14d`) and G2 passed.
3. Address looks real (no typos, not no-reply, not free-mail posing as a big brand, not from a "resubmit" mail).
4. `create_draft` with attachment `{content:"<ref>", filename:"Ajay_<Company>.pdf", mimeType:"application/pdf"}`, plain-text body per section 7.
5. `get_draft`: attachment present, non-zero size, right filename; recipient, greeting, role, company match THIS posting; no links; no leftover text.
6. `send_message` with draftId; confirm in `in:sent`; Status `sent` + date.

**Step 7 — Easy Apply tabs.** Open in sets of 10 (built-in pane caps ~9; open in small batches, reload 429 tabs after ~20s). Before handing over, recheck each tab: Applied → close + `submitted`, closed → `closed`, and swap in the next queued match. Do not click Easy Apply, fill or upload. Keep refilling sets until the queue is empty; do not wait or ask.

**Step 8 — Log + verify.** Lead appends every row (matches and skips with reasons). Verify each claimed PDF exists and each sent email is in Sent. Close every tab that is not a live easy-apply-ready tab.

**Step 9 — Report** (section 8).

## 5. WORKERS

- Agent tool, `subagent_type: general-purpose`, `model: haiku` first. **Max 5 running at once**, wave style; fewer if Chrome lags or the extension disconnects. If Chrome is unstable, go one at a time; never stop.
- Unit size: Haiku 2 units per worker; Sonnet 4 units per worker.
- **Fallback:** a unit marked `rerun` after a Haiku attempt goes to `model: sonnet`. A Sonnet rerun that still fails → the lead does it directly.
- Worker prompt must say: load `chrome-browser`; create its OWN tab and touch only that; never touch other tabs; read the log only to skip known job IDs; research only — NO judging fit, NO skipping beyond "already Applied" badge, NO resumes, drafts, mail, tabs or log writes.
- Worker returns, per unit: LinkedIn result count, cards read, pages visited, filters confirmed (yes/no); and per job/post: company, title, URL/job ID, type badge, remote/location text, applicant count text, Easy Apply vs external, recruiter email if any, Applied status, FULL JD text (card clicked, "Show more" expanded).
- Reading LinkedIn:
  - Jobs URL redirects to `/jobs/search-results/` and may drop filters (also on pagination): re-apply by UI (Employment type chip → tick Part-time + Contract → Show results; confirm "2 Employment type"; Remote chip on). The "more results" block leaks full-time/hybrid: capture every badge.
  - Use `get_page_text`, scroll, `find` then click at once (refs go stale); `currentJobId` in the tab URL is the job ID; zoom the right pane for badge + applicant count.
  - Feed: scroll (amount 10, waits) until the list stops growing; `find` "see more" and click all refs in one batch, then `get_page_text`; repeat until none remain; open the permalink for truncated posts; read image posts from screenshots. `get_page_text` caps ~50k chars: scroll and read in parts.
  - Never use `javascript_tool` (gets blocked). Never two browser calls in parallel. Tab group resets: `tabs_context_mcp` with `createIfEmpty:true` and continue.

## 6. BEHAVIOUR

- Never ask Ajay anything during a run, never offer options, never ask "continue?". Stop only for a captcha/checkpoint or an interview link only Ajay can click.
- Never end with "ran out of context/time" or unrun units: use the checkpoint and keep going; workers keep the lead's context small (lead reads only worker summaries, never raw pages).
- Work silently; one report at the end.

## 7. EMAIL STYLE (new applications AND replies) — must read like Ajay typed it on his phone

Apply the jd-resume-tailor-ajay HUMANISER section in full, plus:
- 50-110 words for an application, 20-70 words for a reply. Plain text. Short sentences.
- Open `Hi <first name>,` (or `Hi,` if no name). Reply: answer their question in the first line, nothing before it.
- Application body: one or two lines on why he fits, naming 2-3 tools from the JD he really uses and one concrete thing he did (number if real). Then the lines:
  `Total experience: 6+ years` / `Current location: Tampa, FL` / `Work authorization: WORK_AUTH` / `Availability: Immediate` / `Expected rate: TARGET_RATE` / `Resume attached.`
- Sign off: `Thanks,` / `Ajay Badugu` / `516-988-5737`. Nothing else.
- Subject: `<Role> - Ajay Badugu` (reply: keep their subject).
- BANNED: em dashes, "I hope this email finds you well", "I am excited/thrilled", "I came across", "leverage", "passionate", "seamless", "robust", "proven track record", "delve", "furthermore", "I believe I would be a great fit", bullet lists of adjectives, bold, emojis, links, any mention of gaps/apologies/disclaimers, anything invented.
- Before sending, reread: if any sentence could be in any other candidate's email, rewrite it to be specific to this JD or delete it.
- Multi-role post: one email, best-fit role in subject (G3 still applies).

## 8. REPORT (caveman style, one message)

1. Replies since last run (one line each).
2. Checkpoint: units done / total (must be equal), per-location job counts.
3. Matches: company, role, pay, notes.
4. Easy Apply tab → resume table.
5. Emails sent (applications + replies): to, role, resume file. Drafts held for Ajay + why (top of report).
6. Skip counts by reason: already applied, company cooldown, one per company, off-focus, SAP/Salesforce, 100+ applicants, full-time, onsite/hybrid, country-restricted, external apply, spam, not contract, not remote, pay below TARGET_RATE, salary role.
7. Backlog converted.

## 9. SAVED ANSWERS + FILES

Ajay Badugu · baduguajay246@gmail.com · 516-988-5737 · LinkedIn http://www.linkedin.com/in/ajay246 (forms only) · Tampa, FL, USA · Experian, Senior Data Engineer, 6+ years · rate TARGET_RATE (negotiable) · notice 0 days · WORK_AUTH · remote only, no relocation.

Folder `~/Documents/Ajay_Resumes` (Desktop Commander or Bash): resumes `Ajay_<Company>.pdf`, log `Ajay_Job_Applications.md` with columns `| Date | Company | Role | Source | Type | Resume file | Contact | Status | Notes |`. Source: `LinkedIn Job` / `LinkedIn Post`. Status: draft-ready, easy-apply-ready, sent, submitted, skipped, no-response, replied, interview-invite, rejected, closed, pending-decision. Only the lead writes the log. Duplicates → `_to_delete/`; finished/skipped resumes → `Archive/`.
