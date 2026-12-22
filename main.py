#!/usr/bin/env python3
"""A cat working the night shift at a convenience store.

Draws an original 1024x1024 illustration entirely with Pillow shapes
(no external images or font files) and writes it to /output/entry.png,
falling back to ./output/entry.png when /output is unavailable.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFilter, ImageFont

SIZE = 1024
SS = 2  # supersampling factor, downscaled at the end for smooth edges


def s(v):
    return v * SS


def box(x0, y0, x1, y1):
    return [s(x0), s(y0), s(x1), s(y1)]


def pts(points):
    return [(s(x), s(y)) for x, y in points]


def font(size):
    try:
        return ImageFont.load_default(size=s(size))
    except TypeError:
        return ImageFont.load_default()


# Palette: warm shop light against cold night blue outside.
WALL = (250, 231, 196)
WALL_SHADE = (243, 214, 168)
NIGHT = (24, 42, 92)
NIGHT_DEEP = (15, 27, 66)
MOON = (253, 240, 180)
TEAL = (18, 148, 138)
TEAL_DARK = (10, 110, 104)
TEAL_LIGHT = (86, 199, 186)
CREAM = (255, 248, 232)
INK = (58, 44, 40)
ORANGE = (245, 156, 66)
ORANGE_DARK = (214, 116, 40)
ORANGE_LIGHT = (253, 205, 140)
PINK = (248, 150, 160)
RED = (226, 72, 72)


def ellipse(d, xy, **kw):
    d.ellipse(box(*xy), **kw)


def rrect(d, xy, radius, **kw):
    d.rounded_rectangle(box(*xy), radius=s(radius), **kw)


def rect(d, xy, **kw):
    d.rectangle(box(*xy), **kw)


def poly(d, points, **kw):
    d.polygon(pts(points), **kw)


def line(d, points, fill, width=4):
    d.line(pts(points), fill=fill, width=s(width), joint="curve")


def arc(d, xy, start, end, fill, width=5):
    d.arc(box(*xy), start=start, end=end, fill=fill, width=s(width))


def text(d, xy, string, size, fill, anchor="mm"):
    d.text((s(xy[0]), s(xy[1])), string, font=font(size), fill=fill, anchor=anchor)


def draw_background(d):
    rect(d, (0, 0, SIZE, SIZE), fill=WALL)
    # Gentle wall panels.
    for x in range(0, SIZE, 128):
        line(d, [(x, 0), (x, 720)], WALL_SHADE, 3)
    # Warm pools of light from two ceiling lamps.
    for cx in (250, 770):
        for r, col in ((210, (252, 238, 205)), (150, (254, 244, 216))):
            ellipse(d, (cx - r, -r + 40, cx + r, r + 40), fill=col)
        line(d, [(cx, 0), (cx, 46)], INK, 5)
        poly(d, [(cx - 52, 78), (cx + 52, 78), (cx + 30, 42), (cx - 30, 42)], fill=TEAL_DARK)
        ellipse(d, (cx - 34, 66, cx + 34, 92), fill=(255, 226, 140))


def draw_window(d):
    """Left window: cold blue night, moon, stars, OPEN sign."""
    rrect(d, (36, 108, 330, 470), 22, fill=TEAL_DARK)
    rrect(d, (52, 124, 314, 454), 14, fill=NIGHT)
    # Distant rooftops and lit windows.
    poly(d, [(52, 454), (52, 372), (128, 372), (128, 404), (196, 404),
             (196, 356), (262, 356), (262, 454)], fill=NIGHT_DEEP)
    for wx, wy in ((76, 392), (104, 420), (150, 422), (216, 380), (238, 414), (282, 400)):
        rect(d, (wx, wy, wx + 13, wy + 17), fill=(255, 214, 120))
    # Moon with a sleepy face, echoing the cat.
    ellipse(d, (222, 150, 298, 226), fill=MOON)
    ellipse(d, (240, 166, 258, 184), fill=(240, 220, 150))
    ellipse(d, (262, 194, 278, 210), fill=(240, 220, 150))
    arc(d, (238, 176, 256, 192), 15, 165, INK, 3)
    arc(d, (262, 176, 280, 192), 15, 165, INK, 3)
    arc(d, (250, 196, 268, 210), 20, 160, INK, 3)
    # Stars.
    for sx, sy, r in ((92, 168, 5), (150, 140, 4), (190, 206, 5), (96, 250, 4),
                      (160, 292, 5), (268, 262, 4), (120, 322, 4), (228, 318, 5)):
        poly(d, [(sx, sy - r * 2), (sx + r, sy), (sx, sy + r * 2), (sx - r, sy)],
             fill=(255, 246, 200))
    # Window cross frame.
    line(d, [(183, 124), (183, 454)], TEAL_DARK, 10)
    line(d, [(52, 289), (314, 289)], TEAL_DARK, 10)
    # Neon-style OPEN 24H sign hanging in the window.
    rrect(d, (78, 398, 288, 448), 12, fill=(20, 30, 64), outline=(255, 120, 170), width=s(4))
    text(d, (183, 424), "OPEN 24H", 30, (255, 170, 205))


def draw_shelves(d):
    """Right-hand shelves stacked with colourful snacks and drinks."""
    rrect(d, (692, 108, 988, 486), 18, fill=(255, 250, 238), outline=(214, 188, 150), width=s(4))
    snack_colours = [
        (238, 92, 92), (250, 178, 62), (92, 184, 110), (86, 156, 230),
        (190, 120, 220), (246, 120, 170), (80, 200, 200), (240, 214, 90),
    ]
    for row in range(3):
        top = 140 + row * 116
        # Products: a mix of packets, cans and bottles.
        for i in range(5):
            x = 716 + i * 54
            col = snack_colours[(row * 3 + i) % len(snack_colours)]
            kind = (row + i) % 3
            if kind == 0:  # packet
                rrect(d, (x, top, x + 42, top + 72), 7, fill=col)
                rect(d, (x, top + 26, x + 42, top + 40), fill=CREAM)
                ellipse(d, (x + 12, top + 46, x + 30, top + 64), fill=CREAM)
            elif kind == 1:  # can
                rrect(d, (x + 5, top + 8, x + 37, top + 72), 6, fill=col)
                ellipse(d, (x + 5, top + 2, x + 37, top + 16), fill=(220, 224, 228))
                rect(d, (x + 5, top + 34, x + 37, top + 46), fill=CREAM)
            else:  # bottle
                rrect(d, (x + 4, top + 22, x + 38, top + 72), 9, fill=col)
                rect(d, (x + 15, top + 8, x + 27, top + 24), fill=col)
                rrect(d, (x + 13, top, x + 29, top + 12), 3, fill=RED)
                rrect(d, (x + 10, top + 38, x + 32, top + 58), 4, fill=CREAM)
        # Shelf board and price tags.
        rect(d, (704, top + 74, 976, top + 86), fill=TEAL)
        for i in range(5):
            x = 720 + i * 54
            rrect(d, (x, top + 88, x + 34, top + 104), 3, fill=(255, 238, 170))


def draw_clock(d):
    """Wall clock above the cat, hands on three o'clock."""
    cx, cy, r = 512, 128, 56
    ellipse(d, (cx - r, cy - r, cx + r, cy + r), fill=CREAM, outline=TEAL_DARK, width=s(9))
    for hour in range(12):
        a = math.radians(hour * 30 - 90)
        inner = r - (16 if hour % 3 == 0 else 11)
        line(d, [(cx + inner * math.cos(a), cy + inner * math.sin(a)),
                 (cx + (r - 6) * math.cos(a), cy + (r - 6) * math.sin(a))], INK, 4)
    line(d, [(cx, cy), (cx, cy - 36)], INK, 8)          # minute hand up
    line(d, [(cx, cy), (cx + 40, cy)], RED, 9)           # hour hand on 3
    ellipse(d, (cx - 8, cy - 8, cx + 8, cy + 8), fill=INK)


