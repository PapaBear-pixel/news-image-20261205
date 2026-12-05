#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (1024x1024 PNG).

Flat newspaper style: masthead with the date, one lead story with a drawn
scene, six story panels with small drawn scenes, and an also-today + markets
strip. Everything is drawn with Pillow primitives; no photos, no network.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (250, 247, 240)
INK = (26, 26, 26)
NAVY = (18, 40, 75)
RED = (192, 57, 43)
TEAL = (14, 124, 123)
GRAY = (90, 90, 90)
LIGHT = (235, 231, 222)
SKY = (135, 190, 220)
SEA = (38, 90, 130)

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(size, bold=False):
    return ImageFont.truetype(FB if bold else FR, size)


def wrap(d, text, f, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, text, f, color, width, leading=None):
    leading = leading or int(f.size * 1.28)
    for line in wrap(d, text, f, width):
        d.text((x, y), line, font=f, fill=color)
        y += leading
    return y


def panel(d, x, y, w, h, tag, tag_color, headline, body, scene):
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255), outline=(200, 196, 186), width=2)
    d.rectangle([x, y, x + w, y + 26], fill=tag_color)
    d.text((x + 10, y + 4), tag, font=font(15, True), fill=(255, 255, 255))
    scene(x + 8, y + 34, w - 16, 84)
    yy = text_block(d, x + 10, y + 126, headline, font(22, True), INK, w - 20, 26)
    text_block(d, x + 10, yy + 2, body, font(15), (60, 60, 60), w - 20, 19)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- masthead ----
d.rectangle([0, 0, W, 92], fill=NAVY)
d.text((28, 16), "THE WORLD IN ONE PAGE", font=font(46, True), fill=(255, 255, 255))
d.text((28, 66), "SATURDAY  •  5 DECEMBER 2026", font=font(22, True), fill=(255, 214, 90))
d.text((W - 268, 26), "WORLD NEWS", font=font(24, True), fill=(255, 255, 255))
d.text((W - 268, 58), "One day, one picture", font=font(16), fill=(200, 210, 225))
d.rectangle([0, 92, W, 96], fill=RED)

# ---- lead story: F-16 in the Strait of Hormuz ----
LX, LY, LW, LH = 24, 108, 976, 232
d.rectangle([LX, LY, LX + LW, LY + LH], fill=(255, 255, 255), outline=(200, 196, 186), width=2)
d.rectangle([LX, LY, LX + LW, LY + 26], fill=RED)
d.text((LX + 10, LY + 4), "TOP STORY  •  STRAIT OF HORMUZ", font=font(15, True), fill=(255, 255, 255))
sx, sy, sw, sh = LX + 10, LY + 36, 560, 186
# sky + sun + sea
for i in range(sh):
    t = i / sh
    d.line([(sx, sy + i), (sx + sw, sy + i)],
           fill=tuple(int(SKY[j] + (255 - SKY[j]) * t * 0.45) for j in range(3)))
d.ellipse([sx + 430, sy + 14, sx + 492, sy + 76], fill=(255, 190, 60))
d.rectangle([sx, sy + 118, sx + sw, sy + sh], fill=SEA)
for wx in range(0, sw, 46):
    d.arc([sx + wx, sy + 132, sx + wx + 44, sy + 168], 0, 180, fill=(255, 255, 255), width=3)
    d.arc([sx + wx + 10, sy + 158, sx + wx + 54, sy + 190], 0, 180, fill=(180, 215, 235), width=3)
