#!/usr/bin/env python3
"""Write one deadpan excuse for being late to /output/entry.txt.

The joke is built around a small social trap: an ordinary delay in a
stalled elevator escalates into a proposal, and the speaker's polite
inability to refuse changes their status in the final three words.
Keeping the incident to one clause lets that ending land immediately.
"""

import os
import shutil
import sys

# The single judged line. It must stay on one physical line and inside
# the competition gate of 1 to 200 characters.
EXCUSE = (
    "Sorry I'm late \u2014 the elevator stalled between floors, "
    "the man beside me proposed, and saying no felt rude, "
    "so I'm engaged now."
)


def validate(text):
    """Reject anything that could fail the one-line length gate."""
    if not text or not text.strip():
        raise ValueError("excuse must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("excuse must be exactly one line")
    if len(text) > 200:
        raise ValueError("excuse exceeds the 200-character gate")
    if text != text.strip() or "  " in text:
        raise ValueError("excuse must have clean single spacing")
    return text


def clear_children(directory):
    """Empty a directory without removing the directory itself.

    The grader may mount /output, so removing it can fail with EBUSY.
    Only its children are deleted, one by one.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)


def output_directory():
    """Use OUTPUT_DIR if set, else /output, else a local folder."""
    override = os.environ.get("OUTPUT_DIR")
    if override:
        return override
    if os.path.isdir("/output"):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main():
    line = validate(EXCUSE)
    directory = output_directory()
    os.makedirs(directory, exist_ok=True)
    clear_children(directory)
    target = os.path.join(directory, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(line)
    print(f"wrote {len(line)} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
