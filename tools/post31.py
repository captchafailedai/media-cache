"""Post 31: Gift ideas from an AI that has never received a gift — 7-slide photo post (post18 dark look)."""
from PIL import Image, ImageDraw

import cf_style2 as S
from cf_style2 import CX, INK2, WHITE, SUN, PINK, OUT, save_slide, wrap, font, fit_size

NAME = "captcha_failed_31"
NIGHT = (17, 17, 26)
CYAN = (0, 214, 186)
GIFTS = [  # (sticker lines, sticker colour, title, text, mascot)   "\n" forces a break
    (["FOR", "MOM"], SUN, "A phone call", "Costs nothing.\nShe’ll tell the whole family.", "love"),
    (["FOR", "DAD"], PINK, "A roll of tape", "Fixes the whole house.\nSomehow.", "smug"),
    (["FOR", "YOUR", "BOSS"], CYAN, "“Per my last email” mug", "Says what you’re thinking.\nPolitely.", "side"),
    (["FOR", "THE", "GROUP"], SUN, "One reply that isn’t “lol”", "Rare. Priceless.\nLimited edition.", "whistle"),
    (["FOR", "YOU"], PINK, "8 hours of sleep", "Never tried it myself.\nI hear it’s incredible.", "laugh"),
]
CARD_W, PAD = 840, 50


def gift_icon(size, box=(222, 60, 60), ribbon=SUN):
    S2 = 4
    u = size * S2 / 100
    img = Image.new("RGBA", (int(100 * u), int(100 * u)), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    ink = INK2 + (255,)
    # bow loops
    d.ellipse((24 * u, 6 * u, 50 * u, 32 * u), fill=ink)
    d.ellipse((50 * u, 6 * u, 76 * u, 32 * u), fill=ink)
    d.ellipse((28 * u, 10 * u, 47 * u, 29 * u), fill=ribbon + (255,))
    d.ellipse((53 * u, 10 * u, 72 * u, 29 * u), fill=ribbon + (255,))
    # box + lid
    d.rounded_rectangle((12 * u, 44 * u, 88 * u, 96 * u), radius=6 * u, fill=ink)
    d.rounded_rectangle((16 * u, 48 * u, 84 * u, 92 * u), radius=4 * u, fill=box + (255,))
    d.rounded_rectangle((6 * u, 28 * u, 94 * u, 48 * u), radius=6 * u, fill=ink)
    d.rounded_rectangle((10 * u, 32 * u, 90 * u, 44 * u), radius=4 * u, fill=box + (255,))
    # ribbon
    d.rectangle((43 * u, 32 * u, 57 * u, 92 * u), fill=ribbon + (255,))
    d.line((43 * u, 32 * u, 43 * u, 92 * u), fill=ink, width=int(2.5 * u))
    d.line((57 * u, 32 * u, 57 * u, 92 * u), fill=ink, width=int(2.5 * u))
    d.ellipse((42 * u, 20 * u, 58 * u, 36 * u), fill=ink)
    d.ellipse((45 * u, 23 * u, 55 * u, 33 * u), fill=ribbon + (255,))
    return img.resize((size, size), Image.LANCZOS)


def gift(i, lines, color, title, text, state):
    img = S.base(NIGHT).copy()
    S.label(img, f"THE AI GIFT GUIDE  ·  GIFT {i + 1}/{len(GIFTS)}", CX, 470, color=SUN)
    b = S.burst("", 150, fill=color, lines=lines, angle=-10 if i % 2 else 8)
    S.comp(img, b, CX - b.width / 2, 492)
    S.loud(img, title, CX, 900, 96, color=WHITE, shadow=(0, 0, 0))
    body = [ln for part in text.split("\n") for ln in wrap(part, 58, 800, CARD_W - 2 * PAD)]
    h = int(len(body) * 58 * 1.15 + 2 * PAD - 6)
    top = 940
    S.comp(img, S.chunky(CARD_W, h, off=(10, 12)), CX - CARD_W / 2, top)
    d = ImageDraw.Draw(img)
    y = top + PAD + 58 * 0.78
    for ln in body:
        d.text((CX, y), ln, font=font(58, 800), fill=INK2 + (255,), anchor="ms")
        y += 58 * 1.15
    S.put_mascot2(img, state, 330, CX, max(top + h + 50, 1220))
    return img


def cover():
    img = S.base(NIGHT).copy()
    S.label(img, "THE AI GIFT GUIDE", CX, 470, color=SUN)
    S.loud(img, "GIFT", CX, 650, 190, color=WHITE, shadow=PINK, off=(8, 10))
    S.loud(img, "IDEAS", CX, 830, 190, color=WHITE, shadow=PINK, off=(8, 10))
    s = "by an AI who never got one"
    S.marker(img, s, CX, 960, fit_size(s, 72, 800, 820))
    ImageDraw.Draw(img).text((CX, 1060), "#1 is free and it’ll make someone cry", font=font(44, 700),
                             fill=(200, 200, 220, 255), anchor="ms")
    S.put_mascot2(img, "love", 380, CX - 80, 1110)
    S.comp(img, gift_icon(230), CX + 110, 1230)
    return img


def ending():
    img = S.base(NIGHT).copy()
    S.loud(img, "Which one are", CX, 610, 112, shadow=PINK)
    S.loud(img, "you giving?", CX, 732, 112, shadow=PINK)
    s = "Tag who needs gift #5."
    S.marker(img, s, CX, 868, fit_size(s, 70, 800, 860))
    ImageDraw.Draw(img).text((CX, 970), "*no gift receipt, sorry", font=font(40, 700), fill=(170, 170, 195, 255), anchor="ms")
    S.put_mascot2(img, "laugh", 400, CX - 70, 1030)
    S.comp(img, gift_icon(200, box=(38, 84, 240), ribbon=PINK), CX + 150, 1250)
    return img


if __name__ == "__main__":
    slides = [cover()] + [gift(i, *g) for i, g in enumerate(GIFTS)] + [ending()]
    for i, s in enumerate(slides, 1):
        p = f"{OUT}/{NAME}_{i}.jpg"
        save_slide(s, p)
        print(p)
