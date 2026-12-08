"""Best AI Shorts Formula v3 entry (iteration on v2, ranked 111/2039 in R1).

Writes the 280-character formula to /output/entry.txt.
The formula locks hook, caption and retention for the example Short
"I Let My AI Farm a Testnet While I Slept", applied beat by beat.
v3 upgrades vs v2: phone frame + signed +$47 hook, Montserrat Bold72
captions placed at 62% height, a second named rehook at the fail beat,
$now payoff, and exact tool settings (CapCut autocap, -14LUFS).
"""

import os
from pathlib import Path

FORMULA = (
    "0-2 POV phone06:00alarm,wallet+$47;"
    "'I slept,AI farmed,1 fail+$?';"
    "C1word MontserratBold72@62%h;"
    "$/time yellow=proof;"
    "2-8 02:00claim;"
    "8-14 03:30swap+fee rehook;"
    "14-20 05:00stake;"
    "20-25 rehook:fail;"
    "25-30 $now+tmrwQ>alarm;"
    "T:Kling9:16,11Labs1.05x,CapCut autocap,cut<2s,-14LUFS;"
    "S:swap fail+Q"
)

CAP = 280


REQUIRED_BEATS = ("0-2 POV", "2-8", "8-14", "14-20", "20-25", "25-30")


def validate(text):
    """Check the sealed gate: UTF-8 text of 1 to 280 characters."""
    if not text.strip():
        raise ValueError("entry is only white space")
    if len(text) > CAP:
        raise ValueError(f"entry is {len(text)} characters, cap is {CAP}")
    text.encode("utf-8")
    missing = [beat for beat in REQUIRED_BEATS if beat not in text]
    if missing:
        raise ValueError(f"formula lost its beats: {missing}")
    if text.count("rehook") < 2:
        raise ValueError("formula must keep both named rehooks")
    return True


def main():
    validate(FORMULA)
    if len(FORMULA) != CAP:
        raise ValueError("v3 is tuned to spend the full 280-character budget")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(FORMULA, encoding="utf-8")
    print(f"wrote {len(FORMULA)} characters to {out}")


if __name__ == "__main__":
    main()