# jet silhouette diving, with parachute + rescue boat
d.polygon([(sx + 150, sy + 30), (sx + 330, sy + 88), (sx + 300, sy + 96), (sx + 150, sy + 52)], fill=(40, 40, 48))
d.polygon([(sx + 240, sy + 60), (sx + 300, sy + 96), (sx + 330, sy + 88), (sx + 285, sy + 52)], fill=(40, 40, 48))
d.polygon([(sx + 150, sy + 30), (sx + 176, sy + 22), (sx + 200, sy + 42)], fill=(40, 40, 48))
d.polygon([(sx + 96, sy + 96), (sx + 128, sy + 96), (sx + 112, sy + 128)], fill=(255, 120, 40))
d.polygon([(sx + 96, sy + 96), (sx + 128, sy + 96), (sx + 112, sy + 128)], fill=(255, 120, 40))
d.arc([sx + 82, sy + 62, sx + 142, sy + 100], 180, 360, fill=(255, 255, 255), width=4)
d.line([(sx + 88, sy + 98), (sx + 104, sy + 126)], fill=(255, 255, 255), width=2)
d.line([(sx + 136, sy + 98), (sx + 120, sy + 126)], fill=(255, 255, 255), width=2)
d.rectangle([sx + 420, sy + 148, sx + 510, sy + 168], fill=(255, 90, 40))
d.rectangle([sx + 420, sy + 168, sx + 510, sy + 174], fill=(30, 30, 36))
tx = LX + 592
yy = text_block(d, tx, LY + 38, "F-16 DOWN, PILOT RESCUED", font(27, True), INK, 392, 34)
yy = text_block(d, tx, yy + 6,
           "US jet crashes near Iran; the pilot ejects off Oman and is pulled from the sea alive.",
           font(19), (60, 60, 60), 392, 25)
d.text((tx, LY + 200), "USA  •  IRAN  •  GULF", font=font(15, True), fill=RED)

