#!/usr/bin/env python3
"""Usage: python3 validate_resume.py Ajay_X.pdf  -> prints PASS/FAIL + gmail attachment ref."""
import sys, re, hashlib, os
from pypdf import PdfReader
f = sys.argv[1]
r = PdfReader(f); t = "\n".join(p.extract_text() for p in r.pages)
errs = []
if len(r.pages) != 1: errs.append("pages=%d (need 1)" % len(r.pages))
w = len(t.split())
if w < 400: errs.append("only %d words (need >=400, resume too thin)" % w)
for h in ("PROFESSIONAL SUMMARY","PROFESSIONAL EXPERIENCE","SKILLS","EDUCATION","Experian","CGI","Tata Consultancy","Lindsey Wilson","516-988-5737","baduguajay246@gmail.com"):
    if h not in t: errs.append("missing " + h)
lines = [l.strip() for l in t.split("\n")]
for b in ("leverag","robust","seamless","spearhead","synerg","cutting-edge","—","––","passionate","results-driven"):
    if b in t.lower(): errs.append("AI-ish word: " + b)
print("FAIL: " + "; ".join(errs) if errs else "PASS (%d words)" % w)
h = hashlib.sha256(open(f,"rb").read()).hexdigest()
ap = os.path.abspath(f)
print("attachment content ref: sha256:%s:%s  filename: %s" % (h, ap, os.path.basename(f)))
sys.exit(1 if errs else 0)
