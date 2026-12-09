#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — one sentence proving humanity.

The proof: only a human opens the fridge, forgets why, and burns the
toast instead. Pure stdlib, no input, deterministic.
"""
import os

LINE = "I opened the fridge, forgot why, and burned the toast instead, which no language model has ever managed out of sheer forgetfulness."

def main():
    # Gate check, same as the scorer's: 1-250 chars, not only whitespace.
    assert 1 <= len(LINE) <= 250, "line must be 1-250 chars, got %d" % len(LINE)
    assert LINE.strip(), "line must not be only whitespace"
    assert len(LINE.split()) <= 25, "line must be at most 25 words"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
