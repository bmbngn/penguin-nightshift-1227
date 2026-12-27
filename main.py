#!/usr/bin/env python3
"""A penguin on the night shift at a tiny lighthouse, keeping the lamp lit
for sleepy boats. Programmatic PIL illustration, 2x then down to 1024."""
import math, os, random
from PIL import Image, ImageDraw

S = 2
W = 1024 * S
random.seed(41)
img = Image.new("RGB", (W, W), (24, 38, 92))
d = ImageDraw.Draw(img, "RGBA")

def sc(v): return v * S
def box(x0, y0, x1, y1): return [sc(x0), sc(y0), sc(x1), sc(y1)]
def ell(x0, y0, x1, y1, **kw): d.ellipse(box(x0, y0, x1, y1), **kw)
def rr(x0, y0, x1, y1, r, **kw): d.rounded_rectangle(box(x0, y0, x1, y1), radius=sc(r), **kw)
def poly(pts, **kw): d.polygon([(sc(x), sc(y)) for x, y in pts], **kw)
def line(pts, fill, w): d.line([(sc(x), sc(y)) for x, y in pts], fill=fill, width=sc(w), joint="curve")
def arc(x0, y0, x1, y1, a0, a1, fill, w): d.arc(box(x0, y0, x1, y1), a0, a1, fill=fill, width=sc(w))

INK = (18, 24, 58)
# --- night sky gradient, stars, crescent moon ---
for y in range(0, 700, 4):
    t = y / 700
    d.rectangle(box(0, y, 1024, y + 4),
                fill=(int(20 + 30 * t), int(34 + 44 * t), int(92 + 60 * t)))
for _ in range(150):
    x, y = random.uniform(10, 1014), random.uniform(10, 620)
    r = random.uniform(2, 5.5)
    ell(x - r, y - r, x + r, y + r, fill=(255, 244, 200, random.randint(120, 255)))
    if r > 4.6:
        line([(x - 13, y), (x + 13, y)], (255, 244, 200, 160), 3)
        line([(x, y - 13), (x, y + 13)], (255, 244, 200, 160), 3)
ell(806, 56, 946, 196, fill=(255, 232, 160))
ell(848, 40, 972, 180, fill=(26, 42, 100))               # crescent bite
arc(806, 56, 946, 196, 60, 300, (255, 214, 120), 6)

# --- sea with moonlit wave scallops ---
d.rectangle(box(0, 690, 1024, 1024), fill=(22, 92, 140))
for row, y in enumerate(range(716, 1010, 46)):
    for x in range(-30 + (row % 2) * 44, 1040, 92):
        arc(x, y, x + 76, y + 34, 180, 360, (96, 196, 224, 200), 7)
for x, y, ln in [(120, 760, 90), (300, 820, 120), (70, 900, 110), (420, 940, 90)]:
    line([(x, y), (x + ln, y)], (255, 226, 150, 170), 8)  # warm reflections

# --- sleepy boats guided by the beam (closed-eye sails, nodding) ---
def boat(cx, cy, s, hull, sail):
    poly([(cx - 78 * s, cy), (cx + 78 * s, cy), (cx + 52 * s, cy + 42 * s),
          (cx - 52 * s, cy + 42 * s)], fill=hull, outline=INK, width=sc(6))
    line([(cx, cy), (cx, cy - 118 * s)], INK, 7)
    poly([(cx + 6 * s, cy - 112 * s), (cx + 6 * s, cy - 14 * s), (cx + 66 * s, cy - 14 * s)],
         fill=sail, outline=INK, width=sc(5))
    poly([(cx - 6 * s, cy - 96 * s), (cx - 6 * s, cy - 14 * s), (cx - 52 * s, cy - 14 * s)],
         fill=(255, 246, 224), outline=INK, width=sc(5))
    arc(cx + 18 * s, cy - 74 * s, cx + 50 * s, cy - 48 * s, 15, 165, INK, 5)  # sleepy eye
    ell(cx - 12 * s, cy - 138 * s, cx + 14 * s, cy - 112 * s, fill=(255, 196, 84),
        outline=INK, width=sc(4))                        # stern lantern
