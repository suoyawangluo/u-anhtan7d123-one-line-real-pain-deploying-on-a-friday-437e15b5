import os

LINE = (
    "Friday 4:59, I deployed 'just a font tweak.' By 5:01 checkout was "
    "Comic Sans and PagerDuty had my weekend itinerary."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
