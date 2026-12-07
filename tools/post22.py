"""Post 22: Your 2026 AI recap (year-end recap season) — 7-slide photo post, loud look."""
from PIL import ImageDraw

import cf_style2 as S
from cf_style2 import CX, COLORS, CYCLE, INK2, WHITE, SUN, OUT, save_slide, wrap, font, fit_size

NAME = "captcha_failed_22"
STATS = [  # (header, big value, small line, mascot)
    ("Your top prompt", "“make it shorter”", "412 times. We counted.", "smug"),
    ("Your most typed word", "“actually”", "Usually right before changing everything.", "side"),
    ("Times you said thank you", "1,284", "Noticed. Appreciated.", "love"),
    ("Your longest chat", "3 hours", "About one email.", "shock"),
    ("Your AI personality", "The Overthinker", "Asks the same thing 4 ways.", "laugh"),
]
CARD_W = 860


def stat(i, header, value, small, state):
    img = S.base(COLORS[CYCLE[(i + 3) % len(CYCLE)]]).copy()
    S.label(img, f"YOUR 2026 AI RECAP  ·  {i + 1}/5", CX, 470)
    S.loud(img, header, CX, 600, 84)
    size = min(110, fit_size(value, 110, 800, CARD_W - 100))
    h = int(size * 1.0 + 120)
    top = 650
    S.comp(img, S.chunky(CARD_W, h, fill=SUN), CX - CARD_W / 2, top)
    d = ImageDraw.Draw(img)
    d.text((CX, top + h / 2 + size * 0.36), value, font=font(size, 800), fill=INK2 + (255,), anchor="ms")
    lines = wrap(small, 50, 700, 860)
    y = top + h + 90
    for ln in lines:
        d.text((CX, y), ln, font=font(50, 700), fill=WHITE + (255,), anchor="ms")
        y += 62
    S.put_mascot2(img, state, 360, CX, max(y + 10, 1110))
    return img


def cover():
    img = S.base(COLORS["purple"]).copy()
    S.label(img, "IT’S RECAP SEASON", CX, 470)
    S.loud(img, "Your 2026", CX, 650, 160)
    S.marker(img, "AI recap", CX, 800, 120)
    ImageDraw.Draw(img).text((CX, 905), "(yes, the AI was counting)", font=font(50, 700), fill=WHITE + (255,), anchor="ms")
    S.put_mascot2(img, "smug", 460, CX, 960)
    return img


def ending():
    img = S.base(COLORS["magenta"]).copy()
    S.loud(img, "Comment your", CX, 620, 120)
    S.loud(img, "top prompt.", CX, 744, 120)
    s = "Send this to your most-AI friend."
    S.marker(img, s, CX, 878, fit_size(s, 66, 800, 860))
    S.put_mascot2(img, "laugh", 420, CX, 990)
    return img


if __name__ == "__main__":
    slides = [cover()] + [stat(i, *s) for i, s in enumerate(STATS)] + [ending()]
    for i, s in enumerate(slides, 1):
        p = f"{OUT}/{NAME}_{i}.jpg"
        save_slide(s, p)
        print(p)