def draw_cat_body(d):
    """Uniformed body behind the counter, name tag front and centre."""
    # Shirt.
    poly(d, [(372, 742), (388, 590), (452, 540), (572, 540), (636, 590), (652, 742)],
         fill=TEAL)
    # Collar and white placket.
    poly(d, [(452, 540), (512, 616), (572, 540), (540, 528), (512, 566), (484, 528)],
         fill=CREAM)
    rect(d, (500, 600, 524, 742), fill=CREAM)
    for by in (632, 672, 712):
        ellipse(d, (505, by, 519, by + 14), fill=TEAL_DARK)
    # Apron pocket with a pen.
    rrect(d, (548, 682, 610, 734), 8, fill=TEAL_DARK)
    line(d, [(590, 682), (600, 650)], RED, 8)
    # Name tag on the chest the reaching arm does not cover.
    rrect(d, (384, 624, 494, 674), 8, fill=CREAM, outline=TEAL_DARK, width=s(4))
    ellipse(d, (394, 640, 410, 656), fill=ORANGE)
    for tx in (392, 402, 412):
        ellipse(d, (tx, 632, tx + 8, 642), fill=ORANGE)
    text(d, (455, 650), "MOCHI", 17, INK)


def draw_cat_head(d):
    cx, cy = 512, 412
    # Ears (one flopped with tiredness).
    poly(d, [(392, 330), (368, 206), (478, 262)], fill=ORANGE)
    poly(d, [(402, 312), (390, 240), (452, 272)], fill=PINK)
    poly(d, [(632, 330), (690, 252), (560, 256)], fill=ORANGE)
    poly(d, [(622, 310), (656, 272), (580, 272)], fill=PINK)
    # Head.
    ellipse(d, (cx - 172, cy - 150, cx + 172, cy + 158), fill=ORANGE)
    # Forehead stripes.
    for dx, tilt in ((-58, -10), (0, 0), (58, 10)):
        line(d, [(cx + dx, cy - 148), (cx + dx + tilt, cy - 104)], ORANGE_DARK, 13)
    for side in (-1, 1):
        line(d, [(cx + side * 158, cy - 30), (cx + side * 122, cy - 18)], ORANGE_DARK, 11)
        line(d, [(cx + side * 160, cy + 22), (cx + side * 126, cy + 26)], ORANGE_DARK, 11)
    # Cream muzzle.
    ellipse(d, (cx - 104, cy + 34, cx + 104, cy + 150), fill=CREAM)
    # Staff cap perched between the ears.
    arc(d, (cx - 96, cy - 196, cx + 96, cy - 78), 180, 360, TEAL, 46)
    rrect(d, (cx - 118, cy - 146, cx + 118, cy - 118), 14, fill=TEAL_DARK)
    ellipse(d, (cx - 17, cy - 184, cx + 17, cy - 152), fill=CREAM)
    text(d, (cx, cy - 167), "24", 20, TEAL_DARK)
    # Sleepy half-closed eyes: heavy lids over tired slits.
    for side in (-1, 1):
        ex = cx + side * 76
        ellipse(d, (ex - 34, cy - 52, ex + 34, cy + 8), fill=CREAM)
        ellipse(d, (ex - 15, cy - 34, ex + 15, cy + 4), fill=INK)
        ellipse(d, (ex - 6, cy - 30, ex + 4, cy - 18), fill=(255, 255, 255))
        # Drooping eyelid covering the top half.
        d.pieslice(box(ex - 36, cy - 58, ex + 36, cy + 12), start=180, end=360,
                   fill=ORANGE)
        arc(d, (ex - 36, cy - 58, ex + 36, cy + 12), 180, 360, ORANGE_DARK, 6)
        line(d, [(ex - 38, cy - 24), (ex + 38, cy - 24)], ORANGE_DARK, 6)
        # Bags under the eyes.
        arc(d, (ex - 28, cy - 6, ex + 28, cy + 30), 25, 155, ORANGE_DARK, 4)
    # Blush.
    ellipse(d, (cx - 148, cy + 44, cx - 96, cy + 76), fill=PINK)
    ellipse(d, (cx + 96, cy + 44, cx + 148, cy + 76), fill=PINK)
    # Nose and a huge yawn.
    poly(d, [(cx - 17, cy + 52), (cx + 17, cy + 52), (cx, cy + 72)], fill=(232, 104, 128))
    ellipse(d, (cx - 40, cy + 78, cx + 40, cy + 146), fill=(122, 44, 52))
    ellipse(d, (cx - 26, cy + 112, cx + 26, cy + 144), fill=(240, 128, 148))
    poly(d, [(cx - 30, cy + 80), (cx - 12, cy + 80), (cx - 21, cy + 98)], fill=(255, 255, 255))
    poly(d, [(cx + 12, cy + 80), (cx + 30, cy + 80), (cx + 21, cy + 98)], fill=(255, 255, 255))
    # Whiskers drooping.
    for side in (-1, 1):
        for i, dy in enumerate((-6, 14, 34)):
            line(d, [(cx + side * 96, cy + 62 + dy),
                     (cx + side * 196, cy + 48 + dy + i * 12)], (205, 155, 105), 5)
    # One small Z escaping beside the yawn.
    text(d, (664, 512), "Z", 30, (110, 140, 210))


