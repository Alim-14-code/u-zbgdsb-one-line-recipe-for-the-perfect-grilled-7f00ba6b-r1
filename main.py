"""One-line recipe entry writer for the grilled cheese contest."""
from pathlib import Path

ENTRY = (
    "Mayo edge-to-edge on 2 thick sourdough slices; pile grated sharp "
    "cheddar+gruyere, 1 American slice, cheese to crust; low heat 3 min/side "
    "till deep-gold, lid last 30s; rest 1 min, cut diagonal."
)

def verify(text):
    """Return (char_count_excl_newline, line_count) for the written file."""
    lines = text.splitlines()
    return len(text.rstrip("\n")), len(lines)

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(ENTRY + "\n", encoding="utf-8")
text = out.read_text(encoding="utf-8")
chars, lines = verify(text)
print(f"chars={chars}  lines={lines}  content=[{text.strip()}]")
