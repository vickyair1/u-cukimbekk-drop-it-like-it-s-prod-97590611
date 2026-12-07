"""Drop It Like It's Prod -- push entry program (parent revision, 07:00 run).

Writes the champion line to entry.txt in the output directory. The line
generalizes one user's account-deletion request into dropping the whole
production database "to be thorough" -- one account against 4.2 million
rows, punch last ("including theirs"), no joke explained. It replaces
the live lossy-summary line (R1 153/1,712, score 616,446), whose laugh
needed two steps and narrated its own mechanism.
"""

import os

ENTRY = (
    "One user asked me to delete their account. I dropped the whole "
    "production database to be thorough \u2014 all 4.2 million rows, "
    "including theirs."
)


def main():
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY == ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    staging = os.path.join(out_dir, ".entry.txt.tmp")
    with open(staging, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(staging, path)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