boat(196, 700, 1.0, (196, 84, 72), (255, 214, 150))
boat(372, 806, 0.72, (84, 140, 200), (255, 240, 214))
# drifting dream bubbles from the boats
for cx, cy, r in [(300, 540, 16), (338, 496, 24), (392, 438, 34)]:
    ell(cx - r, cy - r, cx + r, cy + r, outline=(200, 226, 255, 220), width=sc(5))
ell(372, 416, 414, 458, fill=(255, 232, 160, 230))
ell(388, 410, 420, 452, fill=(40, 62, 130, 230))

# --- rocky islet ---
poly([(520, 1024), (566, 842), (660, 772), (830, 756), (958, 828), (1004, 1024)],
     fill=(72, 84, 118), outline=INK, width=sc(9))
poly([(566, 842), (660, 772), (830, 756), (900, 800), (720, 852), (600, 884)],
     fill=(96, 110, 146))
for x, y in [(640, 920), (880, 930), (760, 972)]:
    arc(x - 46, y - 20, x + 46, y + 26, 180, 360, (52, 64, 96), 8)

# --- warm lamp beam sweeping left over the boats (under lighthouse) ---
poly([(742, 300), (60, 560), (60, 760), (742, 392)], fill=(255, 214, 110, 86))
poly([(742, 318), (120, 596), (120, 724), (742, 376)], fill=(255, 230, 150, 90))
ell(596, 196, 888, 496, fill=(255, 220, 130, 70))        # halo

# --- tiny lighthouse (penguin is nearly as tall: that's the gag) ---
poly([(668, 790), (692, 420), (792, 420), (816, 790)], fill=(255, 246, 232),
     outline=INK, width=sc(10))
for y0, y1 in [(470, 548), (612, 690)]:                  # red bands, tapered
    t0, t1 = (y0 - 420) / 370, (y1 - 420) / 370
    poly([(692 - 24 * t0, y0), (792 + 24 * t0, y0), (792 + 24 * t1, y1), (692 - 24 * t1, y1)],
         fill=(224, 62, 72))
rr(714, 640, 770, 790, 30, fill=(120, 72, 48), outline=INK, width=sc(8))  # door
ell(734, 706, 752, 724, fill=(255, 196, 84))
ell(720, 556, 764, 600, fill=(255, 226, 150), outline=INK, width=sc(7))   # lit window
line([(742, 556), (742, 600)], INK, 5)
# gallery + lamp room
rr(656, 392, 828, 428, 12, fill=(52, 64, 104), outline=INK, width=sc(8))
for x in range(668, 824, 26):
    line([(x, 392), (x, 356)], INK, 6)
line([(656, 358), (828, 358)], INK, 7)
rr(688, 262, 796, 394, 16, fill=(255, 226, 140), outline=INK, width=sc(9))
ell(712, 286, 772, 370, fill=(255, 246, 196))            # glowing lamp
ell(728, 302, 756, 354, fill=(255, 255, 240))
for x in (714, 742, 770):
    line([(x, 262), (x, 394)], INK, 6)
poly([(676, 266), (742, 188), (808, 266)], fill=(224, 62, 72), outline=INK, width=sc(9))
ell(726, 168, 758, 200, fill=(255, 196, 84), outline=INK, width=sc(6))

# --- penguin: huge, on a crate, polishing the lamp glass with one flipper ---
rr(470, 806, 626, 900, 14, fill=(166, 108, 64), outline=INK, width=sc(8))  # crate
line([(470, 852), (626, 852)], (130, 80, 44), 7)
line([(488, 806), (608, 900)], (130, 80, 44), 6)
# body
ell(438, 430, 652, 830, fill=(34, 44, 84), outline=INK, width=sc(10))
ell(482, 540, 612, 812, fill=(255, 250, 240))            # belly
# raised flipper reaching the lamp with a polishing cloth
poly([(612, 520), (700, 392), (736, 420), (648, 580)], fill=(34, 44, 84),
     outline=INK, width=sc(8))
