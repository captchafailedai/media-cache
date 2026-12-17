"""Post 33: How Balkan are your holidays? Count your points — 8-slide photo post (post30 card layout + point stickers)."""
from PIL import ImageDraw

import cf_style2 as S
from cf_style2 import CX, COLORS, CYCLE, INK2, WHITE, SUN, PINK, OUT, save_slide, wrap, font, fit_size

NAME = "captcha_failed_33"
ITEMS = [  # (title, text, points, mascot)   "\n" forces a break
    ("Food for 30 people", "There are 6 of you.", 10, "shock"),
    ("“Eat, eat!”", "You’re already eating.", 10, "love"),
    ("“So, how much do you earn?”", "Asked by a relative\nyou met once.", 10, "side"),
    ("Couch nap at 21:00", "TV still on.\nVolume 40.", 5, "flat"),
    ("“Just 5 minutes”", "The guests stay 4 hours.", 10, "whistle"),
    ("7 boxes of leftovers", "Mom insists.\nYou don’t fight it.", 10, "laugh"),
]
CARD_W, PAD, LH = 820, 50, 1.16
TITLE, BODY = 92, 58


def item(i, title, desc, pts, state):
    img = S.base(COLORS[CYCLE[(i + 2) % len(CYCLE)]]).copy()
    S.label(img, f"BALKAN HOLIDAY TEST  ·  {i + 1}/{len(ITEMS)}", CX, 470)
    y = 590
    for ln in wrap(title, TITLE, 800, 860):
        S.loud(img, ln, CX, y, TITLE)
        y += int(TITLE * 1.06)
    lines = [ln for part in desc.split("\n") for ln in wrap(part, BODY, 800, CARD_W - 2 * PAD)]
    h = int(len(lines) * BODY * LH + 2 * PAD - 6)
    top = y - 30
    S.comp(img, S.chunky(CARD_W, h), CX - CARD_W / 2, top)
    d = ImageDraw.Draw(img)
    ty = top + PAD + BODY * 0.78
    for ln in lines:
        d.text((CX - CARD_W / 2 + PAD, ty), ln, font=font(BODY, 800), fill=INK2 + (255,), anchor="ls")
        ty += BODY * LH
    mtop = max(top + h + 56, 1080)
    S.put_mascot2(img, state, 340, CX - 120, mtop)
    b = S.burst(f"+{pts}", 112, fill=SUN if pts == 10 else PINK, angle=-12 if i % 2 else 10)
    S.comp(img, b, CX + 175 - b.width / 2, mtop + 170 - b.height / 2)
    return img


def cover():
    img = S.base(COLORS["teal"]).copy()
    S.label(img, "THE BALKAN HOLIDAY TEST", CX, 470)
    S.loud(img, "How Balkan", CX, 610, 118)
    S.loud(img, "are your", CX, 730, 118)
    S.marker(img, "holidays?", CX, 866, 110)
    ImageDraw.Draw(img).text((CX, 965), "Count your points. Be honest.", font=font(52, 800), fill=WHITE + (255,), anchor="ms")
    S.put_mascot2(img, "smug", 420, CX - 90, 1010)
    b = S.burst("+10", 112, fill=SUN, angle=10)
    S.comp(img, b, CX + 190 - b.width / 2, 1190 - b.height / 2)
    return img


def ending():
    img = S.base(COLORS["magenta"]).copy()
    S.loud(img, "Your score?", CX, 610, 124)
    key = [("0–15", "tourist"), ("20–40", "half Balkan"), ("45+", "certified Balkan")]
    h = int(len(key) * BODY * 1.3 + 2 * PAD - 6)
    top = 670
    S.comp(img, S.chunky(CARD_W, h), CX - CARD_W / 2, top)
    d = ImageDraw.Draw(img)
    ty = top + PAD + BODY * 0.8
    for score, verdict in key:
        d.text((CX - CARD_W / 2 + PAD, ty), score, font=font(BODY, 800), fill=PINK + (255,), anchor="ls")
        d.text((CX - CARD_W / 2 + PAD + 250, ty), verdict, font=font(BODY, 800), fill=INK2 + (255,), anchor="ls")
        ty += BODY * 1.3
    s = "Comment your score."
    S.marker(img, s, CX, top + h + 110, fit_size(s, 76, 800, 820))
    S.put_mascot2(img, "laugh", 330, CX, top + h + 160)
    return img


if __name__ == "__main__":
    slides = [cover()] + [item(i, *it) for i, it in enumerate(ITEMS)] + [ending()]
    for i, s in enumerate(slides, 1):
        p = f"{OUT}/{NAME}_{i}.jpg"
        save_slide(s, p)
        print(p)
