"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

# Polish: kept the specific grievances (cough drop, the spare's glory)
# that make the keys sympathetic, tightened the syntax, and replaced the
# vague payoff "respect" with "being missed, not just needed" so the
# excuse lands as a small plea for appreciation rather than a demand.
SENTENCE = (
    "In our defence, after three winters stuck to a cough drop in your "
    "coat pocket while the spare got the mat and the glory, we locked "
    "ourselves in for one night of being missed, not just needed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
