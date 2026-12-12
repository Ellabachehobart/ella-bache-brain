#!/usr/bin/env python3
"""Mechanical checks for Facebook post text (Ella Bache Hobart).

Checks only what can be checked reliably from the text: engagement bait,
clickbait patterns, capitals, exclamation marks, hashtags, links, emoji,
em dashes, claims words, Instagram leftovers, missing text and padding.
It does NOT give the full Facebook Post Quality Score: the rest is scored
by judgement with references/fb-scoring-system.md. Sources for each rule
are the codes in references/fb-sources.md.

Usage:
  python3 score_facebook.py post.txt [--link-post] [--format json|text]
  echo "post text" | python3 score_facebook.py - [--link-post]
"""
import argparse
import method_gate
import json
import re
import sys

ALLOWED_CAPS = {
    "SHR", "IPL", "LED", "SPF", "AHA", "BHA", "UV", "UVA", "UVB", "CBD", "TAS",
    "AUD", "OBSERV", "GP", "AM", "PM", "NZ", "AU", "EOFY", "DIY", "FAQ", "AI",
    "LGBTQ", "PH", "ID", "OK",
}

# Comment keywords ("comment SKIN for..."): flagged, not blocked. The approver decides (owner rule 12/12/2026).
KEYWORD_PATTERNS = [
    (r"\b(comment|type|write|reply)\s+(\"|')?((?i:yes|no|me)|(?-i:[A-Z]{2,}))(\"|')?\b", "Asks people to comment a set word (comment baiting)"),
    (r"\b(type|drop)\s+(a|an|your|the\s+word|\"|')(\s|\b)[^.!?\n]{0,40}\b(below|comments?)\b", "Asks people to type or drop something in the comments"),
]

# Engagement bait: asks for engagement as the point of the post [S6, S30]
BAIT_PATTERNS = [
    (r"(^|[.!?:\n]\s*)(like|react|heart)\s+(this|if)\b", "Asks people to like or react ('Like this if...')"),
    (r"\breact\s+with\b", "Asks people to react with a particular reaction (vote or react baiting)"),
    (r"\btag\s+(a|your|\d+|someone|three|two|five)\b", "Asks people to tag others (tag baiting)"),
    (r"\b(share|repost)\s+(this|with|to\s+(win|enter))\b", "Asks people to share (share baiting)"),
    (r"\blike\s+(and|&)\s+share\b", "'Like and share' (share baiting)"),
    (r"\bshare\s+for\s+(a|an|extra|bonus)\b", "Extra entries for sharing (bait, and breaks Meta's promotion rules [S26])"),
    (r"\bvote\s+(with|by|using)\b", "Asks people to vote with reactions (vote baiting)"),
]

# Clickbait phrasing [S7]
CLICKBAIT_PATTERNS = [
    (r"you\s+won'?t\s+believe", "'You won't believe' (clickbait phrase named by Meta)"),
    (r"you'?ll\s+never\s+guess", "'You'll never guess' (clickbait phrase named by Meta)"),
    (r"what\s+happens?\s+next", "Withholds the point ('what happened next')"),
    (r"this\s+one\s+(simple\s+)?trick", "'One trick' teaser"),
    (r"\bshocking\b", "Sensational wording"),
]

# Claims rules: ella-bache-hobart.md Section 5, fb-content-rules.md Section 6
CLAIMS_PATTERNS = [
    (r"\bcures?\b|\bcured\b", "Therapeutic claim ('cure')"),
    (r"\bheal(s|ing|ed)?\b", "Therapeutic claim ('heal')"),
    (r"\btreat(s|ed|ing|ment)?\s+(your\s+)?(acne|rosacea|eczema|melasma|psoriasis|dermatitis)", "Treating a skin condition (therapeutic claim)"),
    (r"(acne|rosacea|eczema|melasma|psoriasis|dermatitis)[^.!?\n]{0,40}\btreated\b", "Condition 'treated' (therapeutic claim)"),
    (r"\bfix(es|ed)?\b", "Promise ('fix')"),
    (r"\bguarantee(d|s)?\b", "Promise ('guaranteed')"),
    (r"\bsafe[,]?\s+(and\s+)?effective\b", "'Safe and effective' is a safety and efficacy claim"),
    (r"\bpermanent(ly)?\b", "'Permanent' (SHR/IPL is hair reduction, not permanent removal)"),
    (r"\bflawless\b|\bdetox\b|\bmiracle\b", "Spa-fluff or miracle wording the brand avoids"),
    (r"\bmedical[- ]grade\b", "'Medical-grade' only with head-office approval"),
    (r"\bclear\s+(up\s+)?(your\s+)?(acne|skin|breakouts)\b", "'Clear' used as a promise"),
    (r"\bwe\s+can\s+(help|sort|fix)\b[^.!?\n]{0,60}(acne|rosacea|melasma|eczema|redness|pigmentation|that)", "Implied promise ('We can help/sort that') next to a condition"),
    (r"(acne|rosacea|melasma|eczema|redness|pigmentation|capillaries|breakouts)[\s\S]{0,80}\bwe\s+can\s+(help|sort|fix)\b", "Implied promise ('We can help') after naming a condition"),
]

