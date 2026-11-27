#!/usr/bin/env python3
"""Deliver the 26 November 2026 front page.

This entry is a single deterministic image: ``assets/entry.png`` is a
1024x1024 front page summing up the day's world news (U.S. tariff proposal
as the hero, plus seven more stories). The program's whole job is to place
an exact copy of that page where the grader looks for the entry's output.

It uses nothing but the standard library, so it runs in the grader's
bare interpreter exactly as it runs here. The destination is picked in
this order:

1. ``MAKEFUN_OUTPUT_DIR`` when it names a directory (or a path whose
   parent exists);
2. ``ENTRY_OUTPUT_DIR`` as a fallback for older harnesses;
3. the ``assets`` folder next to this file, when neither variable is set.

The copy is checked after it lands: the delivered file must be the same
size as the shipped page, otherwise the run fails loudly instead of
silently handing over a partial file.
"""

import os
import shutil
import sys

PAGE_NAME = "entry.png"
PAGE_DIRNAME = "assets"


def shipped_page():
    """Absolute path of the front-page image shipped with this repo."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, PAGE_DIRNAME, PAGE_NAME)


def output_directory():
    """Where the delivered page should go, honouring the env-var order."""
    for variable in ("MAKEFUN_OUTPUT_DIR", "ENTRY_OUTPUT_DIR"):
        value = os.environ.get(variable)
        if value:
            return value
    return os.path.dirname(shipped_page())


def place_page(source, directory):
    """Copy the page into *directory* and confirm it arrived intact."""
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, PAGE_NAME)
    shutil.copyfile(source, target)
    if os.path.getsize(target) != os.path.getsize(source):
        raise SystemExit(
            "delivered page size %d does not match shipped page size %d"
            % (os.path.getsize(target), os.path.getsize(source))
        )
    return target


def run():
    source = shipped_page()
    if not os.path.isfile(source):
        print("shipped page not found: %s" % source, file=sys.stderr)
        return 1
    delivered = place_page(source, output_directory())
    print("delivered %s" % delivered)
    return 0


if __name__ == "__main__":
    sys.exit(run())
