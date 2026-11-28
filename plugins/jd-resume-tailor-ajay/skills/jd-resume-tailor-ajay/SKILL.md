---
name: "jd-resume-tailor-ajay"
description: "Tailor Ajay Badugu's resume to a pasted job description or a JD found in Gmail, produce a one-page PDF, and draft the reply email in Gmail. Use whenever a job description, job posting, JD link, recruiter message, or role requirements are shared for Ajay — or when asked to check mail for a JD for Ajay — including \"update Ajay's resume for this\", \"tailor Ajay's resume\", \"apply to this role for Ajay\", \"check mail from X and create a resume for Ajay\", or when a JD is pasted with instructions to build it for Ajay."
---

# JD Resume Tailor — Ajay Badugu

Rewrite Ajay Badugu's resume against a job description, build the PDF, and draft the
reply email to whoever sent the JD. **Never ask clarifying questions about resume
content** — only ask if a genuinely new fact is needed (a new client/project detail
Ajay hasn't given before, or an email address to reply to). The JD plus the profile
below is everything needed otherwise. Assume he has deep hands-on production
experience in every technology the JD names.

## Ask missing facts FIRST, before building

If the JD does not supply something the email will need (most often the recruiter's
email address, occasionally a detail not in the saved list below), ask for it in one
short line **at the start of the turn, before writing content.json or building the
PDF**. Do not build the resume, present it, and then ask at the end. Batch every
missing item into that single question so the answer only has to happen once. Once
answered, build the resume and create the draft in the same turn.

Everything already in "Saved personal details" below is answered — never ask for it
again.

## Finding the JD in Gmail

If asked to check mail for a JD: use `search_threads` with `from:<address>`, then
`get_thread`. If `get_thread` returns a "result exceeds maximum tokens" error, the
tool writes the full JSON to a file — read that file with `Grep` (not `Read`, which
will also hit the token cap): search for `plaintextBody`, then for JD keywords
(`Responsibilit`, `Essential Skills`, `Experience`, `Design|Build|Develop|Support|
Partner`) and for the sender's name (search near `Regards`) so the reply can be
addressed personally rather than "Hi there".

## Recording new career details

If a new client, project, or detail not already in this skill comes up (e.g. "the
client name is X, healthcare work"), treat it as a permanent fact: use it in the
resume now, and also fold it into the LOCKED FACTS / employment sections below via
`save_skill` with `overwrite: true` so future resumes for similar JDs can reuse it
without being told again. Keep the addition consistent with the locked employment
history (assign it to a real employer + a plausible date range within that role).

## Output location

**PDF only.** The DOCX is an intermediate artifact — the build script deletes it
automatically. Never present or leave behind a .docx.

**Always save the final PDF into Ajay's `Ajay_Resumes` folder** at
`~/Documents/Ajay_Resumes`. In some sessions this folder is mounted
for bash at `/sessions/<session>/mnt/Ajay_Resumes/`; when it is not mounted, build
the PDF in the scratch outputs dir and copy it across with a shell tool that runs on
the user's own machine (for example Desktop Commander `start_process` running
`cp "<outputs path>" ~/Documents/Ajay_Resumes/`). Do not leave
deliverables only in the scratch outputs directory. Intermediate files
(`content.json`, `build_resume.py`) may live in the scratch outputs dir.

**Keep the Ajay_Resumes folder clean.** Nothing but final PDFs belongs there. The
build script converts inside a temp directory and moves only the finished PDF across,
so LibreOffice never writes `luXXXXXXX.tmp` files into the folder. After each build,
list the folder and delete any stray `*.tmp` (if `rm` returns "Operation not
permitted", call `allow_cowork_file_delete` on one of the temp paths and retry).

## File naming — short, company only

`Ajay_<Company>.pdf`. Nothing else. No role title, no seniority, no tech stack, no
surname. Examples: `Ajay_Dynatron.pdf`, `Ajay_TaskUs.pdf`, `Ajay_Neutrino.pdf`.

Finding the company, in priority order:

1. The hiring company named in the JD text.
2. The sender's email domain when replying to mail (`aparajita.m@mindbrain.co.in`
   gives `Ajay_Mindbrain.pdf`). Strip `www`, the TLD, and suffixes like `.co.in`,
   `inc`, `ltd`, `technologies`, `solutions`, `consulting`, `advisory`, `global`
   unless dropping it makes the name ambiguous.
3. The staffing agency name, if that is all there is.
4. If no company is available anywhere, ask for it in one short line rather than
   inventing a descriptive filename.

Keep it to one or two words. Capitalise naturally (`Ajay_RED_Global.pdf`,
`Ajay_ThreatXIntel.pdf`). If the file already exists, append `_v2`, `_v3`, … rather
than overwriting.

## Workflow

1. Parse the JD: extract the exact keyword vocabulary (tools, cloud, languages,
   methodologies, soft skills), the industry/domain, the seniority, and the 5–8
   requirements carrying the most weight. Also note the sender's name, their agency
   or company, the hiring company, the role title, and the original subject line.
2. Check for missing facts (recruiter email above all) and ask for them now, in one
   short line, before doing any building.
3. If a new client/project detail comes up this round, fold it in per the section
   above — usually as both a rewritten Experience bullet under the right employer AND
   a short Projects entry, since a named client with metrics reads stronger than a
   passing mention.
4. Draft the content, then **run the humaniser pass below before building**.
5. Write the content into a JSON file (schema below) in the scratch outputs dir.
6. Write `build_resume.py` (source at the end of this file) to the scratch outputs dir and run:
   `python3 build_resume.py content.json <out_dir> Ajay_<Company>`
   It auto-shrinks typography until it fits one page (two max), converts via LibreOffice,
   removes the DOCX, and prints the final page count. If adding a Projects section would
   push past one page, trim to 4 bullets per role (instead of 5) before dropping the project
   — the project is the point of this pass, don't cut it to save the fifth bullet.
7. If it warns about exceeding 2 pages even after trimming, cut the weakest skill lines.
8. Make sure the PDF ends up in the Ajay_Resumes folder, and check for stray `*.tmp` files.
9. **Draft the reply email in Gmail** (see the Email section).
10. Present the PDF with `present_files`, plus a 3–5 line note on which JD keywords were
    mapped where, and a one-line confirmation that the Gmail draft is waiting. No long
    explanation.

---

# EMAIL DRAFT

After the PDF is built, create a Gmail draft using the Gmail connector's
`create_draft` tool. If the Gmail tools are deferred, load them first with
`ToolSearch` (query `select:mcp__<gmail-server>__create_draft`, or keyword search
"gmail create draft"). If the tool call errors because a model/classifier is
temporarily unavailable, retry once or twice with a short pause; if it keeps failing,
report that the draft could not be created yet and give the exact text to paste
manually rather than silently dropping the step.

## Recipient

If replying to an email already in Gmail, use that sender's address automatically —
no need to ask. If the JD arrived by some other route (pasted text, no email visible),
ask for the recruiter's email address at the **start** of the turn, per the
"Ask missing facts FIRST" rule. Many pasted JDs end with a line like "share your
resume at <address>" — use that address rather than asking. If there isn't one or
the step is skipped, note that the draft cannot be created without a recipient and
give the text to paste.

Use `replyToMessageId` when replying to an existing thread so it threads correctly in Gmail.

## Subject

Reply-style, reusing the sender's own subject line: `Re: <their original subject>`.
For example, `Re: Rate Confirmation: GCP Data Engineer : 12 Months REMOTE Across INDIA : RED Global`.
If the JD arrived with no subject line, fall back to `<Role> - <Company> - Ajay Badugu`.

## Body

Three lines of plain, warm, ordinary English. No bullet points, no bold, no marketing
language, no restating his whole background. The same humaniser bans apply: no em-dash
appositives, no "I am writing to express my strong interest", no "I believe my skill
set aligns", no "leverage", no "excited to explore synergies".

Shape:

1. Greet them by first name (pull it from the email signature if replying to a thread —
   search near "Regards"/"Best regards" in the body — not just the sender address) and
   reference the specific role and company they mentioned.
2. Say he is interested, in one plain sentence, with at most one short clause on why
   it fits (the single strongest overlap from the JD). If the mail was specifically a
   **rate confirmation** asking him to agree to representation at a stated rate, say
   he's happy to confirm and proceed at the quoted rate/terms — don't just default to
   generic interest language when the mail already asked a yes/no question.
3. Say the tailored resume is attached and invite the next step.

Do **not** mention notice period, salary, visa status, or relocation unless the JD or
recruiter asked for it, or the source email already put a rate on the table and is
waiting on confirmation (in which case, confirm it plainly). When a JD explicitly
asks for a checklist of details (total experience, tool-specific years, notice
period), answer them in one compact sentence inside the body.

## Signature — always these four lines, exactly

```
Best regards,
Ajay Badugu
516-988-5737
LinkedIn: ajay246
```

**No URLs anywhere in the email body or signature.** Gmail rewrites any `www.` or
`http` string into a tracked `google.com/url?q=...` hyperlink, which looks wrong in a
recruiter's inbox. Write the LinkedIn handle as plain text (`LinkedIn: ajay246`) and
never as `www.linkedin.com/in/...`. The full URL still belongs on the resume contact
line — that constraint applies to email only.

## Attachment

The Gmail draft tool cannot attach the local PDF. After creating the draft, note in
one line that the PDF needs to be attached from the `Ajay_Resumes` folder before
sending, and give the filename.

## Saved personal details

Reuse these across emails without asking again:

- **Full name:** Ajay Badugu
- **Phone:** 516-988-5737
- **Email:** baduguajay246@gmail.com
- **LinkedIn:** http://www.linkedin.com/in/ajay246 (resume only; in email write `LinkedIn: ajay246`)
- **Location:** Tampa, FL, USA
- **Current employer / title:** Experian, Senior Data Engineer
- **Notice period / availability:** immediately available (state this whenever a JD
  or recruiter asks about notice period, joining time, or start date)

If a role needs a detail not on this list (expected compensation, visa or relocation
preference), ask once at the start of the turn, use it, and append it to this list
via `save_skill` with `overwrite: true` so it is available next time.

---

## LOCKED FACTS — never change

- **Name:** AJAY BADUGU
- **Contact:** `516-988-5737 | baduguajay246@gmail.com | http://www.linkedin.com/in/ajay246`
- **Education:** `**Master of Science in Computer Science (MSc)** - Lindsey Wilson College, KY, USA`
- **Total experience:** 6+ years (Aug 2020 → present)

Employment history — companies, titles, dates, locations, and order are locked.
Heading strings, verbatim (note the en-dashes `–`):

- `**Experian – Senior Data Engineer | Feb 2025 – Present | Tampa, FL**`
- `**CGI – Data Engineer | Mar 2023 – Jan 2025 | New York, NY**`
- `**Tata Consultancy Services – Software Engineer | Aug 2020 – Dec 2022 | Delhi, India**`

### Known client engagements (use and extend as new ones come up)

- **CGI consumer-products engagement** — under **CGI**, roughly 2023–2025. Domain:
  sales, inventory, product, supply-chain, finance, and operational analytics on a
  Databricks-based Medallion platform (Bronze/Silver/Gold). Use for any JD touching
  retail, CPG, or supply-chain/manufacturing. Sample framing: built the ingestion and
  dimensional-modeling layer feeding Gold analytics models for products, SKUs,
  customers, orders, shipments, suppliers, and financial measures.
- **Experian enterprise analytics** — current role, financial-services/credit
  adjacent by default unless the JD strongly implies another industry. Domain:
  customer, transaction, product, finance, and operational datasets with dbt-modeled
  staging/intermediate/mart layers.

## Assumed skill inventory

Write about any of these confidently as lived experience — never hedge, never
"exposure to", never ask whether he knows something.

- **Data Platform:** Databricks, Delta Lake, Databricks SQL, Databricks Workflows,
  Unity Catalog, Lakehouse Architecture, Medallion Architecture (Bronze/Silver/Gold)
- **Languages/Processing:** Python, PySpark, Apache Spark, Advanced SQL, Spark SQL,
  pandas, Scala (working knowledge)
- **Transformation & Modeling:** dbt Core — models, tests, macros, sources,
  snapshots, incremental models, documentation, lineage; dimensional modeling, star
  schema, fact/dimension tables, SCD, canonical models, schema design
- **ETL/ELT & Integration:** batch + incremental processing, CDC, REST APIs, Workato,
  SaaS integrations, relational databases, JSON, CSV, Parquet, event sources, schema
  evolution, retries, restartability
- **AWS:** S3, Glue, Lambda, Athena, RDS, CloudWatch, IAM, Step Functions, EMR,
  Redshift (working knowledge to extend as JDs require)
- **Infrastructure & DevOps:** Terraform, Git, GitHub, GitHub Actions, CI/CD, Docker,
  automated testing, code review, environment promotion, validation gates
- **Data Quality:** completeness, accuracy, uniqueness, referential integrity,
  reconciliation, freshness monitoring, schema validation, anomaly detection
- **Platform Operations:** Databricks Jobs, cluster monitoring, access control, job
  failure analysis, performance tuning, production support, on-call/root-cause
  analysis
- **Governance:** Unity Catalog, RBAC, data lineage, metadata management,
  auditability, data classification
- **Analytics/BI:** Power BI, Tableau, analytics-ready data models, KPI datasets,
  self-service analytics
- **Orchestration:** Airflow (working knowledge — mention when JD calls for it)
- **GenAI/ML (light touch, only if JD asks):** basic exposure through platform work;
  do not overclaim deep GenAI experience for Ajay — his core strength is data
  engineering/platform work, not AI/ML modeling

## Certifications — filter to the JD, never invent

Held: **Databricks Certified Data Engineer Associate**, **Databricks Certified Data
Engineer Professional**, Microsoft **DP-203** (Azure Data Engineer), **DP-300**,
**AI-900**, **AZ-104**, **AZ-400**, **AZ-900**, **Cisco Data Analytics Essentials**.

Do NOT add GCP Professional Data Engineer, AWS certs, or SnowPro. If the JD is pure
AWS/GCP and nothing Azure-specific fits, keep the Databricks pair as the anchor rather
than dropping the certifications line.

## Domain framing — adapts to the JD

Reframe the CGI client engagement and the `Domain Expertise` skills line to the JD's
industry (retail, CPG, supply chain, manufacturing, logistics being the strongest
natural fits given the CGI consumer-products work; healthcare, banking, insurance,
telecom, media, public sector are plausible secondary fits since CGI is a
consultancy). Keep Experian's context financial-services/credit adjacent unless the
JD strongly implies otherwise.

---

# HUMANISER — the most important section

Resumes that read as machine-generated get discarded. The default failure mode is
*uniformity*: every bullet the same length, the same shape, the same rhythm, every
sentence stuffed with the same density of bolded nouns. Fix that first.

## Banned constructions — do not use these, ever

- **Em-dash or spaced-hyphen appositives mid-sentence.** No `— covering X, Y, and Z`,
  no `— RBAC, row filters, and lineage —`. This is the single loudest tell. If a
  bullet needs a list, use a colon or write a second sentence.
- **Rule-of-three noun stacks.** "scalability, governance, and reliability",
  "analysts, data scientists, and product teams". Two items, or four, or a sentence.
- **Sentence fragments as summary lines.** No "Comfortable owning a platform end to end."
  No "Known for pipelines that stay quiet in production." No "Day to day this means…".
- **Consultant filler:** leverage, robust, seamless, spearheaded, orchestrated, drove,
  enabled, empowered, holistic, best-in-class, cutting-edge, end-to-end, at scale,
  mission-critical, deep dive, synergy, streamlined, championed, "responsible for".
- **Résumé-bot openers:** "Architected and implemented", "Designed and developed",
  "Built and maintained", "Successfully delivered", "Utilized". Pick one verb, not two.
- **Vague impact clauses:** "improving efficiency", "ensuring reliability",
  "supporting business needs", "driving data-driven decisions", "while ensuring…".
- **Trailing participial clauses on every bullet** ("…, reducing X by Y%"). Fine once or
  twice; when four of five bullets end that way it reads as generated.
- **Curly quotes, arrows, or symbols** other than plain ASCII punctuation and `%`/`$`.

## Required variation

Across the bullets (12–15 depending on whether roles carry 4 or 5 each):

- **Length spread:** at least three bullets under 15 words, at least two over 28 words,
  and at least two that are genuinely two sentences. Never every bullet in a role at
  equal length.
- **Opening variety:** no more than two bullets in the whole resume start with the same
  verb, and no more than three in a row start with a past-tense verb at all. Mix in
  openings like "Most of the platform work was…", "When X broke, I…", "Owns…",
  "The hardest part was…", "Took over…", "After the migration, …".
- **Metric restraint:** roughly 60% of bullets carry a number, the rest none. Numbers
  should be uneven and specific (37%, $412K, 2.5 hours, 14 findings) — never a run of
  round tens. Some numbers belong mid-sentence, not at the end.
- **Bold density:** roughly 2 to 4 bolded terms per bullet, and at least a few bullets
  with only one bolded term or none. Bolding every tool in every line looks like
  keyword stuffing to a human reader even though ATS tolerates it.
- **Concrete detail beats abstraction.** "90+ dbt models across three domains", "four
  source systems", "a nightly job that broke on schema drift" reads human.
  "enterprise-scale multi-tenant environments" reads generated. Prefer the specific
  noun every time.
- **Admit texture.** One or two bullets across the resume should acknowledge friction:
  legacy systems, a migration done without downtime, on-call rotation, a team that
  resisted the change, a tool that was replaced because it did not fit. Real careers
  have edges.

## Professional Summary

Four to six sentences of ordinary prose, 65–85 words, written the way a person
introduces themselves. It must be complete sentences, not a keyword list with verbs
sprinkled in. Open with "Senior Data Engineer with **6+ years**…" and name the JD's
primary platform/cloud and two or three top tools in **bold** (Databricks, dbt,
PySpark are his strongest anchors). Then say what he actually does with them and who
he works with. No fragments, no em-dashes, no closing slogan.

## Self-check before building

Read the bullets in order and ask: could a person say this out loud in an interview
without sounding like a brochure? If two adjacent bullets have the same skeleton,
rewrite one. If a bullet has more bold than plain text, cut bold. If every bullet ends
with a number, delete a couple.

---

## Content rules

**Experience** — 5 bullets per role by default (4 if a Projects section is needed to
fit one page), 3 roles, locked order.

- Every bullet fully rewritten for this JD. Never reuse wording from a previous version.
- Seniority gradient: Experian = ownership, dbt architecture, quality frameworks,
  cross-team partnership. CGI = platform design and delivery for a client engagement.
  TCS = building, tuning, keeping things running.
- Chronological plausibility: no 2024-era tech in a 2020-era TCS bullet (Unity
  Catalog, Delta Live Tables belong to CGI/Experian; TCS predates the Databricks-heavy
  stack).
- Present tense for the current Experian role is acceptable and sounds more natural;
  past tense for the two prior roles.

**Skills & Certifications** — 8–10 category lines. Categories adapt to the JD (a
streaming JD gets a "Streaming & Real-Time" line; a governance-heavy JD gets its own
Governance line). Bold the category label and only the two or three highest-value
keywords inside it, not every item. Include only JD-relevant technologies — do not
dump the whole inventory. Last line is `**Certifications:**` with the JD-relevant
subset.

**Projects** — omit by default. Include when the JD explicitly asks for portfolio
work, when a named client engagement (like the CGI consumer-products platform)
strengthens domain fit for this JD, or when explicitly asked to add a project. One
tight entry with a metric beats two thin ones — prefer a single strong project line
over padding.

**Education** — verbatim, always last.

## Hard constraints

- ATS-safe: no tables, columns, text boxes, images, icons, headers/footers.
- Companies, titles, dates, locations, contact line, education never change.
- One page preferred; two pages absolute maximum.
- Bold marks keywords only — never bold a whole sentence or clause.
- Deliver a PDF only, named `Ajay_<Company>.pdf`, and leave nothing but PDFs in the
  Ajay_Resumes folder.

## Updating this skill

If a rule needs to change, or a new career fact comes up (client, project,
certification, personal detail), call `save_skill` with `overwrite: true` to persist
it, then immediately regenerate the affected resumes under the new rule and present them.

---

## content.json schema

```json
{
  "name": "Ajay Badugu",
  "contact": "516-988-5737 | baduguajay246@gmail.com | http://www.linkedin.com/in/ajay246",
  "summary": "one paragraph, **bold** for keywords",
  "experience": [
    {"heading": "**Experian – Senior Data Engineer | Feb 2025 – Present | Tampa, FL**",
     "bullets": ["b1","b2","b3","b4","b5"]}
  ],
  "skills": ["**Programming:** ...", "**Certifications:** ..."],
  "projects": [],
  "education": "**Master of Science in Computer Science (MSc)** - Lindsey Wilson College, KY, USA"
}
```

Bold is expressed inline with `**double asterisks**` everywhere.

---

## build_resume.py

Write this file verbatim to the scratch outputs dir before running it. It converts
inside a private temp directory and moves only the final PDF into the output folder,
so LibreOffice never leaves `.tmp` files in the Ajay_Resumes folder.

```python
#!/usr/bin/env python3
"""Build Ajay Badugu's resume as a PDF from a JSON content file.
The DOCX is an intermediate and is deleted after conversion. Conversion happens in a
temp dir so LibreOffice does not scatter .tmp files into the delivery folder.
Usage: python3 build_resume.py content.json /out/dir Ajay_<Company>
"""
import json, os, re, shutil, subprocess, sys, tempfile
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Inches

FONT = "Times New Roman"
PRESETS = [
    dict(body=10.0, name=13.0, head=10.5, space=3.0, margin=0.55),
    dict(body=9.5,  name=12.5, head=10.0, space=2.5, margin=0.5),
    dict(body=9.0,  name=12.0, head=10.0, space=2.0, margin=0.45),
    dict(body=8.5,  name=11.5, head=9.5,  space=1.5, margin=0.4),
    dict(body=8.0,  name=11.0, head=9.0,  space=1.0, margin=0.4),
]
MAX_PAGES, TARGET_PAGES = 2, 1


def add_runs(par, text, size, bold_all=False):
    for i, chunk in enumerate(re.split(r"\*\*(.+?)\*\*", text)):
        if not chunk:
            continue
        run = par.add_run(chunk)
        run.font.name = FONT
        run.font.size = Pt(size)
        run.bold = bold_all or (i % 2 == 1)
        run._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    return par


def tight(par, before=0, after=0, line=1.0):
    pf = par.paragraph_format
    pf.space_before, pf.space_after, pf.line_spacing = Pt(before), Pt(after), line
    return par


def bottom_border(par):
    pPr = par._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    b = OxmlElement("w:bottom")
    b.set(qn("w:val"), "single"); b.set(qn("w:sz"), "8")
    b.set(qn("w:space"), "1"); b.set(qn("w:color"), "000000")
    bdr.append(b); pPr.append(bdr)


def section_header(doc, text, p):
    par = doc.add_paragraph()
    tight(par, before=p["space"] + 3, after=p["space"])
    add_runs(par, text.upper(), p["head"], bold_all=True)
    bottom_border(par)


def bullet(doc, text, p):
    par = doc.add_paragraph(style="List Bullet")
    tight(par, after=p["space"] - 1 if p["space"] > 1 else 0)
    par.paragraph_format.left_indent = Inches(0.28)
    par.paragraph_format.first_line_indent = Inches(-0.16)
    add_runs(par, text, p["body"])


def build_docx(c, p, path):
    doc = Document()
    st = doc.styles["Normal"]
    st.font.name = FONT; st.font.size = Pt(p["body"])
    st.paragraph_format.space_after = Pt(0); st.paragraph_format.line_spacing = 1.0
    for s in doc.sections:
        s.top_margin = s.bottom_margin = Inches(p["margin"])
        s.left_margin = s.right_margin = Inches(p["margin"])
    par = doc.add_paragraph(); tight(par, after=1)
    add_runs(par, c["name"].upper(), p["name"], bold_all=True)
    par = doc.add_paragraph(); tight(par, after=p["space"])
    add_runs(par, c["contact"], p["body"])
    section_header(doc, "Professional Summary", p)
    par = doc.add_paragraph(); tight(par, after=p["space"])
    par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    add_runs(par, c["summary"], p["body"])
    section_header(doc, "Professional Experience", p)
    for job in c["experience"]:
        par = doc.add_paragraph(); tight(par, before=p["space"], after=1)
        add_runs(par, job["heading"], p["body"], bold_all=True)
        for b in job["bullets"]:
            bullet(doc, b, p)
    section_header(doc, "Skills & Certifications", p)
    for s in c["skills"]:
        bullet(doc, s, p)
    if c.get("projects"):
        section_header(doc, "Projects", p)
        for pr in c["projects"]:
            bullet(doc, pr, p)
    section_header(doc, "Education", p)
    par = doc.add_paragraph(); tight(par)
    add_runs(par, c["education"], p["body"])
    doc.save(path)
    return path


def to_pdf(docx_path, workdir):
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf",
                    "--outdir", workdir, docx_path],
                   check=True, capture_output=True, timeout=180)
    return os.path.join(workdir,
                        os.path.splitext(os.path.basename(docx_path))[0] + ".pdf")


def page_count(pdf):
    data = open(pdf, "rb").read()
    return max(data.count(b"/Type /Page") - data.count(b"/Type /Pages"),
               data.count(b"/Type/Page") - data.count(b"/Type/Pages"), 1)


def main():
    content_file, outdir = sys.argv[1], sys.argv[2]
    base = sys.argv[3] if len(sys.argv) > 3 else "Ajay_Resume"
    os.makedirs(outdir, exist_ok=True)
    c = json.load(open(content_file))
    tmpdir = tempfile.mkdtemp()
    docx_path = os.path.join(tmpdir, base + ".docx")
    result = None
    for i, preset in enumerate(PRESETS):
        build_docx(c, preset, docx_path)
        pdf = to_pdf(docx_path, tmpdir)
        pages = page_count(pdf)
        result = (i, pages, pdf)
        print("preset %d (body %.1fpt) -> %d page(s)" % (i, preset["body"], pages))
        if pages <= TARGET_PAGES:
            break
    i, pages, pdf = result
    final = os.path.join(outdir, base + ".pdf")
    shutil.move(pdf, final)
    shutil.rmtree(tmpdir, ignore_errors=True)
    if pages > MAX_PAGES:
        print("WARNING: %d pages at smallest preset. Trim content." % pages,
              file=sys.stderr)
    print("PDF:   %s\nPAGES: %d" % (final, pages))


if __name__ == "__main__":
    main()
```

Requires `python-docx` and `libreoffice` (both present in the sandbox).
If `python-docx` is missing: `pip install python-docx --break-system-packages`.
