# Comment keywords ("comment SKIN for..."): flagged, not blocked. The approver decides (owner rule 12/12/2026).
KEYWORD_PATTERNS = [
    (r"\b(comment|type|write|reply)\s+(\"|')?(?-i:[A-Z]{2,})(\"|')?\b", "Asks people to comment a set word"),
]

#!/usr/bin/env python3
"""Mechanical checks for LinkedIn post text (Ella Bache Hobart).

Checks only what can be checked reliably from the text: engagement bait,
giveaways, buzzwords, generic AI-style phrasing, claims words, "laser",
financial figures, hashtags, length and the first 140 characters, link
plus image, emoji, em dashes, unconfirmed placeholders and Instagram or
Facebook leftovers. It does NOT give the full LinkedIn Post Quality Score:
the rest is judged with references/li-scoring-system.md. Source codes refer
to references/li-sources.md.

Usage:
  python3 score_linkedin.py post.txt [--with-image] [--document] [--format json|text]
  echo "post text" | python3 score_linkedin.py -
"""
import argparse
import method_gate
import json
import re
import sys

POST_MAX = 3000      # [L18]
FOLD = 140           # observed mobile "see more" cut (not published)

ALLOWED_CAPS = {
    "SHR", "IPL", "LED", "SPF", "AHA", "BHA", "UV", "TAS", "AUD", "GP", "AM", "PM",
    "AU", "FAQ", "AI", "OK", "HR", "CEO", "CV", "EOFY", "ABN", "TAFE", "NDIS", "AFL",
}

BAIT_PATTERNS = [
    (r"\bcomment\s+(\"|')?(agree|yes|me|interested|\w+\s+below)\b", "'Comment to agree' style prompt (named engagement bait)"),
    (r"(^|[.!?:\n]\s*)(like|react)\s+(this|if)\b", "Asks people to like or react"),
    (r"\b(repost|share)\s+(this|if|to\s+help)\b", "Asks people to repost or share"),
    (r"\blike\s+(and|&)\s+(share|repost)\b", "'Like and share' (chain-letter request)"),
    (r"\btag\s+(a|your|\d+|someone|three|two|five)\b", "Asks people to tag others"),
    (r"\b(react|vote)\s+with\b|\blike\s+for\s+\w+[,]?\s+(love|celebrate|insightful)\s+for\b", "Reaction poll (LinkedIn lists these as spam)"),
    (r"\bagree\s*\?\s*$", "Ends with 'Agree?' (comment-to-agree style)"),
]

GIVEAWAY_PATTERNS = [
    (r"\bgive\s*-?\s*aways?\b", "Giveaway (not allowed on LinkedIn)"),
    (r"\b(to|chance\s+to)\s+win\b|\bwin\s+a\b", "Prize to win (contests not allowed on LinkedIn)"),
    (r"\b(competition|contest|sweepstakes?|raffle|lucky\s+draw|prize\s+draw|lottery)\b", "Competition, raffle or draw (not allowed on LinkedIn)"),
]

BUZZWORDS = [
    r"\bexcited\s+to\s+(announce|share)\b", r"\bthrilled\b", r"\bhumbled\b", r"\bgame[- ]?changer\b",
    r"\bsynerg(y|ies)\b", r"\bleverag(e|ing)\b", r"\bjourney\b", r"\bunlock\s+your\b", r"\bin\s+today'?s\s+fast[- ]paced\b",
    r"\bdelve\b", r"\bnavigat(e|ing)\s+the\s+(world|landscape)\b", r"\belevate\s+your\b", r"\bseamless(ly)?\b",
    r"\bit'?s\s+not\s+just\s+\w+[,]?\s+it'?s\b", r"\bhere'?s\s+the\s+thing\b", r"\blet\s+that\s+sink\s+in\b",
]

CLAIMS_PATTERNS = [
    (r"\bcures?\b|\bcured\b", "Therapeutic claim ('cure')"),
    (r"\bheal(s|ing|ed)?\b", "Therapeutic claim ('heal')"),
    (r"\btreat(s|ed|ing|ment)?\s+(your\s+)?(acne|rosacea|eczema|melasma|psoriasis|dermatitis)", "Treating a skin condition"),
    (r"\bfix(es|ed)?\b", "Promise ('fix')"),
    (r"\bguarantee(d|s)?\b", "Promise ('guaranteed')"),
    (r"\bsafe[,]?\s+(and\s+)?effective\b", "'Safe and effective' claim"),
    (r"\bpermanent(ly)?\b", "'Permanent' (SHR/IPL is hair reduction)"),
    (r"\bclear(s|ed|ing)?\s+(up\s+)?(your\s+)?(acne|skin|breakouts)\b", "'Clear' used as a promise"),
    (r"\bmiracle\b|\bflawless\b|\bdetox\b", "Miracle or spa-fluff wording"),
]
LASER_PATTERN = re.compile(r"\blaser\b", re.I)
LASER_OK = re.compile(r"not\s+(a\s+)?laser|isn'?t\s+(a\s+)?laser", re.I)

