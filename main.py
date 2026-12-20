import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
ENTRY_TEXT = (
    "When the Wi-Fi dies completely, I'm crossing the hall to ask the neighbors "
    "for their password, a speech I've rehearsed 11 times, because by minute 40 "
    "I'll trade my parking spot for it and pretend I like their dog."
)


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
