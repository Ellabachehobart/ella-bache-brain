#!/usr/bin/env python3
"""Mechanical checks for a TikTok video or photo post (Ella Bache Hobart).

Checks only what can be checked reliably from the text you give it: the
caption, and optionally the on-screen text, the spoken script and the
production notes (sound, disclosure, creator). It flags engagement tricks,
claims words, "laser", fast-result promises, filming-rule words, music and
watermark problems, a missing disclosure setting, hashtags, caption length,
emoji, em dashes and Instagram leftovers.

It does NOT give the full TikTok Video Quality Score: the rest is judged
with references/tt-scoring-system.md. Source codes refer to
references/tt-sources.md.

Input: a text file. Plain text is treated as the caption. Or use labelled
blocks, each label on its own line:

  CAPTION:
  ...
  ON-SCREEN:
  ...
  SPOKEN:
  ...
  NOTES:
  sound: original audio | commercial sound "<name>" | <song>
  disclosure: your brand | branded content | none
  creator: yes | no

Usage:
  python3 score_tiktok.py video.txt [--photo] [--verified] [--format json|text]
  echo "caption" | python3 score_tiktok.py -
"""
import argparse
import method_gate
import json
import re
import sys

CAPTION_MAX = 2200   # Content Posting API video caption limit [T13]
PHOTO_TITLE_MAX = 90  # photo post title [T12]
PHOTO_DESC_MAX = 4000  # photo post description [T12]

ALLOWED_CAPS = {
    "SHR", "IPL", "LED", "SPF", "AHA", "BHA", "UV", "UVA", "UVB", "TAS", "AUD",
    "GP", "AM", "PM", "AU", "FAQ", "AI", "OK", "DIY", "LGBTQ",
}

LABELS = ["CAPTION", "ON-SCREEN", "ONSCREEN", "SPOKEN", "SCRIPT", "NOTES", "TITLE"]

# Comment keywords ("comment SKIN for..."): flagged, not blocked. The approver decides (owner rule 12/12/2026).
KEYWORD_PATTERNS = [
    (r"\b(comment|type|write|reply)\s+(\"|')?((?i:yes|no|me|want)|(?-i:[A-Z]{2,}))(\"|')?\b", "Asks people to comment a set word"),
]

# Engagement tricks that TikTok makes ineligible for For You [T2]
TRICK_PATTERNS = [
    (r"\blike\s*(-|for|4)\s*like\b", "'Like for like' promise (not recommended by TikTok)"),
    (r"(^|[.!?:\n]\s*)(like|heart)\s+(this|if)\b", "Asks people to like ('Like if...')"),
    (r"\b(like|follow)\s+(and|&)\s+(follow|like|share)\b", "'Like and follow' request"),
    (r"\bfollow\s+(to|for\s+a\s+chance\s+to)\s+(win|enter)\b", "Follow to enter (false incentive to follow)"),
    (r"\bfollow\s+(me|us)?\s*(for|4)\s+(more|daily|tips)\b", "'Follow for more' as the call to action"),
    (r"\btag\s+(a|your|\d+|someone|three|two|five)\b", "Asks people to tag others"),
    (r"\b(this\s+will|let'?s)\s+(go\s+)?viral\b|\bgo\s+viral\b", "Misleading claim to boost views"),
    (r"\bshare\s+(to|for)\s+(win|enter|a\s+chance)\b", "Share to enter"),
]
# Allowed only if true: there must be a part 2
PART2_PATTERN = re.compile(r"\bfollow\s+(me|us)?\s*(for|4)\s+part\s*(2|two)\b|\bpart\s*(2|two)\b", re.I)