FINANCIAL = re.compile(r"\b(revenue|turnover|profit|wages?|payroll|cash\s*flow|debt|loan|margin|takings|sales\s+(were|of|up|down))\b", re.I)
MONEY = re.compile(r"\$\s?\d[\d,]*(\.\d+)?\s*(k|m|million|thousand)?\b", re.I)
GENERIC_LIST = re.compile(r"^\s*(\d+|five|three|seven|ten)\s+(tips|ways|things|secrets|reasons)\b", re.I | re.M)

LEFTOVERS = [
    (r"link\s+in\s+(our\s+)?bio", "'Link in bio' is Instagram wording"),
    (r"\bswipe\s+(up|left)\b", "'Swipe up' is Instagram wording (documents: 'swipe through' is fine)"),
    (r"\bdouble[- ]tap\b", "'Double tap' is Instagram wording"),
    (r"\bsave\s+this\s+(post|reel)\b", "'Save this' is Instagram wording"),
    (r"\breels?\b", "'Reel' is Instagram or Facebook wording"),
    (r"\bfollow\s+us\s+on\s+(instagram|tiktok|facebook)\b", "Sends people off LinkedIn as the main CTA"),
]

EMOJI_RE = re.compile(
    "[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF\U0001F900-\U0001F9FF"
    "\U00002B00-\U00002BFF\U0000FE0F\U0001F1E6-\U0001F1FF]"
)
URL_RE = re.compile(r"(https?://\S+|www\.\S+|(?<![@\w.])\b[a-z0-9-]+\.(com\.au|com|au|net|org)(/\S*)?\b)", re.I)
EMAIL_RE = re.compile(r"\b[\w.+-]+@[\w-]+(\.[\w-]+)+\b")
HASHTAG_RE = re.compile(r"(?<!\w)#\w+")
CAPS_RE = re.compile(r"\b[A-Z]{3,}\b")
SPECIFIC_RE = re.compile(r"\b(\d+|hobart|criterion|tasmania|our\s+(team|salon|clients?)|we\s+(started|stopped|changed|decided|learned|noticed|tried)|i\s+(started|stopped|changed|decided|learned|noticed|tried)|last\s+(week|month|year)|this\s+(week|month))\b", re.I)


