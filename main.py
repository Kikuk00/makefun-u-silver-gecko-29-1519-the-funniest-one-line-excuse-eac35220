import os

ENTRY = (
    "Sorry — I blinked in slow motion somewhere around slide 47; please "
    "rewind to the last part I was still nodding at."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
