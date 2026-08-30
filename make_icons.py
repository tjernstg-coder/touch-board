"""Generate PWA icons for Touch Board. Run: python make_icons.py"""
from PIL import Image, ImageDraw, ImageFont

BG = (23, 107, 53)       # same green as the YES button
FG = (255, 255, 255)


def rounded(size, radius_frac=0.22):
    img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    r = int(size * radius_frac)
    d.rounded_rectangle([0, 0, size - 1, size - 1], radius=r, fill=BG)
    # speech-bubble glyph
    m = size * 0.20
    bub = [m, m, size - m, size - m * 1.15]
    d.rounded_rectangle(bub, radius=int(size * 0.12), fill=FG)
    tail = [(size * 0.32, size - m * 1.15),
            (size * 0.32, size - m * 0.55),
            (size * 0.50, size - m * 1.15)]
    d.polygon(tail, fill=FG)
    # three dots
    cy = (bub[1] + bub[3]) / 2
    for i, cx in enumerate((size * 0.36, size * 0.5, size * 0.64)):
        rr = size * 0.045
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=BG)
    return img


for s in (192, 512):
    rounded(s).save(f"icon-{s}.png")

# maskable: full-bleed background, glyph in the safe zone
mask = Image.new("RGBA", (512, 512), BG)
md = ImageDraw.Draw(mask)
m = 512 * 0.28
md.rounded_rectangle([m, m, 512 - m, 512 - m * 1.1], radius=40, fill=FG)
cy = 512 * 0.5
for cx in (512 * 0.38, 512 * 0.5, 512 * 0.62):
    rr = 512 * 0.035
    md.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=BG)
mask.save("icon-512-maskable.png")

# apple touch icon (no transparency, 180px)
apple = rounded(180, radius_frac=0.0).convert("RGB")
apple.save("apple-touch-icon.png")

print("icons written")
