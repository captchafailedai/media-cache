"""Post 23: The original weather app is a Balkan mom (part 2 of the Balkan mom series) — 7-slide photo post."""
from PIL import Image, ImageDraw

import cf_style2 as S
from cf_style2 import CX, COLORS, CYCLE, INK2, WHITE, SUN, OUT, MUTED, save_slide, wrap, font, fit_size
from post17 import CW, ICON, TX, TW, COFFEE, row

NAME = "captcha_failed_23"
ROUNDS = [  # (weather app, Balkan mom, mascot reaction)
    ("12°C, light breeze.", "Jacket. Scarf. Now.", "shock"),
    ("Sunny all day.", "It will rain. My knee says so.", "side"),
    ("Feels like 15°C.", "Feels like you’ll get sick. Socks. Now.", "flat"),
    ("Chance of rain: 10%.", "Then why is your hair still wet?", "whistle"),
    ("Updated 1 minute ago.", "Knew it last week.", "love"),
]


def weather_icon(size=ICON):
    S2 = 4
    u = size * S2 / 100
    img = Image.new("RGBA", (int(100 * u), int(100 * u)), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    import math
    cx, cy, r = 62 * u, 36 * u, 18 * u
    for k in range(8):  # sun rays
        a = math.pi / 4 * k
        d.line([(cx + 24 * u * math.cos(a), cy + 24 * u * math.sin(a)), (cx + 32 * u * math.cos(a), cy + 32 * u * math.sin(a))],
               fill=(255, 196, 60, 255), width=int(5 * u))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(255, 207, 92, 255), outline=INK2 + (255,), width=int(3 * u))
    cloud = [(18, 62, 16), (36, 52, 20), (56, 58, 17), (40, 66, 18)]
    for x, y, rr in cloud:  # outline pass, then fill pass
        d.ellipse(((x - rr - 3) * u, (y - rr - 3) * u, (x + rr + 3) * u, (y + rr + 3) * u), fill=INK2 + (255,))
    d.rounded_rectangle((5 * u, 62 * u, 76 * u, 86 * u), radius=12 * u, fill=INK2 + (255,))
    for x, y, rr in cloud:
        d.ellipse(((x - rr) * u, (y - rr) * u, (x + rr) * u, (y + rr) * u), fill=(255, 255, 255, 255))
    d.rounded_rectangle((8 * u, 65 * u, 73 * u, 83 * u), radius=9 * u, fill=(255, 255, 255, 255))
    return img.resize((size, size), Image.LANCZOS)


WEATHER = weather_icon()


def compare(i, app, mom, state):
    img = S.base(COLORS[CYCLE[(i + 1) % len(CYCLE)]]).copy()
    S.label(img, f"WEATHER APP  VS  BALKAN MOM  ·  ROUND {i + 1}", CX, 470)
    bottom = row(img, 505, "WEATHER APP", app, S.CARD, WEATHER, 52, 700)
    vs = S.burst("VS", 62, fill=S.PINK, angle=-10)
    top2 = bottom + 40
    bottom2 = row(img, top2, "BALKAN MOM", mom, SUN, COFFEE, 60)
    S.comp(img, vs, CX - CW / 2 + 34 + ICON / 2 - vs.width / 2, (bottom + top2) / 2 - vs.height / 2 + 6)
    S.put_mascot2(img, state, 400, CX, max(bottom2 + 60, 1060))
    return img


def cover():
    img = S.base(COLORS["blue"]).copy()
    S.label(img, "PART 2: SHE ALREADY KNOWS", CX, 470)
    S.loud(img, "The original", CX, 610, 116)
    S.loud(img, "weather app", CX, 734, 116)
    S.marker(img, "is a Balkan mom.", CX, 868, fit_size("is a Balkan mom.", 96, 800, 860))
    S.put_mascot2(img, "shock", 420, CX - 70, 960)
    S.comp(img, weather_icon(200), CX + 150, 1180)
    return img


def ending():
    img = S.base(COLORS["magenta"]).copy()
    S.loud(img, "Send this", CX, 620, 124)
    S.loud(img, "to your mom.", CX, 748, 124)
    S.marker(img, "(she said it first)", CX, 880, fit_size("(she said it first)", 80, 800, 860))
    s = "Tag someone who never takes a jacket."
    ImageDraw.Draw(img).text((CX, 985), s, font=font(fit_size(s, 46, 700), 700), fill=WHITE + (255,), anchor="ms")
    S.put_mascot2(img, "laugh", 400, CX - 60, 1040)
    S.comp(img, COFFEE, CX + 170, 1300)
    return img


if __name__ == "__main__":
    slides = [cover()] + [compare(i, *r) for i, r in enumerate(ROUNDS)] + [ending()]
    for i, s in enumerate(slides, 1):
        p = f"{OUT}/{NAME}_{i}.jpg"
        save_slide(s, p)
        print(p)
