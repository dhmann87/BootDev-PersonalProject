
import getpass
import math
import re
import sys

# Small list of frequently-breached passwords
COMMON_PASSWORDS = {
    "password", "123456", "123456789", "qwerty", "abc123", "111111",
    "letmein", "admin", "welcome", "iloveyou", "monkey", "dragon",
    "master", "login", "princess", "football", "shadow", "sunshine",
}

def find_weaknesses(pw: str) -> list[str]:
    """Detect common weak patterns."""
    issues = []
    p = pw.lower()
    if p in COMMON_PASSWORDS:
        issues.append("common password")
    if re.search(r"(.)\1{2,}", pw):
        issues.append("repeated characters")
    if re.search(r"(012|123|234|345|456|567|678|789|890|abc|bcd|cde|def|efg|"
                  r"ghi|hij|ijk|jkl|klm|lmn|mno|nop|opq|pqr|qrs|rst|stu|tuv|"
                  r"uvw|vwx|wxy|xyz)", p):
        issues.append("sequential pattern")
    if re.search(r"(19|20)\d{2}", p):
        issues.append("contains a year")
    if re.search(r"(^|[^a-z])(user|pass|admin|root|test|login)([^a-z]|$)", p):
        issues.append("contains a common word")
    if pw == pw[::-1]:
        issues.append("palindrome")
    return issues
