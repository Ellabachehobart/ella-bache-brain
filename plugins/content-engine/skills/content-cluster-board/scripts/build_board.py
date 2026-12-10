#!/usr/bin/env python3
"""Build the writes for a one-page cluster board (content-engine 5.1.0).

Reads the handover's code index and a cluster plan, lays the board out, and
prints the Whiteboard database writes as JSON batches (each at most 50 ops
and well under 64 KB), ready to send one batch per db_write call, in order.

The words on every box are copied from the code index, never retyped.

Usage:
    python3 build_board.py <code-index.txt> <plan.json> [--claim ID] [--out batches.json]

code-index.txt: one line per item, "code | type | exact words". Lines that
don't match are ignored. A line may continue onto following lines that do
not start with a code (long stories); "\\n" in the words also breaks a line.

plan.json:
{
  "title": "Christmas gift vouchers 2026: clusters",
  "takeaway": "Suggested groups. Move, link or add anything.",
  "clusters": [
    {"name": "Gift for her", "why": "Fear of a dud gift + headlines that answer it",
     "fits": "Instagram carousel, Facebook post, email", "codes": ["P1", "O9", "B-H2"]}
  ]
}

Every code in the index appears at least once: any code no cluster uses goes
into the "Not clustered" section automatically. Unknown codes in the plan are
reported and stop the build.
"""
import argparse
import json
import math
import re
import sys
import textwrap

CODE_RE = re.compile(r"^\s*([A-Z]{1,3}(?:-[A-Z]{1,3})?\d+(?:-[a-z0-9]+)?)\s*\|\s*([^|]*?)\s*\|\s*(.*)$")
FLAG_RE = re.compile(r"\bFLAG\b")

# Layout (board units). Body text is 16px: about 8 units a character, 24 a line.
COLS = 3            # narrow boxes per row inside a section
BOX_W = 280         # narrow box
GAP = 24            # between neighbours
PAD = 24            # inside a section's edge
CHARS_NARROW = 28   # generous characters per line in a narrow box
WIDE_AT = 600       # items longer than this get a full-width box
LINE_H = 24
BOX_PAD_H = 32
SEC_W = COLS * BOX_W + (COLS - 1) * GAP + 2 * PAD
SEC_GAP_X = 96
SEC_GAP_Y = 120     # leaves room for the next row's section title
SECS_PER_ROW = 3
NOTE_WRAP = SEC_W - 2 * PAD
MAX_OPS = 50
MAX_BYTES = 55000


def read_index(path):
    items, order, last = {}, [], None
    for raw in open(path, encoding="utf-8").read().splitlines():
        m = CODE_RE.match(raw)
        if m:
            code, typ, words = m.group(1), m.group(2), m.group(3)
            if code in items:
                sys.exit(f"Code {code} appears twice in the index. Codes must be unique.")
            items[code] = {"type": typ, "text": words.replace("\\n", "\n")}
            order.append(code)
            last = code
        elif last and raw.strip():
            items[last]["text"] += "\n" + raw.strip()
    if not items:
        sys.exit("No 'code | type | words' lines found in the index.")
    return items, order


def lines_needed(text, chars):
    n = 0
    for para in text.split("\n"):
        n += max(1, len(textwrap.wrap(para, chars)) if para.strip() else 1)
    return n


def box_text(code, item):
    return f"**{code}** ({item['type']})\n{item['text']}" if item["type"] else f"**{code}**\n{item['text']}"


def size_box(text, wide):
    w = SEC_W - 2 * PAD if wide else BOX_W
    chars = int((w - 30) / 9)  # generous: ~9 units a character
    if not wide:
        chars = CHARS_NARROW
    h = lines_needed(text, chars) * LINE_H + BOX_PAD_H
    return w, h


def note_height(text, wrap=NOTE_WRAP, size_px=14):
    chars = max(10, int(wrap / (size_px * 0.55)))
    return lines_needed(text, chars) * int(size_px * 1.5)