CLAIMS_PATTERNS = [
    (r"\bcures?\b|\bcured\b", "Therapeutic claim ('cure')"),
    (r"\bheal(s|ing|ed)?\b", "Therapeutic claim ('heal')"),
    (r"\btreat(s|ed|ing|ment)?\s+(your\s+)?(acne|rosacea|eczema|melasma|psoriasis|dermatitis)", "Treating a skin condition (therapeutic claim)"),
    (r"(acne|rosacea|eczema|melasma|psoriasis|dermatitis)[^.!?\n]{0,40}\btreated\b", "Condition 'treated' (therapeutic claim)"),
    (r"\bfix(es|ed)?\b", "Promise ('fix')"),
    (r"\bguarantee(d|s)?\b", "Promise ('guaranteed')"),
    (r"\bsafe[,]?\s+(and\s+)?effective\b", "'Safe and effective' is a safety and efficacy claim"),
    (r"\bpermanent(ly)?\b", "'Permanent' (SHR/IPL is hair reduction, not permanent removal)"),
    (r"\bflawless\b|\bdetox\b|\bmiracle\b", "Miracle or spa-fluff wording the brand avoids"),
    (r"\bmedical[- ]grade\b", "'Medical-grade' only with head-office approval"),
    (r"\bclear(s|ed|ing)?\s+(up\s+)?(your\s+)?(acne|skin|breakouts|pigmentation)\b", "'Clear' used as a promise"),
    (r"\bwe\s+can\s+(help|sort|fix)\b[^.!?\n]{0,60}(acne|rosacea|melasma|eczema|redness|pigmentation)", "Implied promise next to a condition"),
]

# Fast or dramatic results: FYF ineligible and 18+ [T4]
FAST_RESULT_PATTERNS = [
    (r"\b(in|after)\s+(just\s+)?(one|1|a\s+single)\s+(session|treatment|visit|facial)\b", "Result promised in one session"),
    (r"\b(results?|change|transformation|glow|difference)\s+overnight\b|\bovernight\s+(results?|change|transformation|difference)\b", "Overnight result"),
    (r"\binstant(ly)?\s+(results?|glow|clear|smooth|flawless|younger|lift)\b", "Instant result"),
    (r"\bdramatic(ally)?\s+(results?|change|difference|improvement|transformation)\b", "'Dramatic' result"),
    (r"\b(erase|eliminate|banish|get\s+rid\s+of)\s+(your\s+)?(wrinkles|pigmentation|acne|scars|lines|sun\s+damage)\b", "Promise to remove a skin concern"),
    (r"\b(years|10\s+years)\s+younger\b", "'Years younger' promise"),
    (r"\bglass\s+skin\s+(in|after)\b", "Fast 'glass skin' promise"),
]

LASER_PATTERN = re.compile(r"\blaser\b", re.I)
LASER_OK = re.compile(r"not\s+(a\s+)?laser|isn'?t\s+(a\s+)?laser|no\s+laser", re.I)

# Filming rules [T3, T5]. Checked against everything (caption, screen, script, notes).
FILMING_BLOCK = [
    (r"\bmicro[- ]?needl", "Microneedling uses needles: TikTok doesn't allow marketing it without verified authorisation [T3]"),
    (r"\b(in|wearing)\s+(her|his|their|just|only)?\s*(underwear|undies|g-?string|thong|lingerie)\b", "Client in underwear: significant body exposure [T5]"),
]
# Intimate waxing: blocked when it describes footage (screen, script, notes); a caption-only mention is a warning
INTIMATE_RE = re.compile(r"\bbrazilian\b|\bhollywood\s+wax|\bintimate\s+wax|\bbikini\s+wax", re.I)
FILMING_HIGH = [
    (r"\b(extractions?|squeez(e|ing)|popping|pimple)\b", "Extractions or popping: never show close-ups (graphic content) [T5]"),
    (r"\b(under\s*18|teen(ager)?s?|year\s*1[0-2]|leavers?|school\s+formal)\b", "Minors may be on screen: faces and hair only, never revealing formal wear; parent and client consent [T5]"),
    (r"\b(tan(ning)?\s+(accelerator|booster)|accelerat(e|or)\s+(your\s+)?tan)\b", "Tanning accelerator or booster claims are sensitive on TikTok [T8]"),
    (r"\bbefore\s*(and|&|/)\s*after\b", "Before-and-after: written consent, head-office approval, no fast-result framing [T4]"),
]

