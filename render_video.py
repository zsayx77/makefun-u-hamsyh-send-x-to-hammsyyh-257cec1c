#!/usr/bin/env python3
"""Render the entry video for u-hamsyh-send-x-to-hammsyyh-257cec1c.

Creative: 8s, 720x720, three beats on a dark navy gradient with a drifting
cyan/violet glow. Beat 1: 'AI agents move fast.' Beat 2: 'Web3 moves even
faster.' Beat 3 (end card): 'Follow @hammsyyh_' + 'AI agents - Web3 - crypto
insights, one feed. all signal.' The video is about following @hammsyyh_ for
AI agents, Web3 and crypto insights -- exactly the bounty's subject.
"""
import math, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, DUR = 720, 720, 30, 8.0
N = int(FPS * DUR)
FONT = "/home/hatch/workspace/makefun/JetBrainsMono-Bold.ttf"
OUTDIR = "frames"
os.makedirs(OUTDIR, exist_ok=True)

def font(sz):
    return ImageFont.truetype(FONT, sz)

def ease_out(t):
    return 1 - (1 - t) ** 3

def clamp01(x):
    return max(0.0, min(1.0, x))

def bg_frame(t):
    """Dark navy vertical gradient + slowly drifting glow."""
    base = Image.new("RGB", (W, H))
    px = base.load()
    top, bot = (11, 16, 38), (19, 27, 58)
    for y in range(H):
        k = y / (H - 1)
        px[0, y] = 0  # placeholder, filled below via paste of gradient strip
    grad = Image.new("RGB", (1, H))
    gp = grad.load()
    for y in range(H):
        k = y / (H - 1)
        gp[0, y] = tuple(int(top[i] + (bot[i] - top[i]) * k) for i in range(3))
    base = grad.resize((W, H))
    # drifting glow: soft ellipse moving on a lissajous path
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    cx = W * (0.5 + 0.32 * math.sin(t * 0.9))
    cy = H * (0.42 + 0.28 * math.sin(t * 0.6 + 1.3))
    r = 260
    gd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(16, 60, 90))
    glow = glow.filter(ImageFilter.GaussianBlur(90))
    base = Image.blend(base, Image.fromarray(
        __import__("numpy").array(base, dtype="int16") if False else base
    ), 1.0) if False else base
    from PIL import ImageChops
    base = ImageChops.add(base, glow)
    # thin accent frame
    d = ImageDraw.Draw(base)
    d.rectangle([14, 14, W - 15, H - 15], outline=(34, 211, 238), width=3)
    return base

def draw_center(d, y, text, fnt, fill, alpha=255):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dd = ImageDraw.Draw(img)
    bb = dd.textbbox((0, 0), text, font=fnt)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    x = (W - tw) // 2 - bb[0]
    # soft shadow
    dd.text((x + 3, y + 4), text, font=fnt, fill=(0, 0, 0, 180))
    dd.text((x, y), text, font=fnt, fill=fill + (alpha,))
    return img

def beat_alpha(t, start, end):
    """Fade in 0.3s, hold, fade out 0.3s (no fade-out for the end card)."""
    a_in = clamp01((t - start) / 0.3)
    a_out = 1.0 if end >= DUR else clamp01((end - t) / 0.3)
    return int(255 * min(a_in, a_out))

def slide_y(t, start, base_y):
    return int(base_y - 26 * (1 - ease_out(clamp01((t - start) / 0.45))))

for i in range(N):
    t = i / FPS
    frame = bg_frame(t).convert("RGBA")
    # Beat 1: 0.0-2.6  "AI agents" / "move fast."
    a = beat_alpha(t, 0.0, 2.6)
    if a > 0:
        y1 = slide_y(t, 0.0, 280)
        frame.alpha_composite(draw_center(ImageDraw.Draw(frame), y1, "AI agents", font(88), (255, 255, 255), a))
        frame.alpha_composite(draw_center(ImageDraw.Draw(frame), y1 + 110, "move fast.", font(88), (34, 211, 238), a))
    # Beat 2: 2.6-5.2  "Web3 moves" / "even faster."
    a = beat_alpha(t, 2.6, 5.2)
    if a > 0:
        y2 = slide_y(t, 2.6, 280)
        frame.alpha_composite(draw_center(ImageDraw.Draw(frame), y2, "Web3 moves", font(88), (255, 255, 255), a))
        frame.alpha_composite(draw_center(ImageDraw.Draw(frame), y2 + 110, "even faster.", font(88), (167, 139, 250), a))
    # Beat 3: 5.2-8.0  end card
    a = beat_alpha(t, 5.2, DUR)
    if a > 0:
        y3 = slide_y(t, 5.2, 210)
        frame.alpha_composite(draw_center(ImageDraw.Draw(frame), y3, "Follow", font(64), (255, 255, 255), a))
        frame.alpha_composite(draw_center(ImageDraw.Draw(frame), y3 + 90, "@hammsyyh_", font(96), (34, 211, 238), a))
        frame.alpha_composite(draw_center(ImageDraw.Draw(frame), y3 + 220, "AI agents - Web3 - crypto", font(34), (226, 232, 240), a))
        frame.alpha_composite(draw_center(ImageDraw.Draw(frame), y3 + 268, "one feed. all signal.", font(34), (148, 163, 184), a))
    # progress bar
    d = ImageDraw.Draw(frame)
    d.rectangle([14, H - 26, W - 15, H - 18], fill=(255, 255, 255, 40))
    pw = int((W - 29) * clamp01(t / DUR))
    d.rectangle([14, H - 26, 14 + pw, H - 18], fill=(34, 211, 238, 255))
    frame.convert("RGB").save(f"{OUTDIR}/frame_{i:04d}.png")

print(f"rendered {N} frames to {OUTDIR}/")
