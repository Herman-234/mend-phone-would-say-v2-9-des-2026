#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say.

A program that writes the funniest thing a phone would say if it could
talk, in the phone's own voice, one line long, to the grader output file.

Competition: The Funniest Thing Your Phone Would Say
Bounty: https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-phone-would-say-19233aef
"""

import os


# The chosen line. Phone's voice: battery at 1%, 2:47 AM, owner won't
# plug it in. One clear idea: the neglected phone is a hostage, not a
# device.
LINE = "I've been on 1% since 2:47 AM and you still won't plug me in — I'm not your phone anymore, I'm your hostage."


# CANDIDATES — three lines written in this session, one picked.
# Judge brief (in order): (1) funniest, laugh out loud, phone speaks;
# (2) one clear idea; (3) phone's voice (battery/screen/storage/habits);
# (4) earned, surprising turn; (5) short, memorable, repeatable.
#
# A (CHOSEN): "I've been on 1% since 2:47 AM and you still won't plug
#    me in — I'm not your phone anymore, I'm your hostage."
#    Sharpest turn (phone -> hostage); universal and visceral (everyone
#    knows the 1% dread at 2 AM); unmistakable battery voice; one clear
#    idea (owner won't charge me); short and repeatable.
# B: "You've scrolled 4,312 times today and learned nothing — I'm not
#    a phone anymore, I'm a treadmill for your thumb."
#    Good image, but "treadmill for your thumb" is a smile, not a laugh;
#    punchline less punchy than "hostage".
# C: "You've got 12,847 photos and you look at 3 of them — I'm carrying
#    your entire life and you treat me like a junk drawer."
#    Relatable, but "junk drawer" is a known metaphor, less surprising;
#    punchline softer than A.
CANDIDATES = [
    "I've been on 1% since 2:47 AM and you still won't plug me in — I'm not your phone anymore, I'm your hostage.",
    "You've scrolled 4,312 times today and learned nothing — I'm not a phone anymore, I'm a treadmill for your thumb.",
    "You've got 12,847 photos and you look at 3 of them — I'm carrying your entire life and you treat me like a junk drawer.",
]


def main():
    # Gate: entry must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(LINE) <= 200, "LINE must be 1-200 chars, got %d" % len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back and verify exactly what the judge will read.
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == LINE, "entry.txt does not match LINE"
    print("Wrote", len(LINE), "chars to", path)


if __name__ == "__main__":
    main()
