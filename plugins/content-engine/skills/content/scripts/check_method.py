#!/usr/bin/env python3
"""Method check for a content piece record (content-engine 5.6.0).

Reads a piece record (see references/piece-record.md) and prints PASS, or
BLOCKED with one line per problem. Exit code 0 = PASS, 1 = BLOCKED, 2 = the
record could not be read.

Usage:
    python3 check_method.py <record.md> [--today DD/MM/YYYY] [--json]

The scoring scripts import check_record() and refuse to score a piece that
does not pass (gate 0).
"""
import argparse
import json
import re
import sys
from datetime import date, datetime

REQUIRED = [
    "piece", "campaign", "campaign_pieces", "campaign_approved_on", "campaign_link", "audience",
    "audience_job", "narrator", "channels", "card_a", "card_a_researched_on",
    "objections_answered", "card_b", "card_c", "card_d", "lens_who",
    "lens_world", "lens_arc", "lens_shape", "lens_job", "lens_ship",
    "map_job", "map_objections", "starting_text", "measure", "baseline",
]
OPTIONAL = ["cluster", "codes_used", "flags_cleared"]  # 5.1.0: checked when present
JOBS = {"discovery", "branding", "conversion", "obsession", "operational"}
MAY_BE_MISSING = {"card_c", "baseline", "narrator"}
OPERATIONAL_NA = {"campaign_pieces", "campaign_approved_on", "campaign_link", "card_a",
                  "card_a_researched_on", "card_b", "map_job", "map_objections"}
STANDALONE_NA = OPERATIONAL_NA | {"card_c", "card_d", "cluster", "codes_used", "flags_cleared",
                                  "objections_answered", "lens_who", "lens_world", "lens_arc",
                                  "lens_shape", "lens_job", "lens_ship"}  # 5.6.0
CAMPAIGN_JOBS = JOBS - {"operational"}
CARD_A_MAX_DAYS = 90
MISSING_MARKERS = ("not found", "[to confirm]", "to confirm")


def parse_record(text):
    """Return {key: value} from 'key: value' lines (first occurrence wins)."""
    fields = {}
    for line in text.splitlines():
        m = re.match(r"^\s*([a-z_]+)\s*:\s*(.*?)\s*$", line)
        if m and (m.group(1) in REQUIRED or m.group(1) in OPTIONAL) and m.group(1) not in fields:
            fields[m.group(1)] = m.group(2)
    return fields


def parse_date(value):
    m = re.search(r"(\d{1,2})/(\d{1,2})/(\d{4})", value or "")
    if not m:
        return None
    try:
        return date(int(m.group(3)), int(m.group(2)), int(m.group(1)))
    except ValueError:
        return None


def numbers(value):
    return {int(n) for n in re.findall(r"\b(10|[1-9])\b", value or "")}


def is_missing(value):
    v = (value or "").strip().lower()
    return v == "" or v.startswith(MISSING_MARKERS) or v in {"-", "tbc", "?"} \
        or (v.startswith("<") and v.endswith(">"))


def is_na(value):
    return (value or "").strip().lower().startswith("n/a")


def check_standalone(f, job):
    """A standalone post (5.6.0): no campaign, cards or cluster; the hub fields still apply."""
    problems = []
    if job not in CAMPAIGN_JOBS:
        problems.append("audience_job: a standalone post is Discovery, Branding, Conversion or Obsession "
                        "(an operational notice uses campaign: OPERATIONAL)")
    for key in REQUIRED:
        value = f[key]
        if key in STANDALONE_NA and (is_na(value) or (key == "card_c" and value.strip().lower().startswith("no story"))):
            continue
        if key == "starting_text":
            if is_missing(value):
                problems.append("starting_text: write 'none' or name the existing text it starts from")
            continue
        if is_missing(value) and key not in MAY_BE_MISSING:
            problems.append(f"{key}: empty, a placeholder, or NOT FOUND (only card_c, baseline and narrator may be)")
    if "n/a" in f["narrator"].lower():
        problems.append("narrator: name who it is told by (the salon, the owner or a therapist who has agreed)")
    if "[to confirm]" in f["narrator"].lower():
        problems.append("narrator: still [TO CONFIRM]; the post cannot go to the approver until the narrator has agreed")
    lj = f["lens_job"].strip().lower()
    if not is_na(lj) and job in JOBS and job not in lj:
        problems.append("lens_job: should name the same audience job as audience_job")
    other_spokes = ("growth system", "growth review", "growth sprint", "quarterly sprint",
                    "client path stage", "seo report", "search console report", "ad results")
    for key, value in f.items():
        hit = next((w for w in other_spokes if w in value.lower()), None)
        if hit:
            problems.append(f"{key}: cites '{hit}', another spoke's output. Content reads only the hub")
    return problems


