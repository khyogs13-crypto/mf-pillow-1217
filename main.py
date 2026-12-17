"""The Pillow's Alibi: one funny line, spoken by the pillow itself.

The pillow does not deny keeping Mara late. It presents the evidence:
214 nights of drool, 31 flips to the cold side, and the final insult of
hearing the blanket praised as "the warm one." The defence rests on a
single deadpan boundary: "I have limits."
"""

import os

LINE = (
    "Yes, I kept Mara till 8:47. She drooled on me 214 nights, "
    "flipped me to the cold side 31 times, and called the blanket "
    "'the warm one.' I have limits."
)


def main() -> None:
    # Gate: one UTF-8 line of 1 to 160 characters, not only white space.
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be blank"
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
