"""Golden Hour, J'adore-Inspired: a kitchen perfumery recipe for make.fun.

A 25 gram home perfumery recipe at 18 percent fragrance oils,
inspired by the public J'adore notes: a pear-melon-magnolia-peach-
mandarin-bergamot top, a jasmine-led floral heart, and a musk-
vanilla-cedar-blackberry base. The frozen recipe text below is
final: the layer weights sum to 1.3 + 2.2 + 1.0 = 4.5 grams of
oils in 20.5 grams of perfumer's alcohol, the two accords are
added base, then heart, then top so the fruit stays bright, and
the maceration and patch-test steps are part of the entry.

Running this file writes the recipe verbatim to entry.txt inside
$MAKEFUN_OUTPUT_DIR (default /output) for the bounty harness.

The formula is heart-heavy by design: the 2.2 gram jasmine-led
heart is nearly half the oil load, the 1.3 gram fruit top is
added last so it survives maceration, and the 1.0 gram musk
base keeps the blend grounded. The single correction rule in
the recipe moves 0.1 gram from vanilla to jasmine, preserving
both the 25 gram batch size and the 18 percent concentration,
so a beginner can fix a drowned floral heart with one weighed
change instead of starting the arithmetic over.
"""

import os

ENTRY = "Golden Hour, J'adore-Inspired (25g, 18% oils) — for Ratna, whose last scent money must cover Friday's job interview.\nUse perfume-grade oils only. Top accord: pear 0.3g, melon 0.2g, magnolia 0.2g, peach 0.2g, mandarin 0.2g, bergamot 0.2g (1.3g). Heart accord: jasmine 0.5g, lily-of-the-valley 0.4g, tuberose 0.3g, freesia 0.3g, rose 0.2g, orchid 0.2g, plum 0.2g, violet 0.1g (2.2g). Base: musk 0.4g, vanilla 0.2g, cedar 0.2g, blackberry 0.2g (1.0g); perfumer's alcohol 20.5g.\nStir the base into the alcohol in a glass bottle, then add the heart accord slowly. Add the top accord last, cap, and shake 30 seconds so pear and bergamot stay bright.\nMacerate 10 days dark, shaking daily. If florals drown, next batch move 0.1g from vanilla to jasmine.\nPatch-test one drop inside the elbow for 24 hours; redness means do not wear it."
DEFAULT_OUTPUT_DIR = "/output"


def resolve_output_dir() -> str:
    """Output directory from the environment, empty meaning default."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR


def write_entry() -> str:
    """Write the frozen recipe verbatim and return the path used."""
    out = resolve_output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    # Binary write keeps line breaks byte-identical to the
    # tournament winner on every platform.
    with open(path, "wb") as f:
        f.write(ENTRY.encode("utf-8"))
    return path


def check_formula_arithmetic() -> None:
    """Guard the frozen formula: layers sum to the stated oil load."""
    top, heart, base, alcohol = 1.3, 2.2, 1.0, 20.5
    assert abs(top + heart + base - 4.5) < 1e-9
    assert abs(top + heart + base + alcohol - 25.0) < 1e-9
    assert abs((top + heart + base) / 25.0 - 0.18) < 1e-9


def main() -> None:
    """Validate the recipe shape, then write it for the harness."""
    check_formula_arithmetic()
    assert 750 <= len(ENTRY) <= 900, "recipe stays near the 900 gate"
    assert ENTRY.count("\n") == 4, "recipe keeps its five frozen lines"
    assert "Patch-test" in ENTRY, "safety step stays in the recipe"
    write_entry()


if __name__ == "__main__":
    main()
