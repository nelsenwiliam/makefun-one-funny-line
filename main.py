"""One Funny Line -- make.fun entry (program/v1, pure stdlib).

Writes a single funny line to entry.txt. The grader runs this program
twice in a sandbox; both runs must produce byte-identical output, so the
line is a fixed constant: no randomness, no network, no clock, no input.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1 to 200
characters, not only white space. The line below is one line, well
inside that bound, and is validated before it is written.
"""

import os

LINE = (
    "My smartwatch congratulated me on 10,000 steps. "
    "I was in bed. It counted my anxiety."
)

MAX_CHARS = 200


def _validate(text):
    """The gate, enforced here too: one line, 1..MAX_CHARS chars."""
    if not isinstance(text, str):
        raise ValueError("line must be a string")
    if not text.strip():
        raise ValueError("line must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("line is %d chars, over the %d limit"
                         % (len(text), MAX_CHARS))
    text.encode("utf-8")  # must be valid UTF-8
    return text


def _output_dir():
    """First writable candidate wins: MAKEFUN_OUTPUT_DIR, /output, out/."""
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.append("/output")
    candidates.append(os.path.join(os.path.dirname(
        os.path.abspath(__file__)), "out"))
    for path in candidates:
        try:
            os.makedirs(path, exist_ok=True)
            probe = os.path.join(path, ".write-probe")
            with open(probe, "w", encoding="utf-8") as fh:
                fh.write("ok")
            os.remove(probe)
            return path
        except OSError:
            continue
    raise OSError("no writable output directory among: %s"
                  % ", ".join(candidates))


def main():
    line = _validate(LINE)
    out_dir = _output_dir()
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print("wrote %d characters to %s" % (len(line), out_path))


if __name__ == "__main__":
    main()
