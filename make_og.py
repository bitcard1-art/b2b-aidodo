from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os, math

W, H = 1200, 630
NAVY = (15, 23, 42)
NAVY2 = (17, 28, 49)
GOLD = (176, 131, 68)
WHITE = (255, 255, 255)
MUTED = (147, 161, 184)
LIGHT = (201, 211, 226)

BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
REG  = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

img = Image.new("RGB", (W, H), NAVY)
d = ImageDraw.Draw(img)

# --- soft glows -------------------------------------------------------------
def glow(cx, cy, r, color, alpha):
    layer = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(layer)
    steps = 26
    for i in range(steps, 0, -1):
        rr = r * i / steps
        a = int(alpha * (1 - i / steps) ** 1.6)
        gd.ellipse([cx - rr, cy - rr * 0.62, cx + rr, cy + rr * 0.62], fill=a)
    layer = layer.filter(ImageFilter.GaussianBlur(40))
    img.paste(Image.new("RGB", (W, H), color), (0, 0), layer)

glow(1060, -40, 620, (64, 96, 158), 190)
glow(60, 690, 520, (176, 131, 68), 70)

# --- faint grid -------------------------------------------------------------
grid = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(grid)
for x in range(0, W, 64):
    gd.line([(x, 0), (x, H)], fill=(255, 255, 255, 10), width=1)
for y in range(0, H, 64):
    gd.line([(0, y), (W, y)], fill=(255, 255, 255, 10), width=1)
mask = Image.new("L", (W, H), 0)
md = ImageDraw.Draw(mask)
for y in range(H):
    v = int(150 * max(0.0, 1 - y / 520))
    md.line([(0, y), (W, y)], fill=v)
img.paste(grid.convert("RGB"), (0, 0), Image.composite(mask, Image.new("L", (W, H), 0), grid.split()[3]))

# --- logo mark --------------------------------------------------------------
x0, y0, size = 80, 66, 46
d.rounded_rectangle([x0, y0, x0 + size, y0 + size], radius=10, fill=(30, 44, 71))
d.line([(x0 + 12, y0 + 34), (x0 + 23, y0 + 12), (x0 + 34, y0 + 34)], fill=WHITE, width=3, joint="curve")
d.rectangle([x0 + 31, y0 + 31, x0 + 38, y0 + 38], fill=GOLD)

f_brand = ImageFont.truetype(BOLD, 25)
f_brandsub = ImageFont.truetype(BOLD, 11)
f_eyebrow = ImageFont.truetype(BOLD, 15)
f_head = ImageFont.truetype(BOLD, 58)
f_sub = ImageFont.truetype(REG, 21)
f_foot = ImageFont.truetype(REG, 16)
f_tag = ImageFont.truetype(BOLD, 11)

d.text((x0 + size + 16, y0 + 2), "AIDODO", font=f_brand, fill=WHITE)
d.text((x0 + size + 17, y0 + 34), "GLOBAL TRADE  ·  B2B DESK", font=f_brandsub, fill=MUTED)

# --- eyebrow ----------------------------------------------------------------
ex, ey = 80, 196
d.rectangle([ex, ey - 6, ex + 26, ey - 4], fill=GOLD)
d.text((ex + 38, ey - 15), "K-BEAUTY & HEALTHCARE  B2B SOURCING DESK", font=f_eyebrow, fill=GOLD)

# --- headline ---------------------------------------------------------------
lines = ["Korean manufacturers,", "checked before", "they reach your shelf."]
ty = 246
for ln in lines:
    d.text((78, ty), ln, font=f_head, fill=WHITE)
    ty += 66

# --- subline ----------------------------------------------------------------
d.text((80, 452), "Document pack  ·  Incoterms  ·  Regulatory pre-check  ·  Provisional PI", font=f_sub, fill=LIGHT)

# --- footer rule ------------------------------------------------------------
d.rectangle([80, 522, 160, 525], fill=GOLD)
d.text((80, 546), "b2b.aidodo.kr", font=f_foot, fill=WHITE)
d.text((232, 546), "Operated by KRSYS Inc.  ·  Chairman Youngdo Lee", font=f_foot, fill=MUTED)

# --- right stamp ------------------------------------------------------------
label = "NO INVENTORY  ·  NCNDA  ·  STANDARD PI"
tw = d.textlength(label, font=f_tag)
d.text((W - 80 - tw, 549), label, font=f_tag, fill=(120, 134, 156))

os.makedirs("assets", exist_ok=True)
img.save("assets/og-b2b.jpg", quality=92, optimize=True, progressive=True)
print("saved", os.path.getsize("assets/og-b2b.jpg"), "bytes")
