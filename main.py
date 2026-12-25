#!/usr/bin/env python3
"""Write the two-line image-prompt entry to /output/entry.txt.

Line 1 is a reusable prompt template (107 chars): fixed camera height,
film stock, light source and backdrop, so it can be pointed at any
subject. Line 2 names the one concrete visual detail the prompt forces.
The whole file is 136 characters plus a trailing newline, inside the
1-140 character gate, and contains no generic quality words.
"""
import os
import tempfile

PROMPT = (
    "35mm photo at eye level, any subject, soft window light, plain wall, "
    "diagonal window-frame shadow across it"
)
DETAIL = "diagonal window-frame shadow"
ENTRY = PROMPT + "\n" + DETAIL + "\n"

BANNED = ("beautiful", "stunning", "realistic", "highly detailed", "8k",
          "masterpiece")


def check(entry: str) -> None:
    lines = entry.rstrip("\n").split("\n")
    assert len(lines) == 2, "entry must be exactly two lines"
    assert len(lines[0]) <= 140, "prompt line exceeds 140 characters"
    assert 1 <= len(entry) <= 140, "whole file must fit the 140-char gate"
    assert lines[1] in lines[0], "named detail must be forced by the prompt"
    lowered = entry.lower()
    assert not any(word in lowered for word in BANNED), "generic quality word"


def main() -> None:
    check(ENTRY)
    data = ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir="/output", prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
            fh.flush()
            os.fsync(fh.fileno())
        os.chmod(tmp, 0o644)
        os.replace(tmp, "/output/entry.txt")
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise
    with open("/output/entry.txt", "rb") as fh:
        assert fh.read() == data, "read-back mismatch"


if __name__ == "__main__":
    main()
