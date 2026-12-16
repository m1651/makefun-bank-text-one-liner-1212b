"""2 A.M. Bank Text: One Liner entry.

Writes a single short text message, in the voice of a bank account
texting its owner right after a late-night impulse purchase, to
/output/entry.txt (1-179 characters, per the competition gate).
"""

import os

# Revised after a test run (109 chars, valid but flat ending): keep the
# alert format and specific purchase, give the account a "we" voice, and
# land on a callback -- the cat gained staff, the account did not.
MESSAGE = (
    "ALERT 2:14 AM: $219 self-cleaning litter box approved. "
    "Balance $8.06. The cat has staff now. "
    "We have $8.06, rent due Friday, and no staff."
)


def main() -> None:
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(MESSAGE)


if __name__ == "__main__":
    main()