def check_record(text, today=None):
    """Return a list of problems. An empty list means PASS."""
    today = today or date.today()
    f = parse_record(text)
    problems = []

    for key in REQUIRED:
        if key not in f:
            problems.append(f"{key}: missing from the record")
    if problems:
        return problems

    job = f["audience_job"].strip().lower()
    if job not in JOBS:
        problems.append("audience_job: must be Discovery, Branding, Conversion, Obsession or Operational")
    operational = job == "operational" or f["campaign"].strip().upper() == "OPERATIONAL"
    if operational and job != "operational":
        problems.append("campaign is OPERATIONAL but audience_job is not Operational")
    standalone = f["campaign"].strip().upper() == "STANDALONE"  # 5.6.0: the person's choice, no campaign
    if standalone:
        return check_standalone(f, job)

    for key in REQUIRED:
        value = f[key]
        if operational and key in OPERATIONAL_NA and is_na(value):
            continue
        if key == "card_d" and is_na(value):
            continue  # checked below against the job
        if key == "card_c" and value.strip().lower().startswith("no story"):
            continue
        if is_missing(value) and key not in MAY_BE_MISSING:
            problems.append(f"{key}: empty, a placeholder, or NOT FOUND (only card_c, baseline and narrator may be)")
        if is_na(value) and not operational and key in OPERATIONAL_NA:
            problems.append(f"{key}: n/a is only allowed for operational pieces")

    if f["starting_text"].strip().lower() != "none":
        problems.append("starting_text: must be 'none'. An old draft or pasted idea goes into Card A as research, never in as the starting text")

    if not operational:
        approved = parse_date(f["campaign_approved_on"])
        if "with the words" in f["campaign_approved_on"].lower():
            problems.append("campaign_approved_on: no combined tick. Even a one-post campaign needs the plan approved (a DD/MM/YYYY date) before the words are written")
        elif not approved:
            problems.append("campaign_approved_on: no DD/MM/YYYY date: the plan needs the approver's yes before any piece is written")
        elif approved > today:
            problems.append("campaign_approved_on: date is in the future")
        researched = parse_date(f["card_a_researched_on"])
        if not researched:
            problems.append("card_a_researched_on: no DD/MM/YYYY date")
        elif (today - researched).days > CARD_A_MAX_DAYS:
            problems.append(f"card_a: researched {(today - researched).days} days ago (over {CARD_A_MAX_DAYS}); re-check Card A first")
        if job == "conversion" and (is_na(f["card_d"]) or is_missing(f["card_d"])):
            problems.append("card_d: a Conversion piece (anything asking to book or buy, every offer) needs Card D")
        if job != "conversion" and not is_na(f["card_d"]) and not is_missing(f["card_d"]):
            pass  # a close on a non-sales piece is allowed but unusual; the lens ship check covers it
        mj = f["map_job"].strip().lower()
        if mj and not is_na(mj) and mj != job:
            problems.append(f"map_job: the content map gives this piece '{f['map_job']}', the record says '{f['audience_job']}'")
        missing_obj = numbers(f["map_objections"]) - numbers(f["objections_answered"])
        if missing_obj:
            problems.append("objections_answered: the content map asks this piece to answer " +
                            ", ".join(str(n) for n in sorted(missing_obj)) + " as well")
    other_spokes = ("growth system", "growth review", "growth sprint", "quarterly sprint",
                    "client path stage", "seo report", "search console report", "ad results")
    for key, value in f.items():
        hit = next((w for w in other_spokes if w in value.lower()), None)
        if hit:
            problems.append(f"{key}: cites '{hit}', another spoke's output. Content reads only the hub; "
                            "if the owner decided something because of it, cite the Decisions entry instead")
    if "flags_cleared" in f and not operational:
        fc = f["flags_cleared"].strip().lower()
        if not (fc.startswith("yes") or fc.startswith("none")):
            problems.append("flags_cleared: every stage 1 flag on the codes used must be cleared (write 'yes: how') or 'none'")
    for key in ("cluster", "codes_used"):
        if key in f and not operational and (is_missing(f[key]) or is_na(f[key])):
            problems.append(f"{key}: name the approved cluster and the stage 1 codes this piece uses")
    if not numbers(f["objections_answered"]):
        problems.append("objections_answered: name at least one objection by number (1 to 10)")
    lj = f["lens_job"].strip().lower()
    if job in JOBS and job not in lj:
        problems.append("lens_job: should name the same audience job as audience_job")
    if not operational and "[to confirm]" in f["narrator"].lower():
        problems.append("narrator: still [TO CONFIRM]; the piece can be drafted but cannot go to the owner until the narrator has agreed")
    return problems


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("record")
    ap.add_argument("--today", help="DD/MM/YYYY (default: today)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    try:
        text = open(a.record, encoding="utf-8").read()
    except OSError as e:
        print(f"BLOCKED: cannot read the record ({e})")
        return 2
    today = None
    if a.today:
        today = datetime.strptime(a.today, "%d/%m/%Y").date()
    problems = check_record(text, today)
    if a.json:
        print(json.dumps({"pass": not problems, "problems": problems}, indent=2))
    elif problems:
        print("BLOCKED: the method check failed. Fix these, then run it again:")
        for p in problems:
            print(f"- {p}")
    else:
        f = parse_record(text)
        if f.get("campaign", "").strip().upper() == "STANDALONE":
            print("PASS: the standalone post's record is complete (no campaign; the approver still says yes before it goes out).")
        else:
            print("PASS: the piece record is complete" + ("" if "operational" in f.get("audience_job", "").lower() else " and the campaign is approved") + ".")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
