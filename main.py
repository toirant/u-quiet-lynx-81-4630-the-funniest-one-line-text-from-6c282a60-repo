"""Write the cat's 3 a.m. text to /output/entry.txt.

The joke is built from a cat's very serious household accounting:
a dead moth is presented as rent, and the human landlord is judged
useless by comparison because he never brings the human anything.
"""

import os


def cat_text() -> str:
    """Return the one-line text, keeping the cat's dry, bossy voice.

    Opening with "wake up" puts the message at 3 a.m. without
    wasting characters saying so, and the shorter landlord verdict
    lands harder: the cat has paid in moths, the landlord has not.
    """
    payment = "wake up, rent's paid: one dead moth on your pillow"
    verdict = "fire the landlord, he never brings you anything"
    return f"{payment}. {verdict}"


def main() -> None:
    line = cat_text()

    # The gate allows one line of at most 120 characters. Check the
    # line here so a careless future edit fails loudly instead of
    # quietly producing an entry the judge never sees.
    if not line.strip():
        raise ValueError("the cat text must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("the cat text must be exactly one line")
    if len(line) > 120:
        raise ValueError(f"the cat text is {len(line)} characters, over 120")

    # The grader mounts /output; create it only if it is missing and
    # never remove it. Writing the line plus one trailing newline is
    # the conventional text-file shape for a single line.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")


if __name__ == "__main__":
    main()
