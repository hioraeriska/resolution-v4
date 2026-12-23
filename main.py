import os

LINE = "I resolved to sleep until 7; Mochi serves breakfast at 5:58, reviews my performance, and has demoted me to staff."


def main():
    assert 1 <= len(LINE) <= 160, len(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
