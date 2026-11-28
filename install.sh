#!/usr/bin/env bash
# Sets up Ajay's working folder + helper tools. Run once on the new Mac.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
DEST="$HOME/Documents/Ajay_Resumes"
mkdir -p "$DEST/_tools/hunt_raw" "$DEST/Archive" "$DEST/_to_delete"
cp "$HERE"/tools/*.{py,md} "$DEST/_tools/"
[ -f "$DEST/Ajay_Job_Applications.md" ] || printf '| Date | Company | Role | Source | Type | Resume file | Contact | Status | Notes |\n|---|---|---|---|---|---|---|---|---|\n' > "$DEST/Ajay_Job_Applications.md"
touch "$DEST/_tools/seen_ids.txt"
python3 -m pip install --user -q pypdf python-docx || echo "pip install failed: run 'pip3 install pypdf python-docx' manually"
command -v soffice >/dev/null || echo "LibreOffice missing: brew install --cask libreoffice  (needed for PDF build)"
echo "Done. Folder: $DEST"
