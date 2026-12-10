#!/usr/bin/env python3
"""Read a cluster board back into the cluster list (content-engine 5.1.0).

Takes the board's elements (as the database list returns them) and writes the
cluster list for production: which codes sit in which cluster, their words as
they now stand on the board, what the team moved, linked, added or voted for,
and anything from the handover that is missing from the board.

Usage:
    python3 read_board.py <elements.json> [--index code-index.txt] [--plan plan.json] [--out cluster-list.md]

elements.json: the result of listing the board's "elements" collection. Any
of these shapes works: one JSON document per line (as the list returns them); a list of documents; {"documents": [...]} or
{"items": [...]}; each document either {"id"/"path", "data": {...}} or the
element's fields with an "id" or "path" beside them.

With --index, a box whose words differ from the handover is marked "words
changed on the board". With --plan, each code is marked "suggested" (where
Claude placed it) or "moved or added by the team".
"""
import argparse
import json
import re
import sys

sys.path.insert(0, __import__("os").path.dirname(__file__))
from build_board import read_index  # noqa: E402

CODE_AT_START = re.compile(r"^\W*([A-Z]{1,3}(?:-[A-Z]{1,3})?\d+(?:-[a-z0-9]+)?)\b")
NOTE_PREFIXES = ("why:", "could suit:")


def load_elements(path):
    text = open(path, encoding="utf-8").read()
    try:
        raw = json.loads(text)
    except json.JSONDecodeError:
        # the database list gives one JSON object per line
        raw = [json.loads(l) for l in text.splitlines() if l.strip().startswith("{")]
    if isinstance(raw, dict):
        for key in ("documents", "items", "results", "elements", "docs"):
            if isinstance(raw.get(key), list):
                raw = raw[key]
                break
        else:
            raw = [{"id": k, "data": v} for k, v in raw.items() if isinstance(v, dict)]
    out = {}
    for doc in raw:
        if not isinstance(doc, dict):
            continue
        ident = doc.get("id") or doc.get("path") or doc.get("doc_id") or ""
        ident = str(ident).split("/")[-1]
        data = doc.get("data") if isinstance(doc.get("data"), dict) else doc
        if ident:
            out[ident] = data
    return out


def strip_marks(s):
    return re.sub(r"[*`]", "", s or "").strip()


def code_and_words(text):
    t = strip_marks(text)
    m = CODE_AT_START.match(t)
    if not m:
        return None, t
    first, _, rest = t.partition("\n")
    return m.group(1), rest.strip()


def centre(d):
    w, h = d.get("w") or 0, d.get("h") or 0
    return (d.get("x", 0) + w / 2, d.get("y", 0) + h / 2)


def inside(pt, box):
    x, y = pt
    return box["x"] <= x <= box["x"] + box.get("w", 0) and box["y"] <= y <= box["y"] + box.get("h", 0)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("elements")
    ap.add_argument("--index")
    ap.add_argument("--plan")
    ap.add_argument("--out")
    a = ap.parse_args(argv)

    els = load_elements(a.elements)
    index = read_index(a.index)[0] if a.index else {}
    plan = json.load(open(a.plan, encoding="utf-8")) if a.plan else {}
    suggested = {}
    for cl in plan.get("clusters", []):
        for c in cl.get("codes", []):
            suggested.setdefault(c, set()).add(cl["name"])
    plan_names = {cl["name"] for cl in plan.get("clusters", [])} | {"Not clustered"}

    sections = {i: d for i, d in els.items() if d.get("type") == "container"}
    items = {i: d for i, d in els.items() if d.get("type") in ("shape", "note", "text", "image", "table", "html")
             and i not in sections}
    arrows = [d for d in els.values() if d.get("type") == "arrow"]
    stickers = [d for d in els.values() if d.get("type") == "sticker"]

    votes = {}
    for s in stickers:
        if s.get("on"):
            votes[s["on"]] = votes.get(s["on"], 0) + 1

    def home(d):
        pt = centre(d) if d.get("w") else (d.get("x", 0) + 5, d.get("y", 0) + 5)
        hits = [sid for sid, s in sections.items() if inside(pt, s)]
        # smallest section wins if they overlap
        hits.sort(key=lambda sid: sections[sid].get("w", 0) * sections[sid].get("h", 0))
        return hits[0] if hits else None

    label = {}
    members = {sid: [] for sid in sections}
    outside, notes_by_sec = [], {sid: [] for sid in sections}
    seen_codes = set()
    for iid, d in items.items():
        text = d.get("text") or d.get("label") or ""
        sid = home(d)
        if d.get("type") == "text" and strip_marks(text).lower().startswith(NOTE_PREFIXES):
            if sid:
                notes_by_sec[sid].append(strip_marks(text))
            continue
        if d.get("type") == "text" and not sid:
            continue  # board title and takeaway
        code, words = code_and_words(text)
        entry = {"id": iid, "code": code, "words": words if code else strip_marks(text), "type": d.get("type"),
                 "votes": votes.get(iid, 0)}
        label[iid] = code or (strip_marks(text)[:40] or d.get("type"))
        if code:
            seen_codes.add(code)
        (members[sid] if sid else outside).append(entry)

    lines = ["# Cluster list (read back from the board)", ""]
    lines.append("Codes refer to the stage 1 handover. Words are as they now stand on the board.")
    lines.append("")

    def describe(e, sec_name):
        if not e["code"]:
            return f"- NEW (added by the team, {e['type']}): {e['words']}" + (f" [votes: {e['votes']}]" if e["votes"] else "")
        tags = []
        if plan:
            tags.append("suggested" if sec_name in suggested.get(e["code"], set()) else "moved or added by the team")
        if index and e["code"] in index and strip_marks(index[e["code"]]["text"]) != e["words"]:
            tags.append("words changed on the board")
        if e["code"] in index and "FLAG" in index[e["code"]]["text"]:
            tags.append("has a FLAG to clear in production")
        if e["votes"]:
            tags.append(f"votes: {e['votes']}")
        typ = index.get(e["code"], {}).get("type", "")
        head = f"- **{e['code']}**" + (f" ({typ})" if typ else "")
        return head + (f" [{'; '.join(tags)}]" if tags else "") + f": {e['words']}"

    order = sorted(sections, key=lambda s: (sections[s].get("y", 0), sections[s].get("x", 0)))
    for sid in order:
        name = sections[sid].get("text") or "(untitled cluster)"
        new = plan and name not in plan_names
        lines.append(f"## {name}" + (" (new cluster, made by the team)" if new else ""))
        for n in notes_by_sec[sid]:
            lines.append(f"_{n}_")
        if not members[sid]:
            lines.append("- (empty)")
        for e in sorted(members[sid], key=lambda e: (e["code"] is None, e["code"] or "")):
            lines.append(describe(e, name))
        lines.append("")

    if outside:
        lines.append("## Outside any cluster")
        for e in outside:
            lines.append(describe(e, ""))
        lines.append("")

    if arrows:
        lines.append("## Links drawn on the board")
        for ar in arrows:
            f = label.get(ar.get("from"), str(ar.get("from")))
            t = label.get(ar.get("to"), str(ar.get("to")))
            lines.append(f"- {f} -> {t}" + (f": {ar['label']}" if ar.get("label") else ""))
        lines.append("")

    if index:
        missing = [c for c in index if c not in seen_codes]
        lines.append("## From the handover but not on the board")
        lines.extend([f"- **{c}**: {index[c]['text']}" for c in missing] or ["- none"])
        lines.append("")

    text = "\n".join(lines)
    if a.out:
        open(a.out, "w", encoding="utf-8").write(text)
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
