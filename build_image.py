# Build the Dec 3, 2026 world-news summary infographic (1024x1024 PNG).
# Deterministic: same input -> same bytes (no timestamps, no randomness).
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER   = (247, 244, 236)   # off-white newsprint
INK     = (16, 35, 63)      # deep navy
NAVY    = (16, 35, 63)
RED     = (192, 57, 43)
GRAY    = (90, 100, 114)
LIGHT   = (230, 226, 216)   # hairline
WHITE   = (255, 255, 255)
CHIP = {
    "WAR IN UKRAINE": (192, 57, 43),
    "BUSINESS":       (143, 110, 0),
    "U.S. POLITICS":  (31, 78, 121),
    "ASIA":           (46, 125, 50),
    "TECH":           (106, 27, 154),
    "HEALTH":         (0, 121, 107),
}

FDIR = "/usr/share/fonts/truetype/liberation/"
def font(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)

F_TITLE   = font("LiberationSans-Bold.ttf", 62)
F_DATE    = font("LiberationSans-Regular.ttf", 26)
F_COUNT   = font("LiberationSans-Bold.ttf", 22)
F_CHIP    = font("LiberationSans-Bold.ttf", 17)
F_HERO_H  = font("LiberationSans-Bold.ttf", 41)
F_HERO_S  = font("LiberationSans-Regular.ttf", 24)
F_NUM     = font("LiberationSans-Bold.ttf", 22)
F_HEAD    = font("LiberationSans-Bold.ttf", 29)
F_SUM     = font("LiberationSans-Regular.ttf", 22)
F_FOOT    = font("LiberationSans-Regular.ttf", 18)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def text_h(fnt, n=1, lh=None):
    return int(fnt.size * (lh or 1.28)) * n

# ---------- masthead ----------
d.rectangle([0, 0, W, 148], fill=NAVY)
d.text((48, 26), "WORLD NEWS", font=F_TITLE, fill=WHITE)
d.text((48, 100), "Thursday, 3 December 2026", font=F_DATE, fill=(205, 212, 222))
# red count chip, right side
chip_txt = "6 STORIES"
cw = d.textlength(chip_txt, font=F_COUNT) + 36
d.rounded_rectangle([W - 48 - cw, 52, W - 48, 52 + 44], radius=22, fill=RED)
d.text((W - 48 - cw + 18, 62), chip_txt, font=F_COUNT, fill=WHITE)
d.rectangle([0, 148, W, 154], fill=RED)

# ---------- hero story ----------
y = 178
chip_label = "TOP STORY  ·  WAR IN UKRAINE"
chip_w = int(d.textlength(chip_label, font=F_CHIP)) + 28
d.rounded_rectangle([48, y, 48 + chip_w, y + 30], radius=15, fill=RED)
d.text((48 + 14, y + 4), chip_label, font=F_CHIP, fill=WHITE)
y += 44
hero_head = "Russian strikes kill at least 25 across Ukraine"
hl = wrap(d, hero_head, F_HERO_H, W - 96)
for line in hl:
    d.text((48, y), line, font=F_HERO_H, fill=INK)
    y += text_h(F_HERO_H)
y += 6
hero_sum = ("Missiles and drones hit Kyiv and Kharkiv; a drone damaged the German "
            "embassy. NATO warns the war risks spreading.")
sl = wrap(d, hero_sum, F_HERO_S, W - 96)
for line in sl:
    d.text((48, y), line, font=F_HERO_S, fill=GRAY)
    y += text_h(F_HERO_S)

# ---------- story rows ----------
rows = [
    ("2", "BUSINESS", "Warren Buffett dies at 96",
     "Berkshire Hathaway's investing legend dies, ending a six-decade chapter."),
    ("3", "U.S. POLITICS", "Senate votes to release Epstein files",
     "The Epstein Files Transparency Act II passes unanimously in the Senate."),
    ("4", "ASIA", "Kim Jong Un meets Xi Jinping in Beijing",
     "Pyongyang pledges closer ties with Beijing on Kim's first state visit."),
    ("5", "TECH", "Nvidia chief grilled over China chips",
     "Huang faces Congress over AI chips reaching China after closed testimony."),
    ("6", "HEALTH", "Ebola vaccine trial begins in Congo",
     "Doctors test a vaccine against a strain that has killed over 6,000 people."),
]
y = 400
ROW_H = 116
for num, cat, head, summ in rows:
    d.line([48, y, W - 48, y], fill=LIGHT, width=2)
    cy = y + 18
    # number circle
    d.ellipse([48, cy, 48 + 44, cy + 44], fill=NAVY)
    tw = d.textlength(num, font=F_NUM)
    d.text((48 + 22 - tw / 2, cy + 9), num, font=F_NUM, fill=WHITE)
    # category chip
    ccol = CHIP[cat]
    ctw = d.textlength(cat, font=F_CHIP) + 24
    d.rounded_rectangle([108, cy + 2, 108 + ctw, cy + 2 + 26], radius=13, fill=ccol)
    d.text((108 + 12, cy + 6), cat, font=F_CHIP, fill=WHITE)
    # headline + summary
    tx = 108
    hy = cy + 36
    hl2 = wrap(d, head, F_HEAD, W - 48 - tx)
    for line in hl2[:1]:
        d.text((tx, hy), line, font=F_HEAD, fill=INK)
    sy = hy + text_h(F_HEAD) + 2
    sl2 = wrap(d, summ, F_SUM, W - 48 - tx)
    for line in sl2[:2]:
        d.text((tx, sy), line, font=F_SUM, fill=GRAY)
        sy += text_h(F_SUM)
    y += ROW_H

# ---------- footer ----------
d.line([48, 984, W - 48, 984], fill=LIGHT, width=2)
foot = "Sources: One Turn  ·  IBC Global Times  ·  Associated Press   |   3 December 2026"
fw = d.textlength(foot, font=F_FOOT)
d.text(((W - fw) / 2, 994), foot, font=F_FOOT, fill=GRAY)

img.save(OUT, "PNG", optimize=True)
print("saved", OUT, img.size, os.path.getsize(OUT), "bytes")