LASER_PATTERN = re.compile(r"\blaser\b", re.I)
LASER_OK = re.compile(r"not\s+a\s+laser|isn'?t\s+a\s+laser", re.I)

IG_LEFTOVERS = [
    (r"link\s+in\s+(our\s+)?bio", "'Link in bio' is Instagram wording"),
    (r"\bswipe\s+(up|left|through)\b", "'Swipe' is Instagram/Stories wording"),
    (r"\bdouble[- ]tap\b", "'Double tap' is Instagram wording"),
    (r"\bsave\s+this\s+post\b", "'Save this post' is Instagram wording (use 'Keep this for...')"),
    (r"\bDM\s+us\b", "'DM us' reads as Instagram; on Facebook say 'Message us'"),
]

OTHER_WARNINGS = [
    (r"mention\s+this\s+ad\b", "'Mention this ad' in an unpaid post is confusing; say 'Mention this post'"),
]

EMOJI_RE = re.compile(
    "[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF\U0001F900-\U0001F9FF"
    "\U00002B00-\U00002BFF\U0000FE0F\U0001F1E6-\U0001F1FF]"
)
URL_RE = re.compile(r"(https?://\S+|www\.\S+|(?<![@\w.])\b[a-z0-9-]+\.(com\.au|com|au|net|org)(/\S*)?\b)", re.I)
EMAIL_RE = re.compile(r"\b[\w.+-]+@[\w-]+(\.[\w-]+)+\b")
HASHTAG_RE = re.compile(r"(?<!\w)#\w+")
CAPS_RE = re.compile(r"\b[A-Z]{3,}\b")


