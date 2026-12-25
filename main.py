#!/usr/bin/env python3
"""One Image: Dog Pretending It Never Touched the Sofa Cushion

A golden retriever sitting proudly in exploded sofa fluff, halo of innocence.
Original flat illustration drawn with Pillow shapes.
"""
import math, os, random
from PIL import Image, ImageDraw

W = H = 1024
random.seed(20261225)

def save(img):
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    img.save(os.path.join(out, "entry.png"))


def main():
    img = Image.new("RGB", (W, H), (240, 232, 214))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 700, W, H], fill=(196, 160, 120))          # floor
    for x in range(0, W, 128):
        d.line([x, 700, x - 60, H], fill=(176, 140, 100), width=4)
    # sofa, cushion torn open
    d.rounded_rectangle([90, 330, 934, 760], 60, fill=(110, 130, 160))
    d.rounded_rectangle([90, 300, 934, 470], 60, fill=(126, 148, 178))
    d.rounded_rectangle([130, 470, 500, 720], 40, fill=(96, 116, 146))
    d.rounded_rectangle([524, 470, 894, 720], 40, fill=(140, 160, 190))
    d.polygon([(560, 520), (700, 470), (860, 540), (820, 680), (620, 700)],
              fill=(70, 84, 108))                              # torn hole
    # fluff everywhere
    for _ in range(240):
        x, y = random.gauss(620, 260), random.gauss(640, 150)
        r = random.uniform(12, 42)
        d.ellipse([x - r, y - r * 0.6, x + r, y + r * 0.6], fill=(250, 248, 240))
    for _ in range(60):
        x, y = random.uniform(60, 964), random.uniform(720, 980)
        r = random.uniform(10, 30)
        d.ellipse([x - r, y - r * 0.6, x + r, y + r * 0.6], fill=(250, 248, 240))
    # golden retriever sitting proudly in the middle
    fur, cream = (232, 172, 92), (250, 226, 180)
    d.ellipse([392, 520, 632, 800], fill=fur)                  # body
    d.ellipse([452, 600, 572, 790], fill=cream)                # chest
    d.polygon([(420, 380), (360, 560), (470, 560)], fill=(205, 140, 66))   # ears
    d.polygon([(604, 380), (664, 560), (554, 560)], fill=(205, 140, 66))
    d.ellipse([412, 330, 612, 560], fill=fur)                  # head
    d.ellipse([462, 450, 562, 545], fill=cream)                # muzzle
    d.ellipse([492, 462, 532, 492], fill=(50, 38, 32))         # nose
    d.arc([482, 478, 542, 530], 15, 165, fill=(50, 38, 32), width=5)
    for sx in (-1, 1):                                         # innocent wide eyes
        cx = 512 + sx * 58
        d.ellipse([cx - 26, 408, cx + 26, 460], fill=(255, 255, 255))
        d.ellipse([cx - 12, 420, cx + 12, 448], fill=(40, 30, 25))
        d.ellipse([cx - 4, 424, cx + 6, 434], fill=(255, 255, 255))
        d.arc([cx - 34, 380, cx + 34, 420], 200, 340, fill=(160, 105, 45), width=7)
    d.ellipse([404, 760, 492, 812], fill=fur)                  # front paws
    d.ellipse([532, 760, 620, 812], fill=fur)
    for x in (436, 460, 564, 588):
        d.line([x, 782, x, 806], fill=(180, 120, 55), width=4)
    d.ellipse([472, 268, 552, 292], outline=(250, 205, 70), width=10)  # halo
    for _ in range(26):                                        # fluff on head
        x, y = random.gauss(512, 90), random.gauss(350, 40)
        r = random.uniform(8, 20)
        d.ellipse([x - r, y - r * 0.6, x + r, y + r * 0.6], fill=(250, 248, 240))
    save(img)

if __name__ == "__main__":
    main()

# Revision 2026-12-25: re-ran locally, output verified.