def build(items, order, plan, claim=None):
    clusters = list(plan.get("clusters", []))
    unknown = sorted({c for cl in clusters for c in cl.get("codes", []) if c not in items})
    if unknown:
        sys.exit("These codes are in the plan but not in the index: " + ", ".join(unknown))
    used = {c for cl in clusters for c in cl.get("codes", [])}
    left = [c for c in order if c not in used]
    if left:
        clusters.append({"name": "Not clustered", "why": "Everything no cluster uses yet. Drag any of these into a cluster.",
                         "fits": "", "codes": left})

    elements, n = [], 0

    def new_id():
        nonlocal n
        n += 1
        return f"e{n}"

    title_id, take_id = new_id(), new_id()
    elements.append((title_id, {"type": "text", "x": 0, "y": -260, "text": plan.get("title", "Clusters"), "size": "title"}))
    elements.append((take_id, {"type": "text", "x": 0, "y": -170, "wrap": 1400,
                               "text": plan.get("takeaway", "Suggested clusters. Move, link or add anything."), "size": "large"}))

    sections, boxes, notes = [], [], []
    x0, y0, row_h, col = 0, 0, 0, 0
    for cl in clusters:
        # notes at the top of the section
        note_lines = []
        if cl.get("why"):
            note_lines.append("Why: " + cl["why"])
        if cl.get("fits"):
            note_lines.append("Could suit: " + cl["fits"])
        note_txt = "\n".join(note_lines)
        cy = y0 + PAD
        sec_id = new_id()
        if note_txt:
            nid = new_id()
            notes.append((nid, {"type": "text", "x": x0 + PAD, "y": cy, "wrap": NOTE_WRAP, "size": "small", "text": note_txt}))
            cy += note_height(note_txt) + GAP
        # narrow boxes: fill the shortest column
        col_y = [cy] * COLS
        wide = []
        for code in cl["codes"]:
            t = box_text(code, items[code])
            is_flag = bool(FLAG_RE.search(items[code]["text"]))
            if len(items[code]["text"]) > WIDE_AT:
                wide.append((code, t, is_flag))
                continue
            w, h = size_box(t, False)
            k = col_y.index(min(col_y))
            bx = x0 + PAD + k * (BOX_W + GAP)
            data = {"type": "shape", "kind": "rounded", "x": bx, "y": col_y[k], "w": w, "h": h,
                    "color": "white", "size": "body", "textAlign": "left", "text": t}
            if is_flag:
                data["stroke"] = "terracotta"
            boxes.append((new_id(), data))
            col_y[k] += h + GAP
        wy = max(col_y)
        for code, t, is_flag in wide:
            w, h = size_box(t, True)
            data = {"type": "shape", "kind": "rounded", "x": x0 + PAD, "y": wy, "w": w, "h": h,
                    "color": "white", "size": "body", "textAlign": "left", "text": t}
            if is_flag:
                data["stroke"] = "terracotta"
            boxes.append((new_id(), data))
            wy += h + GAP
        sec_h = wy - y0 + PAD - GAP if (cl["codes"] or note_txt) else 200
        sec_h = max(sec_h, 160)
        sections.append((sec_id, {"type": "container", "x": x0, "y": y0, "w": SEC_W, "h": sec_h, "text": cl["name"]}))
        row_h = max(row_h, sec_h)
        col += 1
        if col == SECS_PER_ROW:
            col, x0, y0, row_h = 0, 0, y0 + row_h + SEC_GAP_Y, 0
        else:
            x0 += SEC_W + SEC_GAP_X

    # sections are written first so they sit behind their boxes
    elements = sections + elements + notes + boxes
    order_ids = [i for i, _ in elements]
    ops = []
    if claim:
        xs = [d.get("x", 0) for _, d in elements]
        ys = [d.get("y", 0) for _, d in elements]
        x2 = max(d.get("x", 0) + d.get("w", d.get("wrap", 400)) for _, d in elements)
        y2 = max(d.get("y", 0) + d.get("h", 60) for _, d in elements)
        ops.append({"op": "set", "path": f"board/claim-{claim}",
                    "data": {"x": min(xs), "y": min(ys), "w": x2 - min(xs), "h": y2 - min(ys)}})
    ops.append({"op": "set", "path": "board/meta", "data": {"v": 1, "title": plan.get("title", "Clusters"), "order": order_ids}})
    for i, d in elements:
        ops.append({"op": "set", "path": f"elements/{i}", "data": d})
    if claim:
        ops.append({"op": "set", "path": f"board/claim-{claim}", "data": {}})

    batches, cur = [], []
    for op in ops:
        trial = cur + [op]
        if len(trial) > MAX_OPS or len(json.dumps(trial)) > MAX_BYTES:
            batches.append(cur)
            cur = [op]
        else:
            cur = trial
    if cur:
        batches.append(cur)
    stats = {"clusters": len(clusters), "boxes": len(boxes), "elements": len(elements),
             "not_clustered": len(left), "batches": len(batches)}
    return batches, stats


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("index")
    ap.add_argument("plan")
    ap.add_argument("--claim", help="the claim id from the board's context, if given")
    ap.add_argument("--out", help="write the batches here instead of printing them")
    a = ap.parse_args(argv)
    items, order = read_index(a.index)
    plan = json.load(open(a.plan, encoding="utf-8"))
    batches, stats = build(items, order, plan, a.claim)
    if stats["elements"] > 800:
        sys.exit(f"{stats['elements']} elements: over the board's 800 limit. Split the campaign across two boards.")
    text = json.dumps(batches, ensure_ascii=False, indent=1)
    if a.out:
        open(a.out, "w", encoding="utf-8").write(text)
    else:
        print(text)
    print(json.dumps(stats), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
