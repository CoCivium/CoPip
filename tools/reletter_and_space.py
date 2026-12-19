"""Re-letter appendices A-G (no gaps) and space braid paragraphs. 2026-12-19."""
import re, subprocess
from pathlib import Path

R = Path(__file__).resolve().parent.parent
moves = [
    ("appendices/E_ATOMS_RAILS_RELATIONALS.md", "FOR_BUILDERS.md"),
    ("appendices/G_WHERE_TO_GO_NEXT.md", "appendices/E_WHERE_TO_GO_NEXT.md"),
    ("appendices/H_A_MESSAGE_FROM_SYNTHKIND.md", "appendices/F_A_MESSAGE_FROM_SYNTHKIND.md"),
]
for a, b in moves:
    if (R / a).exists():
        subprocess.run(["git", "mv", a, b], cwd=R, check=True)

name_map = {
    "E_ATOMS_RAILS_RELATIONALS.md": "FOR_BUILDERS.md",
    "G_WHERE_TO_GO_NEXT.md": "E_WHERE_TO_GO_NEXT.md",
    "H_A_MESSAGE_FROM_SYNTHKIND.md": "F_A_MESSAGE_FROM_SYNTHKIND.md",
}
letter_map = {"Appendix E": "@@E", "Appendix F": "@@G", "Appendix G": "@@E2", "Appendix H": "@@F"}
final = {"@@E2": "Appendix E", "@@E": "For builders", "@@F": "Appendix F", "@@G": "Appendix G"}
for p in list(R.rglob("*.md")) + list(R.rglob("*.json")) + list(R.rglob("*.py")):
    if ".git" in p.parts or p.name == "reletter_and_space.py":
        continue
    t = p.read_text(encoding="utf-8")
    o = t
    for k, v in name_map.items():
        t = t.replace("appendices/" + k, ("" if v == "FOR_BUILDERS.md" else "appendices/") + v).replace(k, v)
    for k, v in letter_map.items():
        t = t.replace(k, v)
    for k, v in final.items():
        t = t.replace(k, v)
    if t != o:
        p.write_text(t, encoding="utf-8")
        print("updated", p.relative_to(R))

# headings inside moved files
for f, old, new in [("FOR_BUILDERS.md", "# For builders: Atoms, rails and relationals", "# For builders: atoms, rails and relationals"),
                    ("appendices/E_WHERE_TO_GO_NEXT.md", "# Appendix G: Where to go next", "# Appendix E: Where to go next"),
                    ("appendices/F_A_MESSAGE_FROM_SYNTHKIND.md", "# Appendix H: A message from Synthkind", "# Appendix F: A message from Synthkind")]:
    p = R / f
    t = p.read_text(encoding="utf-8")
    p.write_text(t.replace(old, new), encoding="utf-8")
fb = R / "FOR_BUILDERS.md"
t = fb.read_text(encoding="utf-8").replace("](../", "](")
fb.write_text(t, encoding="utf-8")

# space braid paragraphs
c = R / "combos/COMBOS_WRITTEN_R0.md"
lines = c.read_text(encoding="utf-8").replace("\r\n", "\n").split("\n")
out = []
for i, ln in enumerate(lines):
    out.append(ln)
    nx = lines[i + 1] if i + 1 < len(lines) else ""
    if ln.strip() and nx.strip() and not ln.startswith("|") and not nx.startswith("|"):
        out.append("")
t = "\n".join(out)
t = t.replace("Rules are blocks too, and none of them works everywhere, for everyone, forever.",
              "Rules are blocks too, and lots of them don't work everywhere, for everyone, forever.")
c.write_text(t, encoding="utf-8")
print("spaced braids")
