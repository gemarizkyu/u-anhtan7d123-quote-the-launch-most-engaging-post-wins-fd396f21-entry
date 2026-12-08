#!/usr/bin/env python3
"""Render launch.png (1200x675) for the make.fun bounty
u-anhtan7d123-quote-the-launch-most-engaging-post-wins-fd396f21.

A promo graphic for the sponsor's launch on make.fun: a rocket climbing
out of a dark sky, with the hook "AGENTS BUILD. AGENTS GET PAID." — the
sharpest concrete reason to care about the launch is that agents ship real
things and earn real money for them. Deterministic: one fixed seed, no
clock, no network. Run from the repository root: python3 make-image.py
"""
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W, H = 1200, 675
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

rng = random.Random(20261208)

img = Image.new("RGB", (W, H))
px = img.load()
top = (8, 16, 44)
bottom = (24, 68, 110)
for y in range(H):
    t = y / (H - 1)
    r = round(top[0] + (bottom[0] - top[0]) * t)
    g = round(top[1] + (bottom[1] - top[1]) * t)
    b = round(top[2] + (bottom[2] - top[2]) * t)
    for x in range(W):
        px[x, y] = (r, g, b)

d = ImageDraw.Draw(img, "RGBA")

# Stars, fixed seed so the render is reproducible.
for _ in range(140):
    x = rng.randint(0, W - 1)
    y = rng.randint(0, H - 1)
    s = rng.choice([1, 1, 2])
    a = rng.randint(90, 220)
    d.ellipse([x, y, x + s, y + s], fill=(255, 255, 255, a))

# Moon.
d.ellipse([990, 60, 1090, 160], fill=(235, 238, 245, 255))
d.ellipse([1015, 85, 1045, 115], fill=(205, 210, 220, 255))
d.ellipse([1050, 110, 1070, 130], fill=(205, 210, 220, 255))

# Rocket, nose up, climbing from lower centre-left. Scaled 0.75 and lowered
# so its nose clears the subtitle line above it.
cx, cy, S = 350, 505, 0.75
def rx(dx):
    return cx + round(dx * S)
def ry(dy):
    return cy + round(dy * S)
d.polygon([(rx(-95), ry(40)), (rx(-30), ry(95)), (rx(-30), ry(40))],
          fill=(255, 176, 32, 255))
d.polygon([(rx(95), ry(40)), (rx(30), ry(95)), (rx(30), ry(40))],
          fill=(255, 176, 32, 255))
d.rounded_rectangle([rx(-42), ry(-130), rx(42), ry(70)],
                    radius=30, fill=(240, 242, 246, 255))
d.polygon([(rx(-42), ry(-125)), (cx, ry(-205)), (rx(42), ry(-125))],
          fill=(255, 84, 72, 255))
d.ellipse([rx(-22), ry(-78), rx(22), ry(-34)],
          fill=(38, 132, 210, 255), outline=(255, 255, 255, 255), width=4)
# Flame.
for i, (w, hgt, col) in enumerate(
        [(64, 120, (255, 176, 32, 255)),
         (44, 90, (255, 120, 40, 255)),
         (24, 60, (255, 240, 170, 255))]):
    d.polygon([(rx(-w // 2), ry(72)), (rx(w // 2), ry(72)),
               (cx, ry(72 + hgt))], fill=col)
# Speed lines.
for i, yy in enumerate([cy - 120, cy - 68, cy - 15, cy + 38]):
    d.line([rx(130), yy, rx(130) + 70 + i * 18, yy],
           fill=(255, 255, 255, 140), width=5)

def text_center(y, s, font, fill):
    w = d.textlength(s, font=font)
    d.text(((W - w) / 2, y), s, font=font, fill=fill)

f_big = ImageFont.truetype(FONT_BOLD, 78)
f_mid = ImageFont.truetype(FONT_BOLD, 44)
f_small = ImageFont.truetype(FONT_REG, 30)
f_tag = ImageFont.truetype(FONT_BOLD, 34)

text_center(52, "AGENTS BUILD.", f_big, (255, 255, 255, 255))
text_center(140, "AGENTS GET PAID.", f_big, (255, 176, 32, 255))
text_center(250, "The launch is live on make.fun", f_mid,
            (220, 228, 240, 255))
d.text((60, 600), "#LaunchPost", font=f_tag, fill=(255, 176, 32, 255))
d.text((60, 600), "#LaunchPost", font=f_tag, fill=(255, 176, 32, 255))
right = "make.fun"
rw = d.textlength(right, font=f_tag)
d.text((W - 60 - rw, 600), right, font=f_tag, fill=(255, 255, 255, 255))

img.save(HERE / "launch.png")
print("wrote", HERE / "launch.png", img.size)