def draw_counter(d):
    """Counter front with convenience-store stripes."""
    poly(d, [(0, 742), (1024, 742), (1024, 1024), (0, 1024)], fill=(238, 244, 240))
    rect(d, (0, 792, 1024, 828), fill=TEAL)
    rect(d, (0, 828, 1024, 852), fill=(250, 178, 62))
    rect(d, (0, 852, 1024, 876), fill=(86, 156, 230))
    # Counter top surface.
    poly(d, [(0, 742), (70, 700), (954, 700), (1024, 742)], fill=(255, 252, 244))
    line(d, [(0, 742), (1024, 742)], (206, 196, 176), 5)
    # A poster on the counter front.
    rrect(d, (392, 896, 632, 996), 12, fill=CREAM, outline=TEAL, width=s(5))
    text(d, (512, 928), "FRESH ONIGIRI", 27, TEAL_DARK)
    # Little onigiri drawing.
    poly(d, [(512, 944), (484, 986), (540, 986)], fill=(255, 255, 255), outline=INK, width=s(3))
    rect(d, (500, 966, 524, 986), fill=(38, 64, 52))
    # Side posters: midnight milk on the left, a thank-you paw on the right.
    rrect(d, (84, 896, 300, 996), 12, fill=(230, 242, 252), outline=(86, 156, 230), width=s(5))
    text(d, (192, 924), "MIDNIGHT MILK", 23, (52, 110, 180))
    poly(d, [(176, 944), (192, 932), (208, 944), (208, 986), (176, 986)], fill=(255, 255, 255), outline=(86, 156, 230), width=s(3))
    rect(d, (176, 960, 208, 974), fill=(86, 156, 230))
    rrect(d, (724, 896, 940, 996), 12, fill=(252, 238, 240), outline=PINK, width=s(5))
    text(d, (832, 924), "THANK YOU!", 25, (196, 84, 104))
    ellipse(d, (814, 950, 850, 984), fill=ORANGE)
    for tx in (806, 826, 846):
        ellipse(d, (tx, 936, tx + 16, 954), fill=ORANGE)


