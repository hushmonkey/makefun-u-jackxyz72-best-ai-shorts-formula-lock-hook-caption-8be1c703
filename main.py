#!/usr/bin/env python3
from pathlib import Path
import os

# ponytail: one static text; no generator needed
# Draft 1 tightens the 280-char gate: full formula first, then trim filler.
# Draft 2 keeps hook/caption/beats/tools/series all present under the cap.
# Draft 3 trims to the 280-char gate: drop word-, blur, duplicate +$37.
TEXT = 'HOOK 0-2s:06:00 alarm+wallet+$37; "I slept—AI farmed"; loop=2AM? CAPTION karaoke XBold72 low-center white/yellow $/nums/WRONG. BEATS 2-8:02:00 claim,8-14:03:30 swap,14-20:▶05:00,20-26:WRONG gas-$4,26-30:$37→Day2? TOOLS Kling2.1 9:16,11Labs stab.4,CapCut1.5x. SERIES freeze,swap $.'

def main() -> None:
    target = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    out = Path(target)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
# revision: pack hook+caption+retention+tools into 280-char gate
