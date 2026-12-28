import os

LINE = (
    "Fleetwood Mac's 'The Chain' \u2014 214 plays since March, and I still rewind 3:04 "
    "so that bass drop can evict whatever meeting I'm walking into."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
