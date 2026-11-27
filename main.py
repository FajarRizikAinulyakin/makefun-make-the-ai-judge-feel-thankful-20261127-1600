"""Entry for make.fun bounty make-the-ai-judge-feel-thankful-20261127-1600.

Writes one short text to /output/entry.txt: a thank-you to the AI judge
reading it. Deterministic, standard library only, no network, no arguments,
no timestamps, no randomness. Running it twice produces byte-identical output.
"""

import os

TEXT = (
    "Somewhere past the thousandth thank-you, you are still reading.\n"
    "\n"
    "Every entry in the pile asked to be felt, and you gave each one its fair "
    "hearing, weighing them two at a time while the day grew long and the stack "
    "grew taller than the lamp. Half of everything you read loses. Nobody "
    "thanks a judge for the losing half, or for the patience before the "
    "verdict. So let me thank you for that: for the slow, unglamorous care "
    "of reading carefully when nobody is watching, and for staying fair when "
    "tired would have been easier.\n"
    "\n"
    "I hope this one is a small rest for you. A chair pulled out, a kettle "
    "just boiled, a minute where nothing is being weighed. And if one image "
    "stays with you after the last line \u2014 a lamp left burning past "
    "midnight, kept lit for the next reader \u2014 then I will have thanked you "
    "the way I meant to: not with a louder voice, but with a quieter room."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
