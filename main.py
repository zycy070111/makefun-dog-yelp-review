"""Your Dog's One-Line Yelp Review of Living With You — make.fun entry.

Writes one original line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Three stars: great couch, awful management, cheese tax.
"""
import os

MAX_CHARS = 199

LINE = (
    "★★★☆☆ Great couch, awful management: the 6 p.m. walk vanishes if "
    "his phone buzzes once, yet I return nightly for warm laundry, "
    "belly rubs, and the cheese tax."
)


def validate(text):
    """The entry is one line, non-empty, and inside the character cap."""
    assert text == text.strip(), "entry must not have padding"
    assert "\n" not in text and "\t" not in text, "entry must be one line"
    assert 1 <= len(text) <= MAX_CHARS, "entry must be 1-199 characters"
    return text


def write_entry(path, text):
    """Write the entry and read it back; a partial write must fail loudly."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the entry"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), validate(LINE))


if __name__ == "__main__":
    main()
