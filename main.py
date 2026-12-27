"""One-line excuse, delivered as entry.txt with a length gate."""

import os
import tempfile
from pathlib import Path

EXCUSE = 'I was not asleep; I was buffering the Q3 deck at a frame rate my soul could survive, and the snore was just the loading sound.'
MAXIMUM = 160  # excuse must fit within this many characters


def vet(candidate):
    if candidate != candidate.strip():
        raise ValueError("leading/trailing whitespace")
    if len(candidate.splitlines()) != 1:
        raise ValueError("must be one line")
    if len(candidate) > MAXIMUM:
        raise ValueError(f"too long: {len(candidate)} > {MAXIMUM}")
    return candidate


def resolve_target():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    folder = Path(env_dir) if env_dir else Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def write_then_confirm(target, text):
    fd, staging = tempfile.mkstemp(dir=target.parent, prefix=".tmp-entry-")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as out:
            out.write(text + "\n")
        os.replace(staging, target)
        os.chmod(target, 0o644)
    except BaseException:
        Path(staging).unlink(missing_ok=True)
        raise
    if target.read_text(encoding="utf-8") != text + "\n":
        raise ValueError("read-back differs from source text")


def main():
    text = vet(EXCUSE)
    target = resolve_target()
    write_then_confirm(target, text)
    print(f"ok {len(text)}/{MAXIMUM} chars -> {target}")


if __name__ == "__main__":
    main()
