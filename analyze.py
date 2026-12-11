
import math
import re
import sys
from find_weakness import find_weaknesses
from entropy import entropy

def analyze(pw: str) -> tuple[int, str, list[str]]:
    """Return (score 0-100, verdict, weakness list) for a password."""
    score = 0

    # Length (up to 20 chars gives full length credit)
    score += min(len(pw), 20) * 2

    # Character-class diversity: +10 per class
    score += 10 * sum((
        bool(re.search(r"[a-z]", pw)),
        bool(re.search(r"[A-Z]", pw)),
        bool(re.search(r"\d", pw)),
        bool(re.search(r"[^a-zA-Z0-9]", pw)),
    ))

    # Entropy contribution (up to +30)
    score += min(entropy(pw) / 3, 30)

    # Penalize predictable patterns
    score -= 25 * len(find_weaknesses(pw))

    score = max(0, min(100, int(score)))
    verdict = ("STRONG" if score >= 80 else
               "MODERATE" if score >= 55 else
               "WEAK" if score >= 30 else
               "VERY WEAK")
    return score, verdict, find_weaknesses(pw)
