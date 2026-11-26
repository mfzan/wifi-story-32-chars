"""Tell a Whole Story in 32 Characters -- make.fun entry.

The entry is a single Wi-Fi network name. The twist: the SSID is the
router's resignation letter. It has quit its job and moved out -- not
with a rant, but with the polite, devastating line every boss dreads:
the neighbours pay better. One line carries the whole story: a
character (the router), a situation (it quit), a cause (better pay
next door) and an ending (it is gone; go ask the neighbours).

The program writes that name to /output/entry.txt and then reads it
back to prove the file on disk is exactly the name, valid UTF-8, a
single non-blank line of at most 32 characters.
"""

import os
import sys

# The entry: the router's resignation letter, 27 characters.
# "IQuit." -- it has resigned. "TheNeighborsPayBetter" -- why it left,
# and where it went. A passer-by reading a phone's network list gets
# the joke on the first read and the whole story in one breath.
SSID = "IQuit.TheNeighborsPayBetter"

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 32


def validate(text):
    """Check the entry the way the gate does: UTF-8, 1-32 chars,
    a single line, and not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Round-trip through UTF-8 so a bad encoding fails loudly here.
    text.encode("utf-8")
    return True


def main():
    os.umask(0o022)
    validate(SSID)

    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SSID)
    # World-readable so the grader (another user) can collect it,
    # and prove it: mode must be exactly 0644, not just close.
    os.chmod(OUTPUT_PATH, 0o644)
    mode = os.stat(OUTPUT_PATH).st_mode & 0o777
    if mode != 0o644:
        raise ValueError("entry file mode is %o, expected 644" % mode)

    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != SSID:
        raise ValueError("read-back mismatch: %r != %r" % (written, SSID))
    validate(written)

    print("Wrote %d-character entry to %s: %s" % (len(SSID), OUTPUT_PATH, SSID))
    return 0


if __name__ == "__main__":
    sys.exit(main())
