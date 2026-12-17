"""Write the three-step burnt rice rescue entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

LIMIT = 280

ENTRY = """1. Turn off the heat and don't stir.
2. Spoon the top rice into a clean bowl, stopping well above the dark layer.
3. Fluff it with a fork and cover with a towel for 5 minutes.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip() + "\n"
    if len(text) > LIMIT:
        raise SystemExit("entry is %d characters, over the %d limit" % (len(text), LIMIT))
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
