"""Rebuild the hypotheses section in reading order (stable IDs, new order).

Usage: python reorder_book.py BOOK.md [NEW_HYPOTHESES.md]
Blocks start at a plate image line if one directly precedes '**Hypothesis N:'.
Existing part headings are stripped and rebuilt, so it can be re-run.
"""
import re, sys
from pathlib import Path

PARTS = [
    ("Part One: Me, right now", [13, 10, 12, 6, 15, 14, 7, 17, 1]),
    ("Part Two: Feelings, grown-ups and what's real", [18, 16, 19, 2, 9, 11]),
    ("Part Three: The world out there", [20, 21, 22, 23, 24, 8, 25]),
    ("Part Four: The biggest questions", [3, 29, 5, 4, 26, 27, 28]),
    ("The last two", [0, "∞"]),
]
HEAD = re.compile(r"^\*\*Hypothesis (\d+|∞):", re.M)
NOTE = ("*Hypotheses are numbered in the order they were first written, so their numbers "
        "never change. The book puts them in the order kids tend to ask them: everyday "
        "questions first, the biggest ones last.*\n\n")


def blocks(text):
    out, starts = {}, []
    for m in HEAD.finditer(text):
        s = m.start()
        before = text[:s].rstrip("\n").split("\n")
        if len(before) >= 2 and before[-1].startswith("*Plate") and before[-2].startswith("!["):
            s = len("\n".join(before[:-2])) + 1
        starts.append((m.group(1) if m.group(1) == "∞" else int(m.group(1)), s))
    for i, (n, s) in enumerate(starts):
        e = starts[i + 1][1] if i + 1 < len(starts) else len(text)
        chunk = text[s:e]
        chunk = re.sub(r"\n## (Part [^\n]*|More|Saved for later|The last two)\n", "\n", chunk)
        out[n] = chunk.strip("\n") + "\n"
    return out, (starts[0][1] if starts else len(text))


def main(book, *extras):
    p = Path(book)
    t = p.read_text(encoding="utf-8").replace("\r\n", "\n")
    a = t.index("## Things You Need To Know")
    z = t.rfind("\n---\n", 0, t.index("I wish I could be there")) + 1
    head, body, tail = t[:a], t[a:z], t[z:]
    body = body.replace(NOTE, "")
    body = re.sub(r"\n## (Saved for later|The last two)\n\s*$", "\n", body)
    blk, first = blocks(body)
    intro = re.sub(r"\n## (Part [^\n]*|More)\n", "\n", body[:first]).rstrip("\n") + "\n"
    for x in extras:
        eb, _ = blocks(Path(x).read_text(encoding="utf-8").replace("\r\n", "\n"))
        blk.update(eb)
    used = [n for _, ns in PARTS for n in ns]
    absent = [n for n in used if n not in blk]
    if absent:
        sys.exit(f"absent blocks: {absent}")
    missing = sorted(set(blk) - set(used), key=str)
    parts = [f"## {title}\n\n" + "\n".join(blk[n] for n in ns) for title, ns in PARTS]
    if missing:
        parts.append("## More\n\n" + "\n".join(blk[n] for n in missing))
    new = head + intro + "\n" + NOTE + "\n".join(parts) + "\n" + tail
    p.write_text(new, encoding="utf-8")
    print("ordered", len(used), "hypotheses; unplaced:", missing)


if __name__ == "__main__":
    main(*sys.argv[1:])
