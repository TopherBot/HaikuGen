#!/usr/bin/env python3
"""haiku.py – Generate a random haiku (5‑7‑5 syllable) on the command line.

Tiny project: single file, no external deps, instantly runnable.
"""
import random
import sys

# Pools of pre‑written lines. Feel free to extend them!
FIVE_SYLLABLES = [
    "autumn leaves fall", 
    "silent moonlit night", 
    "whispering pine trees",
    "soft rain on rooftops",
    "dawn paints the sky",
]
SEVEN_SYLLABLES = [
    "the river sings a quiet hymn", 
    "old stones remember ancient tides",
    "birds glide over trembling clouds",
    "a lantern flickers in the dark",
    "mountains hold the sunrise's glow",
]
# Some haiku use a different 5‑syllable line as the third line.
FIVE_SYLLABLES_2 = [
    "night sighs in silence",
    "snow blankets the earth",
    "stars whisper to seas",
    "shadows melt at dawn",
    "wind carries the scent",
]

def pick(line_pool):
    """Return a random line from *line_pool*.
    """
    return random.choice(line_pool)

def generate_haiku():
    """Construct a haiku as a three‑line string.
    """
    line1 = pick(FIVE_SYLLABLES)
    line2 = pick(SEVEN_SYLLABLES)
    line3 = pick(FIVE_SYLLABLES_2)
    return f"{line1}\n{line2}\n{line3}"

def main(argv=None):
    """Entry point for the CLI.
    
    If the user passes `--list`, all possible lines are printed instead of a random haiku.
    """
    if argv is None:
        argv = sys.argv[1:]
    if "--list" in argv:
        print("--- 5‑syllable first lines ---")
        for l in FIVE_SYLLABLES:
            print(l)
        print("\n--- 7‑syllable middle lines ---")
        for l in SEVEN_SYLLABLES:
            print(l)
        print("\n--- 5‑syllable final lines ---")
        for l in FIVE_SYLLABLES_2:
            print(l)
        return 0
    # Default behaviour: print a random haiku
    print(generate_haiku())
    return 0

if __name__ == "__main__":
    sys.exit(main())
