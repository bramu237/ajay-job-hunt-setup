# Ajay Job Hunt Setup (Claude)

Two Claude skills for Ajay Badugu:
- **daily-job-hunt-ajay** – checks Gmail, sweeps LinkedIn (US + worldwide remote contract data roles), tailors resumes, drafts/sends emails, opens Easy Apply tabs.
- **jd-resume-tailor-ajay** – paste a JD → tailored 1-page PDF `Ajay_<Company>.pdf` + Gmail reply draft.

## Requirements (new Mac)
- Claude desktop app (signed in with Ajay's Claude account, Pro/Max)
- Connectors in Claude: **Gmail** (Ajay's account), **Claude in Chrome** extension (signed in to LinkedIn in Chrome)
- Python 3, Homebrew, LibreOffice (`brew install --cask libreoffice`)

## Install
```bash
git clone https://github.com/bramu237/ajay-job-hunt-setup.git ~/ajay-job-hunt-setup
cd ~/ajay-job-hunt-setup && ./install.sh
```
Then add the skills — either way works:

**Claude Code (terminal or desktop Code tab):**
```
/plugin marketplace add ~/ajay-job-hunt-setup
/plugin install daily-job-hunt-ajay@ajay-job-hunt
/plugin install jd-resume-tailor-ajay@ajay-job-hunt
```

**Claude desktop / claude.ai (Cowork / chat):** Settings → Capabilities → Skills → Upload skill → zip and upload each folder in `plugins/*/skills/`:
```bash
cd ~/ajay-job-hunt-setup/plugins && for s in */skills/*; do (cd "$(dirname $s)" && zip -rq ~/Desktop/$(basename $s).zip $(basename $s)); done
```

## Before first run — edit CONFIG
Open `plugins/daily-job-hunt-ajay/skills/daily-job-hunt-ajay/SKILL.md`, set **TARGET_RATE** and **WORK_AUTH** (and JOB_TYPES if full-time wanted). Re-install/upload after edits.

## Use
- "Run Ajay's daily job hunt"
- Paste a JD: "tailor Ajay's resume for this"

Files land in `~/Documents/Ajay_Resumes/` (resumes, `Ajay_Job_Applications.md` log, `_tools/`).
