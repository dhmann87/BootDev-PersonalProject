
import getpass
import math
import re
import sys
from entropy import entropy
from analyze import analyze

def report(pw: str) -> None:
    score, verdict, issues = analyze(pw)

    print(f"\nPassword  : {'*' * max(len(pw), 8)}  ({len(pw)} chars)")
    print(f"Entropy   : {entropy(pw):.1f} bits")
    print(f"Score     : {score}/100  ->  {verdict}")

    for label, found in (
        ("lowercase", bool(re.search(r"[a-z]", pw))),
        ("UPPERCASE", bool(re.search(r"[A-Z]", pw))),
        ("digits", bool(re.search(r"\d", pw))),
        ("symbols", bool(re.search(r"[^a-zA-Z0-9]", pw))),
    ):
        print(f"  {'✓' if found else '✗'}  {label}")

    if issues:
        print("Weaknesses:")
        for i in issues:
            print(f"  ! {i}")
    else:
        print("Weaknesses: none detected")

    tips = {
        "VERY WEAK": "Use a long passphrase (4+ random words) with symbols.",
        "WEAK": "Add length (12+ chars) and more character classes.",
        "MODERATE": "Avoid years, keyboard runs, and common words.",
        "STRONG": "Excellent — still prefer a unique one per site (use a manager).",
    }
    print(f"Advice    : {tips[verdict]}")
