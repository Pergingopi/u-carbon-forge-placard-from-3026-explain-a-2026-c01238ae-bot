#!/usr/bin/env python3
"""Placard from 3026: a museum wall card for a 2026 junk drawer.

One deadpan sentence of year-3026 museum copy, explaining an ordinary
2026 household object -- the kitchen junk drawer -- to future
archaeologists. The program writes that sentence verbatim to
``entry.txt`` inside the output directory given on the command line
(``/output`` when no argument is supplied).

The output is fully deterministic: every run leaves the output
directory holding exactly one file with exactly the same bytes, and
that file's mode is 0644. Only the Python 3 standard library is used.

The entry has no trailing newline on purpose: the bounty scores
entries by byte count, shorter wins, so a newline would add a byte
for no benefit.
"""

import shutil
import sys
from pathlib import Path

WALL_CARD = (
    "Junk drawer: a kitchen drawer in which dead batteries, rubber bands, "
    "takeaway menus and a single key of unknown purpose were kept together, "
    "in case any of them was ever needed."
)

ENTRY_NAME = "entry.txt"
FALLBACK_OUTPUT_DIR = "/output"
ENTRY_MODE = 0o644


class PlacardWriter:
    """Writes the wall card into an output directory, deterministically."""

    def __init__(self, output_dir):
        self.output_dir = Path(output_dir)
        self.target = self.output_dir / ENTRY_NAME

    def _clear_contents(self):
        """Empty the output directory without removing the directory.

        The directory itself is never deleted, which matters when it
        is a mounted volume; nested directories are removed whole.
        """
        for child in self.output_dir.iterdir():
            if child.is_dir() and not child.is_symlink():
                shutil.rmtree(child)
            else:
                child.unlink()

    def prepare(self):
        """Create the output directory if needed, then empty it."""
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self._clear_contents()

    def write(self):
        """Write the wall card and set its mode; return the path."""
        self.target.write_text(WALL_CARD, encoding="utf-8", newline="")
        self.target.chmod(ENTRY_MODE)
        return self.target


def _output_dir_from(argv):
    """Take the output directory from the CLI, or fall back to /output."""
    return argv[1] if len(argv) > 1 else FALLBACK_OUTPUT_DIR


def main(argv):
    """Prepare the output directory, then write the placard."""
    writer = PlacardWriter(_output_dir_from(argv))
    writer.prepare()
    return writer.write()


if __name__ == "__main__":
    main(sys.argv)