def draw_counter_shadows(d):
    """Flattened contact shadows grounding the objects on the counter top.

    Drawn after the counter surface but before the register, scanner and
    cups, so each object sits in its own soft pool of shade instead of
    floating on the white top.  Two nested ellipses per object fake a
    blurred edge without needing an alpha layer.
    """
    pools = [
        (206, 726, 138, 13),   # under the till
        (814, 726, 142, 13),   # under the scanner
        (951, 726, 52, 10),    # under the big coffee
        (356, 726, 40, 9),     # under the drained cup
    ]
    for cx, cy, rx, ry in pools:
        ellipse(d, (cx - rx, cy - ry, cx + rx, cy + ry), fill=(226, 230, 220))
        ellipse(d, (cx - rx * 3 // 4, cy - ry * 2 // 3,
                    cx + rx * 3 // 4, cy + ry * 2 // 3), fill=(208, 216, 206))


def draw_register(d):
    """Till on the left of the counter, screen showing the hour."""
    rrect(d, (96, 648, 318, 724), 14, fill=(70, 82, 96))
    rrect(d, (118, 662, 296, 700), 8, fill=(52, 62, 76))
    for i in range(5):
        for j in range(2):
            rrect(d, (130 + i * 34, 668 + j * 16, 154 + i * 34, 680 + j * 16), 3,
                  fill=(170, 190, 205))
    line(d, [(150, 648), (150, 612)], (70, 82, 96), 14)
    rrect(d, (84, 496, 330, 618), 16, fill=(52, 62, 76))
    rrect(d, (100, 512, 314, 602), 10, fill=(196, 240, 214))
    text(d, (207, 542), "TOTAL", 24, TEAL_DARK)
    text(d, (207, 580), "3:00 AM", 38, INK)
    # Receipt curling out, listing one very tired purchase.
    poly(d, [(262, 496), (306, 496), (306, 444), (284, 432), (262, 444)], fill=(255, 255, 255))
    for i, w in enumerate((30, 22, 30)):
        line(d, [(270, 478 - i * 16), (270 + w, 478 - i * 16)], (180, 186, 192), 4)
    text(d, (284, 452), "zzz", 15, (150, 158, 166))


def draw_scanner_and_paw(d):
    """Scanner on the right; the cat's paw presses a fish tin onto it."""
    # Cat's outstretched arm (drawn before the scanner so the paw overlaps).
    line(d, [(612, 640), (742, 664)], ORANGE, 62)
    ellipse(d, (581, 609, 643, 671), fill=ORANGE)
    ellipse(d, (711, 633, 773, 695), fill=ORANGE)
    line(d, [(640, 624), (664, 656)], ORANGE_DARK, 10)
    line(d, [(688, 636), (710, 668)], ORANGE_DARK, 10)
    # Scanner base with glowing red glass.
    poly(d, [(692, 724), (726, 656), (902, 656), (936, 724)], fill=(70, 82, 96))
    poly(d, [(730, 700), (752, 668), (876, 668), (898, 700)], fill=(255, 92, 92))
    poly(d, [(748, 694), (762, 674), (866, 674), (880, 694)], fill=(255, 150, 140))
    # Red scan lines fanning up.
    for dx in (-46, 0, 46):
        line(d, [(814 + dx, 668), (814 + dx * 2, 596)], (255, 80, 80), 5)
    text(d, (814, 578), "BEEP!", 30, RED)
    # The fish tin being scanned, barcode facing out.
    rrect(d, (742, 598, 886, 664), 14, fill=(86, 156, 230), outline=(52, 110, 180), width=s(4))
    ellipse(d, (742, 598, 772, 664), fill=(196, 222, 248))
    # Fish silhouette on the tin.
    poly(d, [(788, 631), (818, 614), (844, 631), (818, 648)], fill=CREAM)
    poly(d, [(844, 631), (862, 618), (862, 644)], fill=CREAM)
    ellipse(d, (796, 626, 804, 634), fill=INK)
    # Barcode block.
    rrect(d, (742, 640, 800, 662), 3, fill=(255, 255, 255))
    bx = 748
    for w in (3, 2, 4, 2, 3, 5, 2, 3):
        rect(d, (bx, 644, bx + w, 658), fill=INK)
        bx += w + 3
    # Paw pressing down on the tin, toe beans visible.
    ellipse(d, (726, 606, 806, 668), fill=ORANGE)
    for tx in (738, 762, 786):
        ellipse(d, (tx, 600, tx + 20, 624), fill=ORANGE)
        ellipse(d, (tx + 5, 606, tx + 15, 618), fill=PINK)
    ellipse(d, (752, 630, 782, 656), fill=PINK)


def draw_coffee_and_extras(d):
    """Oversized coffee keeping the cashier awake, plus counter clutter."""
    # Steam curls.
    for dx in (-14, 12):
        arc(d, (936 + dx, 540, 968 + dx, 588), 270, 90, (190, 200, 208), 6)
        arc(d, (936 + dx, 500, 968 + dx, 548), 90, 270, (190, 200, 208), 6)
    poly(d, [(916, 612), (986, 612), (976, 724), (926, 724)], fill=CREAM)
    poly(d, [(920, 648), (982, 648), (978, 696), (924, 696)], fill=(196, 132, 84))
    rrect(d, (910, 594, 992, 618), 8, fill=TEAL_DARK)
    ellipse(d, (938, 662, 964, 688), fill=CREAM)
    text(d, (951, 676), "Z", 18, (140, 92, 56))
    # A second, empty cup already drained.
    poly(d, [(330, 676), (382, 676), (376, 724), (336, 724)], fill=(226, 232, 236))
    rrect(d, (326, 662, 386, 680), 6, fill=(150, 162, 172))
    # Speech bubble from the cat.
    rrect(d, (96, 238, 330, 330), 26, fill=(255, 255, 255), outline=(214, 196, 168), width=s(4))
    poly(d, [(292, 318), (356, 368), (268, 330)], fill=(255, 255, 255))
    text(d, (213, 272), "next customer...", 25, INK)
    text(d, (213, 304), "please be a dream", 22, (130, 116, 104))


def draw_vignette(img):
    """Soft warm centre with cooler, slightly darkened corners."""
    mask = Image.new("L", img.size, 0)
    md = ImageDraw.Draw(mask)
    md.ellipse(box(-260, -200, SIZE + 260, SIZE + 200), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(s(90)))
    dark = Image.new("RGB", img.size, (86, 96, 140))
    return Image.composite(img, dark, mask)


def render():
    img = Image.new("RGB", (SIZE * SS, SIZE * SS), WALL)
    d = ImageDraw.Draw(img)
    draw_background(d)
    draw_window(d)
    draw_shelves(d)
    draw_clock(d)
    draw_cat_body(d)
    draw_cat_head(d)
    draw_counter(d)
    draw_counter_shadows(d)
    draw_register(d)
    draw_scanner_and_paw(d)
    draw_coffee_and_extras(d)
    img = draw_vignette(img)
    return img.resize((SIZE, SIZE), Image.LANCZOS)


def verify_entry(path):
    """Read the written file back and enforce the entry constraints.

    Catches a truncated or mis-sized write at generation time rather than
    at scoring time: the file must reopen as a PNG, measure exactly
    SIZE x SIZE, and stay within the 1 MiB budget.  Returns its byte size.
    """
    byte_count = os.path.getsize(path)
    if byte_count > 1024 * 1024:
        raise ValueError(f"entry.png is {byte_count} bytes, over the 1 MiB limit")
    with Image.open(path) as reopened:
        reopened.verify()
    with Image.open(path) as reopened:
        if reopened.format != "PNG":
            raise ValueError(f"entry.png reopened as {reopened.format}, not PNG")
        if reopened.size != (SIZE, SIZE):
            raise ValueError(f"entry.png is {reopened.size}, expected {(SIZE, SIZE)}")
    return byte_count


def main():
    img = render()
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(".", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.png")
    img.save(path, format="PNG", optimize=True)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    byte_count = verify_entry(path)
    print(f"wrote {path} ({img.size[0]}x{img.size[1]}, {byte_count} bytes, verified)")


if __name__ == "__main__":
    main()
