"""avto_icons.py — коллаж стиліне арналған авто иконкалар (150×150 тор, 4× тегістеу)."""
import math
from PIL import Image, ImageDraw

K, RED, OR, GR, LT, BL, YE = (40, 38, 36), (182, 40, 34), (204, 132, 78), (128, 136, 140), (240, 236, 226), (70, 120, 160), (232, 184, 60)


class P:
    def __init__(self, d, k):
        self.d, self.k = d, k

    def _s(self, v):
        return [x * self.k for x in v]

    def rr(self, a, r, f, o=None, w=0):
        self.d.rounded_rectangle(self._s(a), r * self.k, fill=f, outline=o, width=int(w * self.k))

    def el(self, x, y, r, f=None, o=None, w=0):
        self.d.ellipse(self._s([x - r, y - r, x + r, y + r]), fill=f, outline=o, width=int(w * self.k))

    def po(self, a, f):
        self.d.polygon(self._s(a), fill=f)

    def ln(self, a, f, w):
        self.d.line(self._s(a), fill=f, width=int(w * self.k), joint="curve")
        for x, y in (a[:2], a[-2:]):
            self.el(x, y, w / 2, f)

    def arc(self, x, y, r, a, b, f, w):
        self.d.arc(self._s([x - r, y - r, x + r, y + r]), a, b, fill=f, width=int(w * self.k))


def car(p):
    p.po([34, 74, 52, 42, 100, 42, 122, 74], RED)
    p.po([44, 72, 57, 50, 74, 50, 74, 72], LT)
    p.po([80, 72, 80, 50, 96, 50, 110, 72], LT)
    p.rr([8, 68, 142, 108], 12, RED)
    p.rr([130, 78, 142, 88], 3, YE)
    p.rr([8, 78, 18, 88], 3, OR)
    for x in (40, 110):
        p.el(x, 108, 19, K)
        p.el(x, 108, 9, GR)


def seat(p):
    p.rr([42, 8, 80, 34], 9, K)
    p.po([40, 38, 82, 38, 92, 100, 46, 100], OR)
    p.rr([42, 94, 128, 122], 12, OR)
    p.rr([56, 122, 118, 136], 4, K)


def heat(p):
    for i in range(3):
        x = 40 + i * 35
        p.ln([c for j in range(21) for c in (x + 9 * math.sin(j / 20 * 2 * math.pi), 18 + j * 4)], RED, 9)
    p.rr([18, 116, 132, 132], 8, K)


def coin(p):
    for i in range(4):
        p.rr([30, 100 - i * 20, 120, 124 - i * 20], 11, YE, (150, 110, 30), 4)
    p.el(104, 42, 30, YE, (150, 110, 30), 5)
    p.rr([90, 28, 118, 33], 1, K)
    p.rr([90, 38, 118, 43], 1, K)
    p.rr([101, 38, 107, 60], 1, K)


def gearbox(p):
    for x in (32, 75, 118):
        p.ln([x, 30, x, 120], K, 10)
        p.el(x, 28, 13, OR)
        p.el(x, 122, 13, OR)
    p.ln([32, 75, 118, 75], K, 10)
    p.el(75, 75, 17, RED)


def chip(p):
    for i in range(4):
        v = 45 + i * 20
        for a in ([v, 14, v, 136], [14, v, 136, v]):
            p.ln(a, GR, 7)
    p.rr([30, 30, 120, 120], 10, K)
    p.rr([52, 52, 98, 98], 5, BL)


def foot(p):
    p.po([50, 14, 92, 14, 92, 80, 136, 100, 136, 122, 50, 122], (120, 84, 56))
    p.rr([44, 118, 138, 134], 5, K)
    p.rr([50, 14, 92, 28], 3, LT)


def fuel(p):
    p.rr([24, 14, 90, 134], 9, RED)
    p.rr([36, 28, 78, 62], 5, LT)
    p.rr([16, 126, 98, 138], 4, K)
    p.ln([92, 72, 108, 72, 108, 112, 128, 112, 128, 52, 110, 34], K, 8)