# Sound and originality [T2, T18]
SOUND_BAD = [
    (r"\btrending\s+(song|sound|audio|track)\b", "Trending song or sound: business accounts can only use commercial sounds [T18]"),
    (r"\b(chart|top\s*40|viral)\s+(song|hit|track)\b", "Chart song: not cleared for brands [T18]"),
]
SOUND_OK = re.compile(r"\b(original\s+audio|voice[- ]?over|commercial\s+(sound|music|library)|licensed|no\s+music|cml)\b", re.I)
ORIGINALITY_BLOCK = [
    (r"\bwatermark\b(?![^.\n]{0,30}\b(removed|free|none|no)\b)", "Watermark: other-app watermarks make the video ineligible for For You [T2]"),
    (r"\b(re-?upload|repost)(ed|ing)?\s+(from|of)\s+(instagram|ig|facebook|head\s*office|ella\s+bach[eé]\s+australia)\b", "Re-uploaded video: unoriginal content isn't recommended [T2]"),
    (r"\bstock\s+(footage|video|images?)\s+(slideshow|only)\b", "Stock slideshow: low-quality or unoriginal [T2]"),
]

PROMO_RE = re.compile(r"\b(book|booking|call|\$\s?\d|price|offer|special|voucher|package|discount|% off|appointment)\b", re.I)
CREATOR_RE = re.compile(r"^\s*(ad|gifted|advertisement)\b|\bpaid\s+partnership\b|\bgifted\b|\bcomplimentary\b", re.I | re.M)
CREATOR_PROHIBITED = re.compile(r"\b(ipl|shr|hair\s+(removal|reduction)|laser|microneedl\w*|peel|microderm\w*|led\s+therapy|clinical)\b", re.I)
CREATOR_GREY = re.compile(r"\bfacials?\b", re.I)

IG_LEFTOVERS = [
    (r"\bswipe\s+(up|left|through)\b", "'Swipe' is Instagram wording"),
    (r"\bdouble[- ]tap\b", "'Double tap' is Instagram wording"),
    (r"\bsave\s+this\s+(post|reel)\b|\bsave\s+for\s+later\b", "'Save this' is Instagram wording (on TikTok: 'favourite' or just leave it out)"),
    (r"\breels?\b", "'Reel' is Instagram wording; on TikTok it's a video"),
    (r"\bDM\s+us\b", "Fine on TikTok, but say 'message us' if older clients are the audience"),
]
LINK_IN_BIO = re.compile(r"link\s+in\s+(our\s+)?bio", re.I)

EMOJI_RE = re.compile(
    "[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF\U0001F900-\U0001F9FF"
    "\U00002B00-\U00002BFF\U0000FE0F\U0001F1E6-\U0001F1FF]"
)
HASHTAG_RE = re.compile(r"(?<!\w)#\w+")
CAPS_RE = re.compile(r"\b[A-Z]{3,}\b")
LOCAL_RE = re.compile(r"\b(hobart|tasmania|tassie|criterion\s+st|nipaluna)\b", re.I)


def parse_blocks(text: str) -> dict:
    blocks = {"CAPTION": [], "ON-SCREEN": [], "SPOKEN": [], "NOTES": [], "TITLE": []}
    current = None
    has_labels = any(re.match(rf"^\s*{re.escape(l)}\s*:\s*$", ln, re.I) for ln in text.splitlines() for l in LABELS)
    if not has_labels:
        return {"CAPTION": text.strip(), "ON-SCREEN": "", "SPOKEN": "", "NOTES": "", "TITLE": ""}
    for ln in text.splitlines():
        m = re.match(r"^\s*(CAPTION|ON-?SCREEN|SPOKEN|SCRIPT|NOTES|TITLE)\s*:\s*$", ln, re.I)
        if m:
            key = m.group(1).upper().replace("ONSCREEN", "ON-SCREEN").replace("SCRIPT", "SPOKEN")
            current = key
            continue
        if current:
            blocks[current].append(ln)
    return {k: "\n".join(v).strip() for k, v in blocks.items()}


