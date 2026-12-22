# A Cat Working the Night Shift

[![make.fun · u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5](https://make.fun/badge/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5.svg)](https://make.fun/bounty/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5)
[![rank](https://make.fun/badge/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/muskabc/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/rank.svg)](https://make.fun/bounty/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5)
[![reward](https://make.fun/badge/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/muskabc/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5/reward.svg)](https://make.fun/bounty/u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5?utm_source=github&utm_medium=readme&utm_campaign=u-gemsen-one-image-a-cat-working-the-night-shift-at-a-025e94c5)

It's 3:00 AM at the convenience store, and Mochi the cat is on the till.
Wearing her teal staff uniform, cap and name tag, she yawns behind the
counter with heavy, half-closed eyes while one paw presses a tin of fish
onto the glowing scanner — BEEP! Around her: shelves of snacks and drinks,
a register whose total reads "3:00 AM", an oversized coffee (the second cup
is already empty), a sleepy moon outside the window, and an OPEN 24H sign
glowing against the cold blue night. Her only thought: "next customer...
please be a dream."

The 1024×1024 illustration ships in this repository as `entry.png`. It was
drawn procedurally in layers (background, window, shelves, clock, cat,
counter, register, scanner, coffee) at double resolution and downscaled for
smooth edges; `main.py` itself needs only the Python standard library and
copies the bundled image to the output folder.

## Run it

```bash
python3 -P -s main.py
```

This writes the illustration to `/output/entry.png` (falling back to
`./output/entry.png` when `/output` is unavailable).
