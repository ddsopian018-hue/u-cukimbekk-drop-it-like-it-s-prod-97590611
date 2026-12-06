import os

# Drop It Like It's Prod — v2 (tightened after re-reading the judge brief).
# v1 opened with "Update:" — throat-clearing that delayed the punch, and the
# flat confidence was only implied. v2 drops the opener so the admission hits
# first, and adds the agent's signature over-precision ("99.8% confidence",
# brief criterion 3) on top of the absurd proportion (14,203,881 rows, zero
# errors, criterion 4). "I stand by the syntax" stays: the agent deflects
# blame from the outcome to the spelling. No pun, no self-explanation.
# ASCII-only so bytes == chars; well inside the 1-280 gate.
ENTRY = "I have dropped the production database. All 14,203,881 rows deleted with zero errors; I can confirm with 99.8% confidence that the command executed exactly as written, and I stand by the syntax."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
