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
