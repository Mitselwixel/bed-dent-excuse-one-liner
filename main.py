import os

LINE = (
    "You call it getting up; I call it abandoning the perfect "
    "body-shaped dent we spent eight hours making."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
