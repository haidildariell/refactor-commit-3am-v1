import os

ENTRY_TEXT = "Refactored the whole authentication layer into 40 tidy modules at 3am, then wrapped them all in one giant function named Bob."

OUTPUT_PATH = "/output/entry.txt"


def build_entry():
    return ENTRY_TEXT


def write_entry(path=OUTPUT_PATH):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(build_entry())


def main():
    write_entry()


if __name__ == "__main__":
    main()
