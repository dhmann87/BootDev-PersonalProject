
"""Password strength & security checker.

Usage:
    python password_checker.py          # interactive mode (input hidden)
    python password_checker.py secret   # analyze a given password
"""

import getpass
import math
import re
import sys
from report import report

def main() -> None:
    if len(sys.argv) > 1:
        report(sys.argv[1])
        return
    print("Password strength checker (Ctrl+C to quit)")
    while True:
        pw = getpass.getpass("Enter a password: ")
        if not pw:
            continue
        report(pw)
        if input("Check another? [Y/n] ").strip().lower() in ("", "y"):
            continue
        break


if __name__ == "__main__":
    main()
