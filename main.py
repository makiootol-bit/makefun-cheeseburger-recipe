import os

ENTRY = (
    "Toast soft bun 20s; sear 45g thin beef patty 40s/side, salt, "
    "melt American cheese; 2 pickles, 5g diced onion, 1tsp ketchup, "
    "1/2tsp mustard; wrap 30s to steam."
)


def main():
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError("entry length outside 1..160 characters")
    if ENTRY.strip() != ENTRY or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be one unpadded line")
    for required in ("bun", "beef patty", "American cheese"):
        if required not in ENTRY:
            raise ValueError(f"entry missing required slot: {required}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
