"""Reproduce all results and figures.

python code/main.py          run every section
python code/main.py 1 3      run only sections 1 and 3
"""
import sys

import section1
import section2
import section3
import section4
import section5
from common import load_data

SECTIONS = {"1": section1, "2": section2, "3": section3, "4": section4, "5": section5}


def main():
    wanted = sys.argv[1:] or list(SECTIONS)
    unknown = [s for s in wanted if s not in SECTIONS]
    if unknown:
        raise SystemExit(f"Unknown sections {unknown}, choose from {list(SECTIONS)}")
    d = load_data()
    for s in wanted:
        print(f"Section {s}")
        try:
            SECTIONS[s].run(d)
        except NotImplementedError:
            print("  not implemented yet")


if __name__ == "__main__":
    main()
