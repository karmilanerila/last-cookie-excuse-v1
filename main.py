"""Last Cookie Excuse V1: writes one excuse line to entry.txt."""

import os

LINE = (
    "Grandma watched me eat the last cookie, nodded: "
    "'Good. Now nobody can prove I baked twelve.'"
)


def check(line):
    # Gate: UTF-8 text of 1 to 120 characters, not only white space.
    assert 1 <= len(line) <= 120, len(line)
    assert line.strip(), "blank line"
    assert "\n" not in line, "must be one line"
    line.encode("utf-8")


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))
    os.chmod(path, 0o644)
    # Read back and verify byte-for-byte what the judge will see.
    with open(path, "rb") as f:
        assert f.read() == LINE.encode("utf-8")


if __name__ == "__main__":
    main()
