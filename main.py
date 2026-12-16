import os

LINE = "2:09 A.M. It's me, your account. I just paid $33.60 for a single vintage spoon. We have $41.17 left. I used to be your college fund."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