# ---- story panels ----
def scene_bolton(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(214, 206, 190))
    d.polygon([(x, y + 34), (x + w // 2, y + 4), (x + w, y + 34)], fill=(120, 110, 95))
    for i in range(4):
        cx = x + 28 + i * (w - 56) // 3
        d.rectangle([cx, y + 38, cx + 18, y + h - 8], fill=(245, 242, 235))
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(120, 110, 95))


def scene_waltz(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(178, 205, 225))
    d.rectangle([x + 40, y + 52, x + w - 40, y + h - 6], fill=(255, 255, 255))
    d.ellipse([x + w // 2 - 34, y + 18, x + w // 2 + 34, y + 58], fill=(255, 255, 255))
    d.rectangle([x + w // 2 - 2, y + 2, x + w // 2 + 2, y + 22], fill=(60, 60, 60))
    d.polygon([(x + w // 2 + 2, y + 2), (x + w // 2 + 26, y + 9), (x + w // 2 + 2, y + 16)], fill=RED)
    for i in range(3):
        d.rectangle([x + 62 + i * 52, y + 66, x + 82 + i * 52, y + h - 6], fill=(90, 110, 130))


def scene_mine(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 200, 160))
    d.polygon([(x, y + h), (x + w * 0.3, y + 18), (x + w * 0.62, y + h)], fill=(150, 110, 70))
    d.polygon([(x + w * 0.45, y + h), (x + w * 0.8, y + 30), (x + w, y + h)], fill=(120, 88, 55))
    d.rectangle([x + 18, y + h - 26, x + 74, y + h - 8], fill=(200, 60, 40))
    d.rectangle([x + 26, y + h - 36, x + 66, y + h - 26], fill=(240, 240, 240))


def scene_fire(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(40, 40, 46))
    d.polygon([(x + 20, y + h), (x + 20, y + 34), (x + w - 20, y + 34), (x + w - 20, y + h)], fill=(90, 88, 92))
    d.ellipse([x + w // 2 - 52, y + 30, x + w // 2 + 52, y + h - 6], fill=(255, 120, 30))
    d.ellipse([x + w // 2 - 30, y + 52, x + w // 2 + 30, y + h - 6], fill=(255, 200, 40))
    d.ellipse([x + w // 2 - 12, y + 74, x + w // 2 + 12, y + h - 6], fill=(255, 240, 120))


def scene_kyiv(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 34, 58))
    for i, bh in enumerate([52, 78, 44, 66, 58]):
        bx = x + 12 + i * (w - 24) // 5
        d.rectangle([bx, y + h - bh, bx + (w - 40) // 5, y + h], fill=(70, 76, 110))
        for wy in range(0, bh - 12, 16):
            d.rectangle([bx + 6, y + h - bh + 6 + wy, bx + 12, y + h - bh + 12 + wy], fill=(255, 220, 120))
    d.ellipse([x + w // 2 - 26, y + 8, x + w // 2 + 26, y + 60], fill=(255, 140, 40))
    d.ellipse([x + w // 2 - 14, y + 20, x + w // 2 + 14, y + 48], fill=(255, 210, 90))


def scene_chip(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 90, 60))
    for i in range(5):
        d.line([(x + 14, y + 14 + i * 18), (x + w - 60, y + 14 + i * 18)], fill=(255, 200, 60), width=2)
        d.ellipse([x + w - 58, y + 10 + i * 18, x + w - 48, y + 20 + i * 18], fill=(255, 200, 60))
    d.rectangle([x + w - 108, y + 22, x + w - 28, y + h - 22], fill=(20, 20, 26))
    d.text((x + w - 96, y + 44), "NV", font=font(26, True), fill=(120, 220, 120))

PW, PH, GAP = 320, 232, 8
X0, YA, YB = 24, 352, 592
panel(d, X0, YA, PW, PH, "USA", NAVY, "BOLTON GETS 6 MONTHS",
      "Ex-security adviser jailed over classified files.", scene_bolton)
panel(d, X0 + PW + GAP, YA, PW, PH, "USA", NAVY, "WALTZ TO SPEAK FOR WHITE HOUSE",
      "Trump names UN envoy Mike Waltz press secretary.", scene_waltz)
panel(d, X0 + 2 * (PW + GAP), YA, PW, PH, "PAKISTAN", RED, "30 HOSTAGES AT PAKISTAN MINE",
      "Militants storm Barrick's Reko Diq site; PM vows rescue first.", scene_mine)
panel(d, X0, YB, PW, PH, "CHINA", TEAL, "26 KILLED IN TUNNEL FIRE",
      "Truck blaze in a Fujian highway tunnel kills 26.", scene_fire)
panel(d, X0 + PW + GAP, YB, PW, PH, "UKRAINE", NAVY, "KYIV HIT AS WAR GRINDS ON",
      "Russian strike kills two on Friday evening.", scene_kyiv)
panel(d, X0 + 2 * (PW + GAP), YB, PW, PH, "TECH", TEAL, "NVIDIA TRANSCRIPT OUT",
      "House releases 253 pages of Huang testimony.", scene_chip)

# ---- also today + markets ----
BY = 832
d.rectangle([24, BY, 1000, BY + 2], fill=RED)
d.text((24, BY + 10), "ALSO TODAY", font=font(17, True), fill=RED)
also_left = [
    "Russian nuclear-centre blast kills 5",
    "23 migrants dead off Tunisia, incl. 4 children",
    "Papua riots kill 62 in Indonesia",
    "Biggest wildlife crossing opens in California",
]
also_right = [
    "Putin to skip Trump-hosted G20 in Florida",
    "Cuba leaflet drop over Havana calls for votes",
    "Post-quantum alerts rattle computer security",
    "Gaza force eyed within 30–60 days",
]
yy = BY + 36
for t in also_left:
    d.text((28, yy), "•  " + t, font=font(16), fill=(40, 40, 40))
    yy += 20
yy = BY + 36
for t in also_right:
    d.text((520, yy), "•  " + t, font=font(16), fill=(40, 40, 40))
    yy += 20
d.rectangle([24, 954, 1000, 956], fill=(200, 196, 186))
d.text((24, 964), "MARKETS   S&P 500 −1.47%  •  Nasdaq −2.37%  •  Nikkei −2.70%  •  Gold $3,783 +0.33%  •  Brent $91.63",
       font=font(15, True), fill=NAVY)
d.text((24, 990), "5 December 2026  •  The world in one page  •  Every story above happened or was first reported on 5 December 2026.",
       font=font(14), fill=GRAY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
