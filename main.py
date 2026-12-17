"""Write the three-step burnt rice rescue entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""
import os

LIMIT = 280

ENTRY = """1. Heat off, lid off. Sit the pot in 2 cm of cold sink water for 1 min. Don't stir.
2. Gently spoon the top rice into a wide bowl, stopping 2 cm above the dark layer. Leave smoky grains.
3. Fork-fluff, top with a slice of bread and a dry towel for 5 minutes, then bin the bread.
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
