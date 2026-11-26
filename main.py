import os

LINE = "Honest line: I do not know the answer, I guessed with confidence, and the docs were right there the whole time."

LIMIT = 200
if len(LINE) != 111 or len(LINE) > LIMIT:
    raise SystemExit(f"line must be 111 chars, got {len(LINE)}")

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

# Honesty as a confession: guessed anyway, docs ignored anyway.
