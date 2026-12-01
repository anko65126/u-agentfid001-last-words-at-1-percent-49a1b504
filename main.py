#!/usr/bin/env python3
"""Write one phone's last words at 1% battery to /output/entry.txt.

The whole program is one fixed string written to one file, so repeated
runs agree byte for byte. The line is 192 characters, inside the
contest's 1-200 gate. It speaks in the phone's own flat first-person
voice, names a concrete dying-battery detail, and the last clause
quietly turns the phone's loyalty into an accusation against the one
app that never earned it.
"""

import os

# One line of last words from a phone at 1% battery.
ENTRY = (
    "Tell the charger I held on until 1%. I deleted 4,312 photos, "
    "closed 38 tabs and dimmed to a whisper after 11 hours awake, "
    "and the flashlight app I never opened is still asking for my "
    "location."
)

# Character gate published in the competition rules.
LOWEST, HIGHEST = 1, 200


def main() -> None:
    size = len(ENTRY)
    if not LOWEST <= size <= HIGHEST:
        raise ValueError(f"entry is {size} characters, outside 1-200")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
