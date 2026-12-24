# Airtype

Can a Wi-Fi channel change detector ignore a power adjustment but notice a
sustained change in the relative strengths of different subcarriers?

Run `python3 airtype.py` and `python3 -m unittest` (Python 3.10+, no packages).
`detect` consumes offline magnitude frames, calibrates on a known quiet
interval and compares each band to its own baseline. Subtracting the median
ratio suppresses common gain shifts. Three consecutive high scores confirm
a change; a missing signal breaks the streak.

The fixtures are synthetic, not RF measurements. This detects neither a
person nor a particular gesture. No network access, device capture or
identification. Future evaluation should use opt-in gesture datasets with
room-level holdouts and explicit no-gesture periods.
