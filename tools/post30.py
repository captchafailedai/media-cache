"""Post 30: Things an AI will never understand about New Year’s Eve — 7-slide photo post (post15 layout)."""
from PIL import ImageDraw

import cf_style2 as S
from cf_style2 import CX, COLORS, CYCLE, INK2, WHITE, SUN, OUT, save_slide, wrap, font, fit_size

NAME = "captcha_failed_30"
PEOPLE = [  # "\n" forces the line break
    ("The countdown", "Shouting 10, 9, 8…\nThen hugging strangers.", "shock"),
    ("January gym rush", "Packed on January 2.\nEmpty by the 15th.\nSee you next year.", "side"),
    ("Asleep at 00:05", "Waited all year\nfor midnight.\nLasted five minutes.", "flat"),
    ("“New year, new me”", "Lasts until January 3.\nSame me, new calendar.", "whistle"),
    ("Writing the date", "It’s 2027 now.\nYou’ll write 2026\nuntil March.", "laugh"),
]
CARD_W, PAD, LH = 820, 50, 1.16
TITLE, BODY = 92, 58


def person(i, title, desc, state):
    color = COLORS[CYCLE[(i + 1) % len(CYCLE)]]
    img = S.base(color).copy()
    S.label(img, f"THINGS AI WON’T GET  ·  {i + 1}/{len(PEOPLE)}", CX, 470)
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
    S.put_mascot2(img, state, 360, CX, max(top + h + 56, 1080))
    return img


def cover():
    img = S.base(COLORS["blue"]).copy()
    S.label(img, "AN AI’S CONFUSION LOG", CX, 470)
    S.loud(img, "Things AI will", CX, 610, 112)
    S.loud(img, "never understand:", CX, 730, fit_size("never understand:", 112, 800, 880))
    S.marker(img, "New Year’s Eve", CX, 866, 104)
    d = ImageDraw.Draw(img)
    d.text((CX, 965), "Which one is you?", font=font(52, 800), fill=WHITE + (255,), anchor="ms")
    S.put_mascot2(img, "side", 460, CX, 1010)
    return img


def ending():
    img = S.base(COLORS["magenta"]).copy()
    S.loud(img, "Which one", CX, 620, 120)
    S.loud(img, "is you?", CX, 746, 120)
    s = "Tag the 00:05 sleeper."
    S.marker(img, s, CX, 878, fit_size(s, 70, 800, 800))
    S.put_mascot2(img, "laugh", 440, CX, 990)
    return img


if __name__ == "__main__":
    slides = [cover()] + [person(i, *p) for i, p in enumerate(PEOPLE)] + [ending()]
    for i, s in enumerate(slides, 1):
        p = f"{OUT}/{NAME}_{i}.jpg"
        save_slide(s, p)
        print(p)