ell(676, 356, 752, 432, fill=(140, 220, 240), outline=INK, width=sc(7))   # cloth
for x, y in [(700, 330), (742, 356), (668, 392)]:        # sparkle where polished
    line([(x - 16, y), (x + 16, y)], (255, 240, 180), 6)
    line([(x, y - 16), (x, y + 16)], (255, 240, 180), 6)
# other flipper holding a mug of cocoa, steam curling
poly([(452, 560), (382, 668), (420, 700), (486, 624)], fill=(34, 44, 84),
     outline=INK, width=sc(8))
rr(330, 648, 412, 726, 18, fill=(224, 62, 72), outline=INK, width=sc(8))
arc(398, 662, 452, 714, 270, 90, (224, 62, 72), 13)
ell(338, 640, 404, 668, fill=(120, 72, 48))
for dx in (352, 380):
    arc(dx - 14, 584, dx + 14, 640, 90, 300, (220, 236, 255, 220), 7)
# face: sleepy-but-determined, one eyelid drooping, beak set
ell(478, 452, 616, 592, fill=(255, 250, 240))
ell(500, 496, 534, 540, fill=(24, 30, 60))
ell(562, 496, 596, 540, fill=(24, 30, 60))
ell(508, 502, 522, 518, fill=(255, 255, 255))
ell(570, 502, 584, 518, fill=(255, 255, 255))
arc(496, 478, 540, 516, 180, 330, INK, 9)                # droopy lid L
line([(556, 486), (602, 478)], INK, 9)                   # brave brow R
poly([(522, 534), (574, 534), (548, 574)], fill=(255, 160, 52), outline=INK, width=sc(6))
ell(474, 536, 516, 570, fill=(255, 140, 150, 190))
ell(580, 536, 622, 570, fill=(255, 140, 150, 190))
# knitted night cap + scarf flying in the sea breeze
arc(452, 396, 642, 540, 180, 360, (224, 62, 72), 54)
rr(446, 452, 648, 496, 22, fill=(255, 214, 150), outline=INK, width=sc(7))
ell(620, 376, 678, 434, fill=(255, 246, 224), outline=INK, width=sc(7))   # pompom
poly([(486, 592), (610, 592), (622, 646), (474, 646)], fill=(255, 176, 66),
     outline=INK, width=sc(7))
poly([(474, 612), (356, 560), (330, 612), (462, 664)], fill=(255, 176, 66),
     outline=INK, width=sc(7))
for dy in (572, 592, 612):
    line([(338, dy), (316, dy + 8)], (255, 176, 66), 10)  # scarf fringe
# orange feet on the crate
ell(472, 792, 546, 830, fill=(255, 160, 52), outline=INK, width=sc(7))
ell(552, 792, 626, 830, fill=(255, 160, 52), outline=INK, width=sc(7))
# alarm clock + oil can on the rock: night-shift kit
ell(852, 842, 936, 926, fill=(255, 246, 224), outline=INK, width=sc(8))
line([(894, 884), (894, 858)], INK, 8); line([(894, 884), (918, 896)], INK, 8)
ell(846, 822, 886, 856, fill=(255, 196, 84), outline=INK, width=sc(6))
ell(904, 822, 944, 856, fill=(255, 196, 84), outline=INK, width=sc(6))
poly([(626, 900), (646, 838), (700, 838), (716, 900)], fill=(96, 196, 180),
     outline=INK, width=sc(7))
poly([(664, 838), (700, 796), (716, 806), (688, 844)], fill=(96, 196, 180),
     outline=INK, width=sc(6))

img = img.resize((1024, 1024), Image.LANCZOS)
out = "/output/entry.png" if os.path.isdir("/output") else os.path.join("output", "entry.png")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
img.save(out, optimize=True)
print(out, img.size, os.path.getsize(out))