def snow(p):
    for i in range(6):
        a = i * math.pi / 3
        c, s = math.cos(a), math.sin(a)
        p.ln([75, 75, 75 + 60 * c, 75 + 60 * s], BL, 9)
        for q in (-0.7, 0.7):
            p.ln([75 + 36 * c, 75 + 36 * s, 75 + 36 * c + 20 * math.cos(a + q), 75 + 36 * s + 20 * math.sin(a + q)], BL, 7)


def calm(p):
    p.arc(75, 92, 58, 180, 360, K, 13)
    p.arc(75, 92, 58, 180, 250, (96, 150, 90), 13)
    p.ln([75, 92, 46, 62], RED, 8)
    p.el(75, 92, 11, K)


def sound(p):
    p.po([14, 56, 40, 56, 72, 26, 72, 124, 40, 94, 14, 94], K)
    for r in (26, 44, 62):
        p.arc(72, 75, r, -48, 48, RED, 9)


def brake(p):
    p.el(75, 75, 62, GR)
    p.el(75, 75, 26, K)
    for i in range(10):
        a = i * math.pi / 5
        p.el(75 + 45 * math.cos(a), 75 + 45 * math.sin(a), 5, K)
    p.po([92, 12, 126, 22, 144, 60, 138, 88, 112, 84, 108, 52, 86, 38], RED)


def screen(p):
    p.rr([8, 28, 142, 114], 10, K)
    p.rr([18, 38, 132, 104], 4, BL)
    p.ln([66, 40, 80, 62, 62, 74, 82, 102], LT, 6)
    p.rr([50, 118, 100, 128], 4, K)


def paint(p):
    p.po([20, 118, 20, 60, 52, 24, 112, 24, 134, 60, 134, 118], RED)
    p.po([58, 58, 82, 50, 98, 66, 90, 88, 66, 92, 50, 76], (150, 90, 50))
    p.po([66, 64, 80, 60, 88, 70, 82, 82, 68, 82], GR)
    p.el(112, 100, 8, (150, 90, 50))


def hub(p):
    p.el(75, 75, 62, K)
    p.el(75, 75, 44, GR)
    for i in range(5):
        a = -math.pi / 2 + i * 2 * math.pi / 5
        p.el(75 + 30 * math.cos(a), 75 + 30 * math.sin(a), 7, K)
    p.el(75, 75, 13, OR)


def spring(p):
    p.ln([75, 8, 75, 142], GR, 13)
    p.ln([c for i in range(9) for c in (38 if i % 2 else 112, 28 + i * 11)], RED, 11)
    p.rr([36, 12, 114, 24], 4, K)
    p.rr([36, 122, 114, 134], 4, K)


def wire(p):
    p.ln([10, 110, 40, 110, 52, 80, 66, 72], BL, 13)
    p.ln([84, 78, 100, 70, 112, 40, 140, 40], BL, 13)
    p.po([84, 8, 56, 68, 76, 68, 62, 128, 106, 56, 84, 56, 100, 8], YE)


def pump(p):
    p.rr([44, 34, 106, 134], 10, GR)
    p.rr([44, 60, 106, 104], 0, OR)
    p.rr([56, 14, 70, 36], 3, K)
    p.rr([82, 14, 96, 36], 3, K)
    p.po([75, 66, 88, 86, 82, 98, 68, 98, 62, 86], K)


def shield(p):
    p.po([75, 8, 130, 28, 126, 84, 104, 118, 75, 140, 46, 118, 24, 84, 20, 28], (84, 140, 84))
    p.ln([48, 74, 68, 94, 104, 50], LT, 13)


def search(p):
    p.ln([94, 94, 134, 134], K, 19)
    p.el(62, 62, 48, LT, K, 12)
    p.ln([44, 62, 58, 76, 82, 46], RED, 9)


ICONS = {f.__name__: f for f in (car, seat, heat, coin, gearbox, chip, foot, fuel, snow, calm, sound, brake, screen, paint,
                                 hub, spring, wire, pump, shield, search)}


def draw(name, s):
    n = s * 4
    im = Image.new("RGBA", (n, n), (0, 0, 0, 0))
    ICONS[name](P(ImageDraw.Draw(im), n / 150.0))
    return im.resize((s, s), Image.LANCZOS)
