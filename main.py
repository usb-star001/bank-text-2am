import os

LINE = "2:09 A.M. It's me, your account. I just paid $33.60 for a single vintage spoon. We have $41.17 left. I used to be your college fund."


def main():
    # Gate guard: the sealed scorer accepts only UTF-8 text of 1 to 179
    # characters on one line, so refuse to write anything outside that.
    assert 1 <= len(LINE) <= 179, "line outside the 1-179 character gate"
    assert "\n" not in LINE and LINE.strip(), "line must be one non-empty line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
