"""Gate 0 shared by every scoring script (content-engine 5.0.0).

A draft is scored for delivery only with a piece record that passes
check_method.py. --audit scores existing, already-published content for an
audit; that score is labelled AUDIT ONLY and can't be used to deliver a draft.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_method import check_record  # noqa: E402

EXIT_BLOCKED = 3


def add_arguments(parser):
    parser.add_argument("--record", help="Piece record (references/piece-record.md). Required to score a draft")
    parser.add_argument("--audit", action="store_true",
                        help="Score published content for an audit only (no record; never for delivery)")


def enforce(args, gate_name="G0"):
    """Stop the script unless the method check passes (or --audit is set)."""
    if getattr(args, "audit", False):
        print(f"{gate_name}: AUDIT ONLY. This score is for reviewing published content and can't be used to deliver a draft.",
              file=sys.stderr)
        return
    if not getattr(args, "record", None):
        print(f"{gate_name} BLOCKED: no piece record. Fill references/piece-record.md for this piece, "
              f"run check_method.py on it, then score with --record <file>.")
        sys.exit(EXIT_BLOCKED)
    try:
        text = open(args.record, encoding="utf-8").read()
    except OSError as e:
        print(f"{gate_name} BLOCKED: cannot read the piece record ({e})")
        sys.exit(EXIT_BLOCKED)
    problems = check_record(text)
    if problems:
        print(f"{gate_name} BLOCKED: the method check failed, so this draft can't be scored:")
        for p in problems:
            print(f"- {p}")
        sys.exit(EXIT_BLOCKED)
    print(f"{gate_name}: method check passed ({args.record}).", file=sys.stderr)
