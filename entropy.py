
import math
import re
import sys

def entropy(pw: str) -> float:
    """Estimate Shannon-style entropy: bits a random-guess attacker needs."""
    pool = 0
    if re.search(r"[a-z]", pw):
        pool += 26
    if re.search(r"[A-Z]", pw):
        pool += 26
    if re.search(r"\d", pw):
        pool += 10
    if re.search(r"[^a-zA-Z0-9]", pw):
        pool += 32
    return len(pw) * math.log2(pool) if pool else 0.0
