#!/usr/bin/env python3
"""Flesch-Kincaid grade level for headline drafts (no installs needed).
Usage: python3 readability.py "Headline one" "Headline two" ...
   or: python3 readability.py < file_with_one_line_per_draft.txt
Syllables are estimated, so treat the grade as a guide (+/- 1 grade)."""
import re, sys

def syllables(word):
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 0
    if len(w) <= 3:
        return 1
    w = re.sub(r"(?:[^laeiouy]es|[^laeiouy]ed|[^laeiouy]e)$", "", w)
    w = re.sub(r"^y", "", w)
    return max(1, len(re.findall(r"[aeiouy]{1,2}", w)))

def grade(text):
    words = re.findall(r"[A-Za-z']+", text)
    if not words:
        return 0.0
    sentences = max(1, len(re.findall(r"[.!?]+", text)) or 1)
    syl = sum(syllables(w) for w in words)
    return round(0.39 * len(words) / sentences + 11.8 * syl / len(words) - 15.59, 1)

if __name__ == "__main__":
    lines = sys.argv[1:] or [l.strip() for l in sys.stdin if l.strip()]
    for l in lines:
        print(f"grade {grade(l):>5}  words {len(l.split()):>2}  |  {l}")
