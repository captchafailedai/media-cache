"""Post 32: AI vs Balkan mom, guests are coming edition (part 4 of the series) — 7-slide photo post."""
import math

from PIL import Image, ImageDraw

import cf_style2 as S
from cf_style2 import CX, COLORS, CYCLE, INK2, WHITE, SUN, OUT, save_slide, font, fit_size
from post17 import CW, ICON, COFFEE, row

NAME = "captcha_failed_32"
ROUNDS = [  # (AI, Balkan mom, mascot reaction)
    ("Guests in 2 hours. Relax.", "Clean the whole house. Twice.", "shock"),
    ("Use any towel.", "That one’s for guests.", "side"),
    ("Use the nice plates.", "Those are for guests. Since 1998.", "flat"),
    ("They said no coffee.", "Ask again. And again.", "whistle"),
    ("Guest: “I’m not hungry.”", "Brings out 6 dishes.", "love"),
]


def pot_icon(size=ICON):
    S2 = 4
    u = size * S2 / 100
    img = Image.new("RGBA", (int(100 * u), int(100 * u)), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for k, x in enumerate((38, 52, 66)):  # steam
        pts = [(x * u + 5 * u * math.sin(j / 3 + k), (30 - j * 1.4) * u) for j in range(18)]
        d.line(pts, fill=(255, 255, 255, 235), width=int(4 * u), joint="curve")
    d.rounded_rectangle((8 * u, 50 * u, 22 * u, 60 * u), radius=4 * u, fill=INK2 + (255,))      # handles
    d.rounded_rectangle((78 * u, 50 * u, 92 * u, 60 * u), radius=4 * u, fill=INK2 + (255,))
    d.rounded_rectangle((16 * u, 40 * u, 84 * u, 92 * u), radius=10 * u, fill=INK2 + (255,))    # body outline
    d.rounded_rectangle((20 * u, 44 * u, 80 * u, 88 * u), radius=8 * u, fill=(222, 60, 60, 255))
    d.rectangle((20 * u, 58 * u, 80 * u, 64 * u), fill=(255, 255, 255, 200))
    d.rounded_rectangle((12 * u, 34 * u, 88 * u, 44 * u), radius=5 * u, fill=INK2 + (255,))     # lid
    d.ellipse((44 * u, 26 * u, 56 * u, 36 * u), fill=INK2 + (255,))
    return img.resize((size, size), Image.LANCZOS)


POT = pot_icon()


def compare(i, ai, mom, state):
    img = S.base(COLORS[CYCLE[(i + 4) % len(CYCLE)]]).copy()
    S.label(img, f"AI  VS  BALKAN MOM  ·  ROUND {i + 1}", CX, 470)
    bottom = row(img, 505, "AI", ai, S.CARD, S.mascot_cached("normal", ICON), 52, 700)
    vs = S.burst("VS", 62, fill=S.PINK, angle=-10)
    top2 = bottom + 40
    bottom2 = row(img, top2, "BALKAN MOM", mom, SUN, COFFEE, 60)
    S.comp(img, vs, CX - CW / 2 + 34 + ICON / 2 - vs.width / 2, (bottom + top2) / 2 - vs.height / 2 + 6)
    S.put_mascot2(img, state, 400, CX, max(bottom2 + 60, 1060))
    return img


def cover():
    img = S.base(COLORS["teal"]).copy()
    S.label(img, "PART 4: GUESTS ARE COMING", CX, 470)
    S.loud(img, "AI vs", CX, 610, 120)
    S.loud(img, "Balkan mom", CX, 736, 120)
    S.marker(img, "guests are coming edition", CX, 870, fit_size("guests are coming edition", 84, 800, 860))
    S.put_mascot2(img, "shock", 420, CX - 70, 960)
    S.comp(img, S.coffee_icon(210), CX + 140, 1170)
    return img


def ending():
    img = S.base(COLORS["magenta"]).copy()
    S.loud(img, "Send this", CX, 620, 124)
    S.loud(img, "to your mom.", CX, 748, 124)
    S.marker(img, "(guest towels: still unused)", CX, 880, fit_size("(guest towels: still unused)", 76, 800, 860))
    s = "Tag who cleans for a 10-minute visit."
    ImageDraw.Draw(img).text((CX, 985), s, font=font(fit_size(s, 46, 700), 700), fill=WHITE + (255,), anchor="ms")
    S.put_mascot2(img, "laugh", 400, CX - 60, 1040)
    S.comp(img, S.coffee_icon(180), CX + 150, 1250)
    return img


if __name__ == "__main__":
    slides = [cover()] + [compare(i, *r) for i, r in enumerate(ROUNDS)] + [ending()]
    for i, s in enumerate(slides, 1):
        p = f"{OUT}/{NAME}_{i}.jpg"
        save_slide(s, p)
        print(p)
