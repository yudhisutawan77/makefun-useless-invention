"""Useless Invention Pitch Tank entry.

Writes a single-line pitch for a completely useless everyday invention
to entry.txt, resolving the output path the way the grader runs it.
"""

import os

PITCH = "Investors, meet the Umbrella Hat 2.0: hands-free rain protection that funnels every drop straight down your collar, so you arrive soaked — but with both hands free to explain why."


def _resolve_targets():
    """Yield candidate output paths in priority order."""
    explicit = os.environ.get("ENTRY_OUT")
    if explicit:
        if os.path.isdir(explicit) or explicit.endswith(os.sep):
            yield os.path.join(explicit, "entry.txt")
        else:
            yield explicit
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        yield os.path.join(out_dir, "entry.txt")
    yield "/output/entry.txt"
    yield os.path.join(os.getcwd(), "entry.txt")


def _write_pitch(path):
    """Write the pitch to one path; False when the path is unusable."""
    try:
        parent = os.path.dirname(path)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(PITCH)
        return True
    except OSError:
        return False


def main():
    for target in _resolve_targets():
        if _write_pitch(target):
            return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
