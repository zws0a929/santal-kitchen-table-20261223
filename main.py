#!/usr/bin/env python3
"""Santal 33 at the Kitchen Table: a beginner DIY perfume recipe.

Writes one short recipe text (at most 1000 characters) for a 100 gram
batch, inspired by the publicly known Santal 33 notes: sandalwood,
cardamom, iris, violet, ambrox, leather, papyrus and cedar.
This is an original, inspired-by home recipe, not a copy of any
commercial formula.
"""

import os
import stat
import sys

TITLE = "Kitchen-Table Santal (100 g batch)"
INTRO = "A beginner recipe inspired by Santal 33. Weigh:"

# (grams, ingredient as bought, note it supplies)
# Diluted materials are weighed as supplied, so the grams below are
# exactly what a beginner puts on the scale.
INGREDIENTS = [
    (82.0, "perfumer's alcohol", ""),
    (6.0, "sandalwood oil", ""),
    (3.0, "Atlas cedarwood oil", ""),
    (3.0, "Iso E Super", ""),
    (1.5, "ambroxan crystals", "ambrox"),
    (1.2, "beta-ionone", "violet"),
    (1.0, "cypriol oil", "papyrus"),
    (0.8, "cardamom oil", ""),
    (0.6, "orris butter 10% in DPG", "iris"),
    (0.6, "isobutyl quinoline 10% in DPG", "leather"),
    (0.3, "violet leaf 10% in DPG", ""),
]

BATCH_GRAMS = 100.0
MAX_CHARS = 1000


def ingredient_lines():
    """Format the weighed ingredient list, one material per line."""
    lines = []
    for grams, name, note in INGREDIENTS:
        suffix = f" ({note})" if note else ""
        lines.append(f"{grams:.1f} g {name}{suffix}")
    return lines


def method_lines():
    """Mixing, maceration and curing steps in beginner language."""
    return [
        "1. Add ambroxan to the alcohol in an amber bottle; stand in "
        "warm water and swirl until dissolved.",
        "2. Weigh in the rest on a 0.01 g scale, cap, shake 1 minute, "
        "label the date.",
        "3. Macerate 4 weeks cool and dark: shake daily in week 1, then "
        "twice weekly; test on paper weekly as cardamom softens into "
        "sandalwood, iris and leather.",
        "4. If cloudy, rest a week and coffee-filter into a spray "
        "bottle; cure 1 week more before wearing.",
    ]


def safety_lines():
    """Patch-test and handling warning; never skip this part."""
    return [
        "Patch test: dab inside your elbow, wait 24 hours, stop "
        "if itching, redness or burning. Avoid broken skin and eyes; "
        "flammable, keep from heat and children. Not the original.",
    ]


def build_entry():
    """Assemble the full entry text from its sections."""
    sections = [TITLE, INTRO]
    sections.extend(ingredient_lines())
    sections.append("")
    sections.extend(method_lines())
    sections.append("")
    sections.extend(safety_lines())
    return "\n".join(sections) + "\n"


def check_entry(text):
    """Fail loudly if the recipe breaks the competition limits."""
    total = sum(grams for grams, _name, _note in INGREDIENTS)
    if abs(total - BATCH_GRAMS) > 1e-9:
        raise ValueError(f"ingredients sum to {total} g, not 100 g")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit {MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry is only white space")
    required = ("sandalwood", "cardamom", "iris", "violet",
                "ambrox", "leather", "papyrus", "cedar",
                "Macerate", "Patch test")
    lowered = text.lower()
    for word in required:
        if word.lower() not in lowered:
            raise ValueError(f"entry is missing {word!r}")
    return total


def output_path():
    """Write to /output when the grader provides it, else locally."""
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.txt")
    return os.path.join(os.getcwd(), "entry.txt")


def write_entry(text, path):
    """Write UTF-8 text and make the file world-readable (0644)."""
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR
             | stat.S_IRGRP | stat.S_IROTH)


def main():
    text = build_entry()
    total = check_entry(text)
    path = output_path()
    write_entry(text, path)
    sys.stdout.write(text)
    print(f"[{len(text)} chars, {total:.1f} g total, wrote {path}]",
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