def check(text: str, photo: bool = False, verified: bool = False) -> dict:
    b = parse_blocks(text)
    caption, onscreen, spoken, notes, title = b["CAPTION"], b["ON-SCREEN"], b["SPOKEN"], b["NOTES"], b["TITLE"]
    public = "\n".join(x for x in [title, caption, onscreen, spoken] if x)
    everything = "\n".join(x for x in [public, notes] if x)
    issues = []
    gates = {}

    def add(sev, what, fix, src):
        issues.append({"severity": sev, "issue": what, "fix": fix, "source": src})

    gates["caption_present"] = bool(caption)
    if not caption:
        add("high", "No caption", "Add a searchable first line, one useful detail and how to book", "tt-content-rules.md 5")

    # TG2 em dashes, TG10 emoji
    em = everything.count("—")
    gates["no_em_dashes"] = em == 0
    if em:
        add("block", f"{em} em dash(es)", "Rewrite with a comma, full stop or colon", "Plugin rule")
    emoji = EMOJI_RE.findall(public)
    gates["no_emoji"] = not emoji
    if emoji:
        add("block", f"{len(emoji)} emoji", "Remove all emoji (the business's standing rule)", "Salon rule")

    # TG3 engagement tricks
    tricks = [d for p, d in TRICK_PATTERNS if re.search(p, public, re.I)]
    gates["no_engagement_tricks"] = not tricks
    for d in tricks:
        add("block", d, "Use one real call to action: book, call, ask a question, or send it to someone it helps", "T2")
    if PART2_PATTERN.search(public):
        add("high", "Mentions a part 2", "Only keep this if part 2 is filmed and scheduled; a false promise to follow isn't recommended", "T2")
    for d in [d for p, d in KEYWORD_PATTERNS if re.search(p, public, re.I)]:
        add("flag", d + ". Comment-keyword prompt: allowed if the approver chooses it. Flag: TikTok may treat it as engagement bait and show the post to fewer people, and someone must reply to every comment within a day", "Keep it if the approver says yes; otherwise ask a real question or give a plain next step (book, call, message)", "Approver decides (owner rule 12/12/2026); see conversion-pipeline.md Section 6")

    # TG4 claims
    claims = [d for p, d in CLAIMS_PATTERNS if re.search(p, public, re.I)]
    if LASER_PATTERN.search(public) and not LASER_OK.search(public):
        claims.append("'Laser': the salon's machine is SHR/IPL, not a laser")
    fast = [d for p, d in FAST_RESULT_PATTERNS if re.search(p, public, re.I)]
    gates["no_claims_breach"] = not claims and not fast
    for d in claims:
        add("block", d, "Use cosmetic wording ('helps', 'targets the appearance of', 'results vary'); check with skin-care-expert", "S32")
    for d in fast:
        add("block", d + " (fast or dramatic results are not recommended and age-restricted on TikTok)", "Describe what happens and how results build over time", "T4")

    # TG7 filming rules
    film = [d for p, d in FILMING_BLOCK if re.search(p, everything, re.I)]
    footage = "\n".join(x for x in [onscreen, spoken, notes] if x)
    if INTIMATE_RE.search(footage):
        film.append("Intimate waxing on screen or in the script: body exposure is not recommended [T5]")
    elif INTIMATE_RE.search(caption):
        add("high", "Intimate waxing mentioned in the caption", "A text mention is fine; never show it on screen", "T5")
    gates["filming_rules"] = not film
    for d in film:
        add("block", d, "Choose a different subject or framing", "T3, T5")
    for p, d in FILMING_HIGH:
        if re.search(p, everything, re.I):
            add("high", d, "Check before filming or posting", "T4, T5, T8")

    # TG8 sound
    bad_sound = [d for p, d in SOUND_BAD if re.search(p, everything, re.I)]
    gates["licensed_sound"] = not bad_sound
    for d in bad_sound:
        add("block", d, "Use original audio or a Commercial Music Library sound", "T18")
    if notes and not re.search(r"\bsound\s*:", notes, re.I):
        add("medium", "Notes don't say what the sound is", "Add 'sound: original audio' or 'sound: commercial sound \"<name>\"'", "T18")
    elif notes and re.search(r"\bsound\s*:", notes, re.I) and not SOUND_OK.search(notes):
        add("high", "Sound is not marked as original or commercial", "Confirm it's from the Commercial Music Library or original audio", "T18")

    # TG9 originality
    orig = [d for p, d in ORIGINALITY_BLOCK if re.search(p, everything, re.I)]
    gates["original"] = not orig
    for d in orig:
        add("block", d, "Film the salon's own version, or export a clean file and edit substantially", "T2")

    # TG5 disclosure
    disclosure = re.search(r"\bdisclosure\s*:\s*([^\n]+)", notes, re.I)
    disc = disclosure.group(1).strip().lower() if disclosure else ""
    is_creator = bool(re.search(r"\bcreator\s*:\s*yes\b", notes, re.I)) or bool(CREATOR_RE.search(caption))
    gates["disclosure"] = True
    if is_creator:
        if "branded" not in disc:
            gates["disclosure"] = False
            add("block", "Creator or gifted content without 'Branded content' disclosure", "Turn on Disclose commercial content > Branded content, and start the caption with 'Ad' or 'Gifted'", "T7, S32")
        if not re.match(r"^\s*(ad|gifted|advertisement)\b", caption, re.I):
            gates["disclosure"] = False
            add("block", "Creator content: caption doesn't start with 'Ad' or 'Gifted'", "Put 'Ad' or 'Gifted' first (Australian rules)", "S32")
        if CREATOR_PROHIBITED.search(public):
            gates["disclosure"] = False
            add("block", "Creator content about a clinical treatment (IPL, laser, hair removal, peels, microneedling, microdermabrasion)", "TikTok's Branded Content Policy prohibits cosmetic clinic and medical treatment promotion by creators; choose waxing, brows, lashes, nails, tan, makeup or vouchers", "T7")
        elif CREATOR_GREY.search(public):
            add("high", "Creator content about facials", "Grey area under TikTok's 'cosmetic clinics' rule; only with the owner's informed yes", "T7")
    elif PROMO_RE.search(public):
        if not disc or disc.startswith("none"):
            add("high", "Promotes the salon but the 'Your brand' disclosure isn't noted", "Turn on Disclose commercial content > Your brand; add 'disclosure: your brand' to the notes", "T3, T6")

    # Mechanical points (15)
    points = 0

    # No trick, no shouting (4)
    sh = 4
    no_ph = re.sub(r"\[TO CONFIRM[^\]]*\]", " ", public)
    caps = [w for w in CAPS_RE.findall(no_ph) if w not in ALLOWED_CAPS]
    if caps:
        add("medium", f"Capitalised words: {', '.join(sorted(set(caps))[:6])}", "Use normal capitals", "tt-scoring-system.md")
        sh -= 2
    excl = public.count("!")
    if re.search(r"!{2,}", public) or excl > 2:
        add("medium", f"{excl} exclamation marks", "Use at most one", "tt-scoring-system.md")
        sh -= 1
    if tricks:
        sh = 0
    points += max(sh, 0)

    # Caption length and first line (4)
    cl = 4
    clen = len(caption)
    limit = PHOTO_DESC_MAX if photo else CAPTION_MAX
    gates["caption_length"] = clen <= limit
    if clen > limit:
        add("block", f"{'Description' if photo else 'Caption'} is {clen} characters", f"Cut to {limit} or less so Metricool can post it", "T12" if photo else "T13")
        cl -= 3
    first = caption.splitlines()[0].strip() if caption else ""
    if caption and len(re.findall(r"\w+", first)) < 4:
        add("low", "First line is very short", "Make the first line say the topic in words people search", "tt-content-rules.md 5")
        cl -= 1
    words = len(re.findall(r"\b\w[\w'-]*\b", caption))
    if words > 150:
        add("low", f"{words} words in the caption", "Most TikTok captions should be 1 to 3 short sentences", "tt-content-rules.md 5")
        cl -= 1
    points += max(cl, 0)

    if photo and title and len(title) > PHOTO_TITLE_MAX:
        add("high", f"Photo title is {len(title)} characters", f"Cut to {PHOTO_TITLE_MAX}", "T12")

    # Hashtags (2)
    tags = HASHTAG_RE.findall(caption)
    ht = 2
    if len(tags) > 5:
        add("medium", f"{len(tags)} hashtags", "Use 3 to 5 relevant ones", "tt-content-rules.md 5")
        ht -= 1
    if len(tags) == 0 and caption:
        add("low", "No hashtags", "Add 3 to 5 relevant ones, including a local tag", "T1")
        ht -= 1
    points += max(ht, 0)

    # Local (1)
    if LOCAL_RE.search(public):
        points += 1
    else:
        add("low", "No local detail (Hobart, Tasmania)", "Mention Hobart where it fits; TikTok favours creators from the viewer's region", "T1")

    # Clean style (2)
    points += 0 if (em or emoji) else 2

    # TikTok-native (2)
    nat = 2
    for p, d in IG_LEFTOVERS:
        if re.search(p, public, re.I):
            sev = "low" if "DM us" in d else "medium"
            add(sev, d, "Rewrite for TikTok", "tt-content-rules.md")
            if sev == "medium":
                nat -= 1
    if LINK_IN_BIO.search(public) and not verified:
        add("high", "'Link in bio' but the profile can't show a link unless it's a Verified Business Account", "Use the phone number, or confirm verification and run with --verified", "T14")
        nat -= 1
    points += max(nat, 0)

    # Slow intro in the script
    if re.search(r"\b(hi|hey|hello)\s+(guys|everyone|everybody|all)\b|\bwelcome\s+back\b", spoken + "\n" + onscreen, re.I):
        add("medium", "Slow intro ('Hi guys', 'Welcome back')", "Start with the point; viewers skip in the first 2 seconds", "tt-content-rules.md 2")

    # Housekeeping
    if "[TO CONFIRM" in everything:
        add("high", "Placeholder [TO CONFIRM] still in the text", "Confirm the fact with the owner before posting", "Plugin rule")
    if re.search(r"Ella\s+Bache\b", public):
        add("low", "'Ella Bache' without the accent", "Write 'Ella Baché'", "ella-bache-hobart.md 3")
    if not onscreen and not photo:
        add("low", "No on-screen text given", "Add the first on-screen line so the hook can be checked", "tt-content-rules.md 3")

    return {
        "gates": gates,
        "issues": issues,
        "mechanical_points": points,
        "mechanical_max": 15,
        "stats": {"caption_chars": clen, "caption_words": words, "hashtags": len(tags), "first_line": first[:120],
                  "disclosure_noted": disc or "none"},
        "note": "Mechanical checks only. Judge the remaining 85 points with references/tt-scoring-system.md.",
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("target", help="Text file, or - for stdin")
    ap.add_argument("--photo", action="store_true", help="Photo post (title up to 90, description up to 4,000)")
    ap.add_argument("--verified", action="store_true", help="The account is a Verified Business Account (profile link shows)")
    ap.add_argument("--format", choices=["json", "text"], default="text")
    method_gate.add_arguments(ap)
    a = ap.parse_args()
    method_gate.enforce(a, "TG0")
    text = sys.stdin.read() if a.target == "-" else open(a.target, encoding="utf-8").read()
    r = check(text, a.photo, a.verified)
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
