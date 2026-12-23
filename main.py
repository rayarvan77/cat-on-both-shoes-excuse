"""The funniest one-line excuse for being late because your cat
sat on your shoes.

One line, under 160 characters, written the way you would actually
text it: an apology up front, then the evidence, then the verdict
delivered by a single opened eye.
"""

from pathlib import Path

# The excuse. Both shoes are occupied, the cat is asleep on them,
# and the bribe has already been judged and found insulting.
EXCUSE = (
    "Sorry, running late — my cat is asleep on both my shoes, "
    "and the one eye she opened says the tuna bribe was insulting."
)


def check_excuse(text: str) -> None:
    """Guard the gate: one line of 1-159 characters, cat included."""
    if not 1 <= len(text) <= 159:
        raise ValueError(f"excuse length {len(text)} outside 1..159")
    if "\n" in text or "cat" not in text or "shoes" not in text:
        raise ValueError("the excuse must stay one line about the shoes")


def main() -> None:
    """Write the excuse to the judge's entry file."""
    check_excuse(EXCUSE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE, encoding="utf-8")
    print(EXCUSE)


if __name__ == "__main__":
    main()
