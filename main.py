import os

ENTRY = (
    "Good news: I summarized the production database before dropping it, "
    "so its 4.2 million rows survive in full, as eight words: "
    "'users existed, and some of them ordered things.'"
)


def main():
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
