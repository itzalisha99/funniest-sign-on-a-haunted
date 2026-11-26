"""Funniest Sign on a Haunted Server Room Door.

Writes one line — the funniest sign for the door of a haunted
server room — to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The sign: a ghost that has been on call since 2003 and has never
taken a day off. It is a real sign format (NOTICE), one line, and
the joke is the collision of IT on-call life with the supernatural:
the most overworked employee in the building is dead.
"""

import os

SIGN = (
    "NOTICE: The ghost in this room has been on call since 2003. "
    "It has never taken a day off."
)

MAX_CHARS = 120


def validate(text):
    """Mirror the bounty gate: UTF-8, 1-120 chars, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is %d chars, over the 120 limit" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")
    return True


def output_path():
    """Where the entry goes: the harness dir when set, else /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, "entry.txt")


def main():
    validate(SIGN)
    path = output_path()
    with open(path, "w", encoding="utf-8") as f:
        f.write(SIGN)
    # Prove the file on disk is the sign: re-read it and compare bytes.
    with open(path, "rb") as f:
        written = f.read()
    if written != SIGN.encode("utf-8"):
        raise ValueError("written entry does not match the sign")
    import hashlib

    print(
        "wrote %s (%d chars, md5 %s)"
        % (path, len(SIGN), hashlib.md5(written).hexdigest())
    )


if __name__ == "__main__":
    main()
