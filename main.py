import os

LINE = (
    "You took my dashboard, renamed tab 3 'Leadership Insight,' "
    "presented it to CFO Dana Tuesday at 10:12, then rated me 3/5 for "
    "'low visibility' — congrats, you're my visibility problem."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
