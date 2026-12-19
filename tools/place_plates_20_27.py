"""Place plates 20-27 beside their hypotheses and list them in the gallery. 2026-12-19."""
from pathlib import Path

R = Path(__file__).resolve().parent.parent
PL = [
    ("13", "plate20-the-controller", "A game controller", "Twenty: what the controller is really for."),
    ("17", "plate21-moon-and-pillow", "A crescent moon over a pillow", "Saving the game."),
    ("18", "plate22-smoke-alarm-and-toast", "A smoke alarm beeping at toast", "Fire, or toast?"),
    ("11", "plate23-the-magic-hat", "A magician's hat, wand and coin", "Nobody has explained this one to you yet."),
    ("22", "plate24-the-globe", "A globe on a stand", "Still turning."),
    ("27", "plate25-the-falling-leaf", "A tree with one leaf falling", "Making room."),
    ("0", "plate26-the-lit-window", "A lit window at night", "Somebody left a light on for you."),
    ("∞", "plate27-ripples", "One drop falling into a still pond", "One drop, and everything moves."),
]
b = R / "LIFE_BY_GRUMPS_OPENING_R0.md"
t = b.read_text(encoding="utf-8").replace("\r\n", "\n")
for i, (h, slug, alt, cap) in enumerate(PL, 20):
    anchor = f"**Hypothesis {h}:"
    img = f"![{alt}](plates/{slug}.svg)\n*Plate {i}. {cap.replace('Twenty: what the controller is really for.', 'Making, or being kept?')}*\n\n"
    if anchor not in t:
        print("MISS", h); continue
    if f"plates/{slug}.svg" in t:
        continue
    t = t.replace(anchor, img + anchor, 1)
b.write_text(t, encoding="utf-8")
g = R / "plates/README.md"
u = g.read_text(encoding="utf-8").replace("\r\n", "\n")
rows = "".join(
    f"| {i} | ![{alt}]({slug}.svg) *{('Making, or being kept?' if i == 20 else cap)}* | KB-H{h} |\n"
    for i, (h, slug, alt, cap) in enumerate(PL, 20) if f"{slug}.svg" not in u)
key = "\n\nWant more pictures"
u = u.replace(key, "\n" + rows.rstrip("\n") + key, 1) if rows else u
g.write_text(u, encoding="utf-8")
mp = R / "plates/make_plates.py"
s = mp.read_text(encoding="utf-8")
s = s.replace('    print(len(PLATES), "plates")', '    print(len(PLATES) + len(NEW), "plates")')
mp.write_text(s, encoding="utf-8")
print("placed")
