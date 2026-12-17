"""Post 36: The first 3 words you see = your 2027 — word-search photo post (3 slides: puzzle, answer key, comment prompt)."""
import random

from PIL import Image, ImageDraw

import cf_style2 as S
from cf_style2 import CX, COLORS, INK2, WHITE, SUN, PINK, OUT, save_slide, font, fit_size

NAME = "captcha_failed_36"
N = 10
WORDS = ["VACATION", "BAKLAVA", "SUCCESS", "TRAVEL", "MONEY", "DREAMS", "PIZZA", "PEACE", "CHAOS", "LOVE", "LUCK", "NAPS"]
FILL = "BCDFGHKMNPRTVWYZ"  # no vowels, so filler letters can't spell much by accident
# Never let these appear anywhere in the grid (rows, columns, diagonals, both directions): English and Balkan swear words / slurs / dark words.
BLOCK = """ASS FUK FUCK SHIT CUM SEX TIT DIE DEAD KILL GUN HATE FAT UGLY POO PEE NAZI RAPE PORN NUDE DICK COCK CUNT PUSSY
BITCH SLUT WHORE HELL DAMN CRAP PISS FAG NIG KKK WTF SUCK ANAL ANUS HOE BOOB BUTT DUMB IDIOT LOSER WAR BOMB DRUG
METH DRUNK EVIL GOD SATAN KAR PIDH MUT QIJ KURV BYTH PIC KURAC PICKA JEB SRANJE GOVNO PIZDA PEDER SIK AMK""".split()
CELL, PADG = 69, 20
GRID_W = N * CELL + 2 * PADG
GX, GY = CX - GRID_W // 2, 712
HL = [SUN, PINK, (0, 214, 186), (150, 190, 255), (255, 160, 80), (190, 150, 255)]


def lines_of(g):
    out = ["".join(r) for r in g] + ["".join(g[r][c] for r in range(N)) for c in range(N)]
    for k in range(-N + 1, N):
        out.append("".join(g[r][r - k] for r in range(N) if 0 <= r - k < N))
        out.append("".join(g[r][N - 1 - r + k] for r in range(N) if 0 <= N - 1 - r + k < N))
    return out + [s[::-1] for s in out]


def build(seed):
    rng = random.Random(seed)
    g = [[None] * N for _ in range(N)]
    placed = []
    for w in WORDS:
        for _ in range(400):
            horiz = rng.random() < 0.55
            r = rng.randrange(N if horiz else N - len(w) + 1)
            c = rng.randrange(N - len(w) + 1 if horiz else N)
            cells = [(r, c + k) if horiz else (r + k, c) for k in range(len(w))]
            if all(g[y][x] is None for y, x in cells):
                for (y, x), ch in zip(cells, w):
                    g[y][x] = ch
                placed.append((w, cells))
                break
        else:
            return None
    for y in range(N):
        for x in range(N):
            if g[y][x] is None:
                g[y][x] = rng.choice(FILL)
    text = lines_of(g)
    if any(b in s for b in BLOCK for s in text):
        return None
    if any(sum(s.count(w) for s in text) != 1 for w in WORDS):  # every word exactly once, no accidental copies
        return None
    return g, placed


def find_grid():
    for seed in range(1, 100000):
        res = build(seed)
        if res:
            return seed, res
    raise SystemExit("no clean grid")


SEED, (GRID, PLACED) = find_grid()


def grid_card(img, answers=False):
    S.comp(img, S.chunky(GRID_W, GRID_W, off=(10, 12)), GX, GY)
    if answers:
        hl = Image.new("RGBA", img.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(hl)
        for k, (_, cells) in enumerate(PLACED):
            (r0, c0), (r1, c1) = cells[0], cells[-1]
            x0, y0 = GX + PADG + c0 * CELL + 5, GY + PADG + r0 * CELL + 5
            x1, y1 = GX + PADG + (c1 + 1) * CELL - 5, GY + PADG + (r1 + 1) * CELL - 5
            d.rounded_rectangle((x0, y0, x1, y1), radius=(CELL - 10) // 2, fill=HL[k % len(HL)] + (255,))
        img.alpha_composite(hl)
    d = ImageDraw.Draw(img)
    f = font(50, 800)
    for r in range(N):
        for c in range(N):
            d.text((GX + PADG + c * CELL + CELL / 2, GY + PADG + r * CELL + CELL / 2), GRID[r][c], font=f,
                   fill=INK2 + (255,), anchor="mm")


def puzzle():
    img = S.base(COLORS["navy"]).copy()
    S.label(img, "THE 2027 WORD TEST", CX, 470, color=SUN)
    S.loud(img, "The first 3 words", CX, 576, 84, shadow=PINK)
    S.loud(img, "you see = your 2027", CX, 672, fit_size("you see = your 2027", 84, 800, 860), shadow=PINK)
    grid_card(img)
    return img


def answers():
    img = S.base(COLORS["navy"]).copy()
    S.label(img, "THE ANSWER KEY", CX, 470, color=SUN)
    S.loud(img, "Did you find", CX, 576, 84, shadow=PINK)
    S.loud(img, "all 12?", CX, 672, 84, shadow=PINK)
    grid_card(img, answers=True)
    return img


def ending():
    img = S.base(COLORS["magenta"]).copy()
    S.loud(img, "Comment your", CX, 620, 118)
    S.loud(img, "3 words.", CX, 746, 118)
    s = "Then send this to a friend."
    S.marker(img, s, CX, 878, fit_size(s, 70, 800, 820))
    ImageDraw.Draw(img).text((CX, 975), "(be honest)", font=font(46, 700), fill=WHITE + (255,), anchor="ms")
    S.put_mascot2(img, "laugh", 420, CX, 1020)
    return img


if __name__ == "__main__":
    print("seed", SEED)
    for row in GRID:
        print(" ".join(row))
    for i, s in enumerate([puzzle(), answers(), ending()], 1):
        p = f"{OUT}/{NAME}_{i}.jpg"
        save_slide(s, p)
        print(p)