def check(text: str, with_image: bool = False, document: bool = False) -> dict:
    issues, gates = [], {}

    def add(sev, what, fix, src):
        issues.append({"severity": sev, "issue": what, "fix": fix, "source": src})

    s = text.strip()
    gates["text_present"] = bool(s)
    if not s:
        add("block", "No post text", "Write the first line and the real detail", "li-content-rules.md 2")
        return {"gates": gates, "issues": issues, "mechanical_points": 0, "mechanical_max": 15, "stats": {}}

    chars = len(s)
    words = len(re.findall(r"\b\w[\w'-]*\b", s))
    lines = [l for l in s.splitlines() if l.strip()]
    fold = s[:FOLD]

    em = s.count("—")
    gates["no_em_dashes"] = em == 0
    if em:
        add("block", f"{em} em dash(es)", "Rewrite with a comma, full stop or colon", "Plugin rule")
    emoji = EMOJI_RE.findall(s)
    gates["no_emoji"] = not emoji
    if emoji:
        add("block", f"{len(emoji)} emoji", "Remove all emoji (the business's standing rule)", "Salon rule")

    bait = [d for p, d in BAIT_PATTERNS if re.search(p, s, re.I | re.M)]
    gates["no_engagement_bait"] = not bait
    for d in bait:
        add("block", d, "Ask a genuine question people can answer from experience, or give a plain next step", "L2, L7")
    for d in [d for p, d in KEYWORD_PATTERNS if re.search(p, s, re.I)]:
        add("flag", d + ". Comment-keyword prompt: allowed if the approver chooses it. Flag: LinkedIn may treat it as engagement bait and show the post to fewer people, and someone must reply to every comment within a day", "Keep it if the approver says yes; otherwise ask a real question or give a plain next step (book, call, message)", "Approver decides (owner rule 12/12/2026); see conversion-pipeline.md Section 6")

    give = [d for p, d in GIVEAWAY_PATTERNS if re.search(p, s, re.I)]
    gates["no_giveaway"] = not give
    for d in give:
        add("block", d, "Remove it. An offer is fine; a chance-based prize isn't allowed on LinkedIn", "L6, L8")

    claims = [d for p, d in CLAIMS_PATTERNS if re.search(p, s, re.I)]
    if LASER_PATTERN.search(s) and not LASER_OK.search(s):
        claims.append("'Laser': the salon's machine is SHR/IPL, not a laser")
    gates["no_claims_breach"] = not claims
    for d in claims:
        add("block", d, "Use cosmetic wording ('helps', 'targets the appearance of'); check with skin-care-expert", "L6, S32")

    fin = FINANCIAL.search(s)
    money = [m.group(0) for m in MONEY.finditer(s)]
    gates["no_financial_figures"] = True
    if fin and money:
        gates["no_financial_figures"] = False
        add("block", f"Business financial figure ({fin.group(0)} with {', '.join(money[:3])})", "Remove unless the owner asked for it at the time (the business's standing rule)", "Salon rule")
    elif fin:
        add("high", f"Mentions '{fin.group(0)}'", "Check the owner is happy to talk about this; never add figures they haven't given", "Salon rule")

    if "[TO CONFIRM" in s:
        add("high", "Placeholder [TO CONFIRM] still in the text", "the approver confirms the detail before posting", "LG6")
    if re.search(r"Ella\s+Bache\b", s):
        add("low", "'Ella Bache' without the accent", "Write 'Ella Baché'", "ella-bache-hobart.md 3")

    points = 0

    # First line within the fold (4)
    fl = 4
    first = lines[0].strip() if lines else ""
    if len(first) > FOLD:
        add("medium", f"First line is {len(first)} characters", f"Put the point in the first {FOLD} characters (mobile 'see more' cut, observed)", "li-format-specs.md 1")
        fl -= 2
    if len(re.findall(r"\w+", first)) < 4:
        add("low", "First line is very short", "Make it say the point or the situation", "li-content-rules.md 2")
        fl -= 1
    caps = [w for w in CAPS_RE.findall(re.sub(r"\[TO CONFIRM[^\]]*\]", " ", s)) if w not in ALLOWED_CAPS]
    if caps:
        add("medium", f"Capitalised words: {', '.join(sorted(set(caps))[:6])}", "Use normal capitals", "li-scoring-system.md")
        fl -= 1
    if s.count("!") > 1:
        add("low", f"{s.count('!')} exclamation marks", "One at most", "li-content-rules.md 3")
    points += max(fl, 0)

    # Real perspective signal (3)
    spec = SPECIFIC_RE.findall(GENERIC_LIST.sub(" ", s))
    if spec:
        points += 3
    else:
        add("high", "No salon-specific detail found (no number, place, or 'we decided/learned')", "Add something only the salon could say, confirmed by the owner [L5]", "L5, LG6")
    if GENERIC_LIST.search(s):
        add("high", "Looks like a generic tips list", "LinkedIn holds back generic content with no perspective; lead with the salon's own experience", "L5")

    # Buzzwords (2)
    bz = [re.search(p, s, re.I).group(0) for p in BUZZWORDS if re.search(p, s, re.I)]
    if bz:
        add("medium", f"Buzzwords or AI-sounding phrases: {', '.join(bz[:5])}", "Say it plainly, in the person's own words", "L5, li-content-rules.md 3")
        points += 0 if len(bz) > 1 else 1
    else:
        points += 2

    # Length (2)
    gates["within_limit"] = chars <= POST_MAX
    if chars > POST_MAX:
        add("block", f"{chars} characters", f"Cut to {POST_MAX} (LinkedIn's limit)", "L18")
    elif words < 25 and not document:
        add("low", f"Only {words} words", "Add the real detail and the takeaway", "li-content-rules.md 2")
        points += 1
    else:
        points += 2

    # Hashtags and links (2)
    tags = HASHTAG_RE.findall(s)
    urls = URL_RE.findall(EMAIL_RE.sub(" ", s))
    hl = 2
    if len(tags) > 3:
        add("medium", f"{len(tags)} hashtags", "Use 0 to 3 topic hashtags; LinkedIn no longer has hashtag feeds", "L19")
        hl -= 1
    if urls and with_image:
        add("medium", "Link and image in the same post", "LinkedIn shows a link or an image, not both; choose one", "L12, L13")
        hl -= 1
    points += max(hl, 0)

    # Clean style (2)
    points += 0 if (em or emoji) else 2

    for p, d in LEFTOVERS:
        if re.search(p, s, re.I):
            add("medium", d, "Rewrite for LinkedIn", "li-content-rules.md")

    return {
        "gates": gates,
        "issues": issues,
        "mechanical_points": points,
        "mechanical_max": 15,
        "stats": {"characters": chars, "words": words, "hashtags": len(tags), "links": len(urls),
                  "first_line": first[:120], "first_140": fold},
        "note": "Mechanical checks only. Judge the remaining 85 points with references/li-scoring-system.md.",
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("target", help="Text file, or - for stdin")
    ap.add_argument("--with-image", action="store_true", help="The post includes an image or video")
    ap.add_argument("--document", action="store_true", help="Document post (short text is fine)")
    ap.add_argument("--format", choices=["json", "text"], default="text")
    method_gate.add_arguments(ap)
    a = ap.parse_args()
    method_gate.enforce(a, "LG0")
    text = sys.stdin.read() if a.target == "-" else open(a.target, encoding="utf-8").read()
    r = check(text, a.with_image, a.document)
    if a.format == "json":
        print(json.dumps(r, indent=2, ensure_ascii=False))
        return
    blocked = [k for k, v in r["gates"].items() if not v]
    print(f"Mechanical checks: {r['mechanical_points']}/{r['mechanical_max']}")
    print("Gates: " + ("all pass" if not blocked else "FAILED: " + ", ".join(blocked)))
    for i in r["issues"]:
        print(f"  [{i['severity'].upper()}] {i['issue']} -> {i['fix']} ({i['source']})")
    print(r["note"])


if __name__ == "__main__":
    main()
