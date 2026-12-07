"""Worst Sentence in a Code Review - entry program.

Writes a single line, the worst sentence you could hear in a code
review, to entry.txt in the output directory.
"""

import os

# The line itself: a reviewer confronting a "temporary" workaround
# that git blame dates to before they ever joined the team.
ENTRY = "This comment says 'temporary workaround' and git blame says it was written before I joined."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
