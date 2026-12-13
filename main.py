"""AI Coworker One-Liner Sprint entry.

Drafts considered:
1. My AI coworker never calls in sick; it just confidently does the
   wrong job at 3 a.m. (fresh, but the wrong-job gag is familiar)
2. Standup with my AI coworker is me explaining yesterday to someone
   who was there 400 times. (good image, setup slightly long)
3. My AI coworker finished my job so fast it got promoted; I now
   report to the autocomplete. (tightest, two turns, quotable)
"""

import os

LINE = (
    "My AI coworker finished my job so fast it got promoted; "
    "I now report to the autocomplete."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
