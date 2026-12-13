import os

ENTRY_TEXT = "★★☆☆☆ Would not be emptied again: he tapped me at 2:07 a.m. for a glow-in-the-dark bidet, still pays for a meditation app he opened once in March, and calls my last $3 emergency ramen money."

def validate(text):
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line")
    if not text.endswith("."):
        raise ValueError("Entry must end with a period")
    if not 1 <= len(text) <= 199:
        raise ValueError("Entry must contain 1 to 199 characters")


validate(ENTRY_TEXT)
assert 1 <= len(ENTRY_TEXT) <= 199

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as entry_file:
    entry_file.write(ENTRY_TEXT)
