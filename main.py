"""Write the keys' one-sentence excuse to /output/entry.txt."""

import os

SENTENCE = (
    "In our defence, after three winters in your coat pocket stuck to a "
    "melted cough drop while the spare key got all the glory under the "
    "mat, we locked ourselves in for one night of respect."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