def check(text: str, link_post: bool = False) -> dict:
    issues = []
    gates = {}

    def add(sev, what, fix, src):
        issues.append({"severity": sev, "issue": what, "fix": fix, "source": src})

    stripped = text.strip()
    gates["text_present"] = bool(stripped)
    if not stripped:
        add("block", "No post text", "Write a first line that says what the post is and who it's for", "D1 (bare photos: median reach 74 vs 200)")
        return {"gates": gates, "issues": issues, "mechanical_points": 0, "mechanical_max": 16, "stats": {}}

    lines = [l for l in stripped.splitlines() if l.strip()]
    first = lines[0].strip()
    words = len(re.findall(r"\b\w[\w'-]*\b", stripped))

    # Gates
    em = stripped.count("\u2014")
    gates["no_em_dashes"] = em == 0
    if em:
        add("block", f"{em} em dash(es)", "Rewrite with a comma, full stop or colon", "Plugin rule G2")

    emoji = EMOJI_RE.findall(stripped)
    gates["no_emoji"] = not emoji
    if emoji:
        add("block", f"{len(emoji)} emoji", "Remove all emoji (the business's standing rule)", "Salon rule")

    bait_hits = [desc for pat, desc in BAIT_PATTERNS if re.search(pat, stripped, re.I)]
    gates["no_engagement_bait"] = not bait_hits
    for d in bait_hits:
        add("block", d, "Replace with a specific action (book, call, message, RSVP) or a real question asking for experience or advice", "S6, S30")
    for d in [d for p, d in KEYWORD_PATTERNS if re.search(p, stripped, re.I)]:
        add("flag", d + ". Comment-keyword prompt: allowed if the approver chooses it. Flag: Facebook may treat it as engagement bait and show the post to fewer people, and someone must reply to every comment within a day", "Keep it if the approver says yes; otherwise ask a real question or give a plain next step (book, call, message)", "Approver decides (owner rule 12/12/2026); see conversion-pipeline.md Section 6")

    claim_hits = [desc for pat, desc in CLAIMS_PATTERNS if re.search(pat, stripped, re.I)]
    if LASER_PATTERN.search(stripped) and not LASER_OK.search(stripped):
        claim_hits.append("'Laser': the salon's machine is SHR/IPL, not a laser")
    gates["no_claims_breach"] = not claim_hits
    for d in claim_hits:
        add("block", d, "Rewrite with cosmetic wording ('helps', 'targets the appearance of', 'results vary') and check with skin-care-expert", "ella-bache-hobart.md 5")

    # Mechanical points (16 of the 100; the rest is judgement)
    points = 0

    # Not clickbait (5)
    cb = [desc for pat, desc in CLICKBAIT_PATTERNS if re.search(pat, stripped, re.I)]
    no_placeholders = re.sub(r"\[TO CONFIRM[^\]]*\]", " ", stripped)
    caps = [w for w in CAPS_RE.findall(no_placeholders) if w not in ALLOWED_CAPS]
    if "[TO CONFIRM" in stripped:
        add("high", "Placeholder [TO CONFIRM] still in the text", "Confirm the fact with the owner before this is posted", "Plugin rule")
    if re.search(r"Ella\s+Bache", stripped):
        add("low", "'Ella Bache' without the accent", "Write 'Ella Baché'", "ella-bache-hobart.md 3")
    exclaim_runs = re.findall(r"!{2,}", stripped)
    excl_total = stripped.count("!")
    cb_score = 5
    for d in cb:
        add("high", d, "Say plainly what the post or page contains", "S7")
        cb_score -= 3
    if caps:
        add("medium", f"Capitalised words: {', '.join(sorted(set(caps))[:6])}", "Use normal capitals (Meta: minimal capitals perform best)", "S7, S12")
        cb_score -= 2
    if exclaim_runs or excl_total > 2:
        add("medium", f"{excl_total} exclamation marks" + (" including '!!'" if exclaim_runs else ""), "Use at most one", "S7")
        cb_score -= 1
    points += max(cb_score, 0)

    # Hashtags and links (3)
    tags = HASHTAG_RE.findall(stripped)
    urls = URL_RE.findall(EMAIL_RE.sub(" ", stripped))
    hl = 3
    if len(tags) > 5:
        add("high", f"{len(tags)} hashtags", "Use 0 to 3 relevant hashtags (Meta: no more than 5)", "S11, S12")
        hl -= 2
    elif len(tags) > 3:
        add("low", f"{len(tags)} hashtags", "Trim to 0 to 3", "S11, S12")
        hl -= 1
    if urls and not link_post:
        add("medium", "Link in the post text", "Remove the link (Meta: captions with no links perform best); use the phone number or Page button, or make it a link post", "S12")
        hl -= 1
    points += max(hl, 0)

    # Clean style (2)
    st = 2
    if em or emoji:
        st = 0
    points += st

    # Facebook-native (part of 5): Instagram leftovers
    native = 3
    for pat, desc in IG_LEFTOVERS:
        if re.search(pat, stripped, re.I):
            add("medium", desc, "Rewrite for Facebook", "fb-content-rules.md 3")
            native -= 1
    points += max(native, 0)

    # No padding (3)
    pad = 3
    if words > 300:
        add("medium", f"{words} words", "Cut to what the post needs; padded or unrelated captions are a named low-quality signal", "S8, S11")
        pad = 1
    if words < 8:
        add("medium", f"Only {words} words", "Add what it is, who it's for and how to book", "D1")
        pad = 1
    points += pad

    for pat, desc in OTHER_WARNINGS:
        if re.search(pat, stripped, re.I):
            add("low", desc, "Reword", "fb-content-rules.md 6")

    if len(first) > 160:
        add("low", "First line is long", "Put the point in the first sentence", "fb-content-rules.md 2")

    return {
        "gates": gates,
        "issues": issues,
        "mechanical_points": points,
        "mechanical_max": 16,
        "stats": {"words": words, "hashtags": len(tags), "links": len(urls), "first_line": first[:120]},
        "note": "Mechanical checks only. Score the remaining 84 points with references/fb-scoring-system.md.",
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("target", help="Text file with the post, or - for stdin")
    ap.add_argument("--link-post", action="store_true", help="The post is a link post (a link is expected)")
    ap.add_argument("--format", choices=["json", "text"], default="text")
    method_gate.add_arguments(ap)
    a = ap.parse_args()
    method_gate.enforce(a, "FG0")
    text = sys.stdin.read() if a.target == "-" else open(a.target, encoding="utf-8").read()
    r = check(text, a.link_post)
    if a.format == "json":
        print(json.dumps(r, indent=2, ensure_ascii=False))
        return
    blocked = [k for k, v in r["gates"].items() if not v]
    print(f"Mechanical checks: {r['mechanical_points']}/{r['mechanical_max']}")
    print("Gates: " + ("all pass" if not blocked else "FAILED: " + ", ".join(blocked)))
    for i in r["issues"]:
        print(f"  [{i['severity'].upper()}] {i['issue']} -> {i['fix']} ({i['source']})")
    if r.get("note"):
        print(r["note"])


if __name__ == "__main__":
    main()
