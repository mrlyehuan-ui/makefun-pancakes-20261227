#!/usr/bin/env python3
"""One-line pancake recipe entry for make.fun.

Ten polish rounds; includes leavening, resting time, pan temperature,
both-side timings, bubble cue, and the sacrificial first pancake.
"""
import os

ENTRY = (
    "Whisk 100g flour into 150g milk, add 50g egg, 2g salt, 10g butter, "
    "4g baking powder; rest 10min; heat pan to 190C; cook 75s until bubbles "
    "pop, flip, cook 45s; sacrifice the first pancake."
)
MAX_CHARS = 200


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    print(ENTRY)
    assert 1 <= len(ENTRY) <= MAX_CHARS
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
