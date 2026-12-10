# Folge: Warum schwimmt Eis?
import math
import explainer as X
from shapes import *

TITLE = "Warum schwimmt Eis eigentlich?"
SLUG = 'eis'
CAPTION = ("Eis dürfte eigentlich gar nicht schwimmen 🧊 Wäre Wasser normal, wären viele Seen im Winter ein einziger Eisblock. "
           "#wissen #wusstestdu #lernenmittiktok #eis #physik #fakten")
SOURCES = [
    'https://www.usgs.gov/water-science-school/science/water-density',
    'https://www.britannica.com/story/why-does-water-freeze-from-the-top-down',
    'https://www.livescience.com/chemistry/why-does-ice-float',
    'https://van.physics.illinois.edu/ask/listing/16809',
    'https://usgs.gov/media/images/ninety-percent-iceberg-below-waterline',
    'https://wtamu.edu/~cbaird/sq/2013/12/05/why-does-ice-form-on-the-top-of-a-lake/',
    'https://www.livescience.com/43408-why-do-freezing-pipes-burst.html',
]
BEATS = [
    ('BIG:EIS|DÜRFTE EIGENTLICH|GAR NICHT|SCHWIMMEN', 'point', "Eis dürfte eigentlich gar nicht *schwimmen*."),
    ('teaser',  'point', "Wäre Wasser normal, wären viele Seen im Winter ein einziger *Eisblock*."),
    ('intro',   'up',    "Ich bin Doktor Lumen. Folg mir, und du kriegst jeden Tag ein neues *Alltagsrätsel*."),
    ('normal',  'shrug', "Bei fast allen Stoffen ist die feste Form *schwerer* als die flüssige."),
    ('normal2', 'down',  "Die Teilchen rücken beim Erstarren enger zusammen. Und das Feste *sinkt*."),
    ('grow',    'point', "Aber Wasser macht genau das Gegenteil. Beim Gefrieren wird es *größer*."),
    ('nine',    'up',    "Um ungefähr *neun* Prozent. Aus zehn Litern Wasser werden fast elf Liter Eis."),
    ('bonds',   'point', "Schuld sind winzige Klebestellen zwischen den Wasserteilchen. Forscher nennen sie *Wasserstoffbrücken*."),
    ('lattice', 'down',  "Beim Gefrieren halten sie die Teilchen auf Abstand. In einem festen *Sechseckgitter*."),
    ('holes',   'shrug', "Dieses Gitter hat jede Menge *Lücken*. Mehr Platz, gleiches Gewicht. Also leichter als Wasser."),
    ('iceberg', 'point', "Deshalb schwimmt Eis. Aber nur knapp: Bei einem Eisberg sind etwa *neunzig* Prozent unter Wasser."),
    ('four',    'up',    "Jetzt wird's verrückt. Wasser ist am schwersten bei *vier* Grad. Nicht bei null."),
    ('lake',    'down',  "Im Winter sinkt das vier Grad kalte Wasser im See nach *unten*."),
    ('lake2',   'point', "Das noch kältere Wasser bleibt oben und friert dort zu einer *Eisdecke*."),
    ('lid',     'shrug', "Die Eisdecke ist wie ein *Deckel*. Darunter bleibt das Wasser flüssig."),
    ('sink',    'point', "Und wenn Eis sinken würde? Dann würden flache Seen komplett *zufrieren*."),
    ('dead',    'down',  "Fische, Pflanzen, fast alles darin hätte *keine* Chance."),
    ('pipe',    'point', "Die Kehrseite: Genau diese Ausdehnung kann im Winter sogar Wasserrohre *sprengen*."),
    ('outro',   'shrug', "Eis schwimmt also nur, weil es voller Löcher ist. Wie ein *Schweizer Käse*."),
]

ICE = (190, 235, 255); ICE_D = (120, 190, 235); WATER = (70, 150, 235); WATER_D = (40, 100, 190)
OX = (255, 92, 92); HY = (255, 255, 255); CHEESE = (255, 205, 70); MUD = (140, 110, 80)


def ice_cube(d, cx, cy, s=1.0):
    r = 70 * s
    d.rounded_rectangle([cx - r, cy - r, cx + r, cy + r], int(18 * s), fill=ICE, outline=INK, width=int(7 * s))
    d.line([(cx - r * 0.55, cy - r * 0.55), (cx - r * 0.1, cy - r * 0.55)], fill=WHITE, width=int(10 * s))
    d.line([(cx - r * 0.55, cy - r * 0.55), (cx - r * 0.55, cy - r * 0.1)], fill=WHITE, width=int(10 * s))


def glass(d, x0, y0, w, h, level, col=WATER):
    d.rectangle([x0, y0 + h * (1 - level), x0 + w, y0 + h], fill=col)
    d.line([(x0, y0), (x0, y0 + h), (x0 + w, y0 + h), (x0 + w, y0)], fill=INK, width=8, joint='curve')


def molecule(d, cx, cy, s=1.0, ang=0.0):
    for da in (-0.9, 0.9):
        a = ang + da
        hx, hy = cx + 55 * s * math.cos(a), cy + 55 * s * math.sin(a)
        d.line([(cx, cy), (hx, hy)], fill=INK, width=int(8 * s))
        d.ellipse([hx - 20 * s, hy - 20 * s, hx + 20 * s, hy + 20 * s], fill=HY, outline=INK, width=int(5 * s))
    d.ellipse([cx - 34 * s, cy - 34 * s, cx + 34 * s, cy + 34 * s], fill=OX, outline=INK, width=int(6 * s))


def fish(d, cx, cy, s=1.0, col=ORANGE, dead=False, flip=False):
    sg = -1 if flip else 1
    d.polygon([(cx + sg * 60 * s, cy), (cx + sg * 110 * s, cy - 40 * s), (cx + sg * 110 * s, cy + 40 * s)], fill=col, outline=INK)
    d.ellipse([cx - 80 * s, cy - 42 * s, cx + 70 * s, cy + 42 * s], fill=col, outline=INK, width=int(6 * s))
    ex = cx - sg * 45 * s
    if dead:
        d.line([(ex - 10 * s, cy - 22 * s), (ex + 10 * s, cy - 2 * s)], fill=INK, width=int(5 * s))
        d.line([(ex - 10 * s, cy - 2 * s), (ex + 10 * s, cy - 22 * s)], fill=INK, width=int(5 * s))
    else:
        d.ellipse([ex - 8 * s, cy - 20 * s, ex + 8 * s, cy - 4 * s], fill=INK)


def lake(d, lt, mode):
    """mode: 'sink' (4° sinks), 'top' (ice on top), 'lid', 'solid' (frozen through)"""
    x0, x1, top, bot = 70, 870, 220, 555
    d.polygon([(x0, top), (x1, top), (x1 - 80, bot), (x0 + 80, bot)], fill=WATER if mode != 'solid' else ICE, outline=INK)
    d.line([(x0, top), (x0 + 80, bot), (x1 - 80, bot), (x1, top)], fill=INK, width=8)
    if mode == 'sink':
        d.rectangle([x0 + 70, bot - 90, x1 - 70, bot - 4], fill=WATER_D)
        for k in range(4):
            p = (lt * 0.6 + k / 4) % 1
            x = 200 + k * 180
            y = top + 30 + p * (bot - top - 130)
            label(d, (x, y), '4°', 48, WHITE, FA, stroke=4)
            arrow(d, (x + 50, y - 10), (x + 50, y + 40), YEL, 8, 20)
    else:
        thick = 50 if mode != 'top' else 15 + 40 * min(1, lt / 1.5)
        if mode != 'solid':
            d.rectangle([x0 + 4, top, x1 - 4, top + thick], fill=ICE, outline=INK, width=6)
        if mode == 'top':
            label(d, (470, top + 110), '0°', 52, WHITE, FA, stroke=4)
            label(d, (470, bot - 50), '4°', 52, WHITE, FA, stroke=4)
        if mode == 'lid':
            for k in range(2):
                fx = 300 + ((lt * 90 + k * 300) % 400)
                fish(d, fx, 420 + 70 * k, 0.7, [ORANGE, YEL][k], flip=True)
            label(d, (470, bot - 40), 'FLÜSSIG', 46, WHITE, FA, stroke=4)
        if mode == 'solid':
            for (fx, fy) in ((330, 380), (600, 470)):
                fish(d, fx, fy, 0.7, GREY, dead=True)
            for k in range(6):
                d.line([(150 + k * 120, 260), (190 + k * 120, 330)], fill=WHITE, width=6)


# ------------------------------------------------------------------ cards
def v_teaser(lt, b):
    im, d = X.new_card()
    title(d, 'SEE = EISBLOCK?', 92)
    lake(d, lt, 'solid')
    if lt > 0.6:
        label(d, (470, 612), 'von unten zugefroren', 44, PINK, FB)
    return im


def v_normal(lt, b):
    im, d = X.new_card()
    if b['vis'] == 'normal':
        title(d, 'FEST = SCHWERER', 92)
        k = ease_out(min(1, lt / 0.8))
        bars(d, [('flüssig', 0.55, CYAN, 'leicht'), ('fest', 0.55 + 0.4 * k, PINK, 'SCHWER')], x0=330, y0=280, w=520, h=80, gap=170, lw=48)
        sub(d, 'bei fast allen Stoffen', 610, 44)
    else:
        title(d, 'DAS FESTE SINKT', 92)
        glass(d, 300, 190, 340, 400, 0.85, (255, 190, 120))
        y = 300 + 200 * ease_out(min(1, lt / 1.4))
        d.rectangle([420, y - 50, 520, y + 50], fill=BROWN, outline=INK, width=7)
        for i in range(3):
            for j in range(3):
                d.ellipse([432 + i * 30, y - 38 + j * 30, 452 + i * 30, y - 18 + j * 30], fill=INK)
        arrow(d, (720, 300), (720, 520), PINK, 12, 34)
    return im


def v_grow(lt, b):
    im, d = X.new_card()
    if b['vis'] == 'grow':
        title(d, 'WASSER WÄCHST!', 96)
        glass(d, 120, 230, 260, 320, 0.7)
        label(d, (250, 600), 'WASSER', 48, INK, FA)
        arrow(d, (420, 400), (520, 400), PINK, 12, 34)
        k = ease_back(min(1, lt / 0.6))
        s = 1.0 + 0.25 * k
        ice_cube(d, 720, 390, 1.35 * s)
        label(d, (720, 600), 'EIS', 48, INK, FA)
    else:
        title(d, '+ 9 %', 130, PINK)
        glass(d, 110, 230, 240, 330, 0.6)
        label(d, (230, 395), '10 L', 64, WHITE, FA, stroke=4)
        arrow(d, (380, 400), (480, 400), INK, 12, 34)
        k = ease_out(min(1, lt / 1.0))
        top = 560 - 330 * (0.6 + 0.06 * k)
        d.rectangle([540, top, 780, 560], fill=ICE, outline=INK, width=7)
        label(d, (660, (top + 560) / 2), '≈ 11 L', 64, INK, FA)
        label(d, (660, 610), 'EIS', 46, INK, FA)
    return im


def v_bonds(lt, b):
    im, d = X.new_card()
    title(d, 'WASSERSTOFFBRÜCKEN', 78)
    pos = [(250, 300, 0.3), (650, 300, 2.8), (450, 520, -1.6)]
    for (x, y, a) in pos:
        molecule(d, x, y, 1.3, a + 0.1 * math.sin(lt * 3))
    on = (lt * 2) % 1 < 0.7
    if on:
        for (a, c) in ((0, 1), (1, 2), (0, 2)):
            ax, ay, _ = pos[a]; cx_, cy_, _ = pos[c]
            n = 7
            for i in range(1, n):
                if i % 2:
                    x = ax + (cx_ - ax) * i / n; y = ay + (cy_ - ay) * i / n
                    d.ellipse([x - 14, y - 14, x + 14, y + 14], fill=YEL, outline=INK, width=4)
    label(d, (470, 615), 'winzige Klebestellen', 44, PINK, FB)
    return im


def hexgrid(d, lt, holes=False):
    r = 85
    cxs = [(250, 260), (420, 260), (590, 260), (335, 408), (505, 408), (675, 408), (250, 556), (420, 556), (590, 556)]
    n = min(len(cxs), int(lt * 10) + 2)
    for (hx, hy) in cxs[:n]:
        pts = [(hx + r * math.cos(math.pi / 6 + k * math.pi / 3), hy + r * math.sin(math.pi / 6 + k * math.pi / 3)) for k in range(6)]
        if holes:
            d.polygon(pts, fill=(235, 250, 255))
        d.line(pts + [pts[0]], fill=ICE_D, width=10)
        for (px, py) in pts:
            d.ellipse([px - 16, py - 16, px + 16, py + 16], fill=OX, outline=INK, width=4)
        if holes and (lt * 2 + hx) % 2 < 1.4:
            d.ellipse([hx - 12, hy - 12, hx + 12, hy + 12], outline=PINK, width=5)


def v_lattice(lt, b):
    im, d = X.new_card()
    if b['vis'] == 'lattice':
        title(d, 'SECHSECKGITTER', 92)
        hexgrid(d, lt)
    else:
        title(d, 'VOLLER LÜCKEN', 96)
        hexgrid(d, 2.0, holes=True)
        if lt > 0.5:
            badge(d, 470, 630, 'LEICHTER', 52, YEL, lt, h=80)
    return im


def v_iceberg(lt, b):
    im, d = X.new_card()
    title(d, '90 % UNTER WASSER', 88)
    wl = 290
    d.rectangle([20, wl, CW - 30, CH - 30], fill=WATER)
    bob = 6 * math.sin(lt * 2)
    d.polygon([(400, wl + bob), (450, 200 + bob), (520, 230 + bob), (560, wl + bob)], fill=WHITE, outline=INK)
    d.polygon([(330, wl + bob), (610, wl + bob), (680, 470 + bob), (580, 620 + bob), (360, 610 + bob), (280, 450 + bob)],
              fill=ICE, outline=INK)
    d.line([(20, wl), (CW - 30, wl)], fill=INK, width=6)
    label(d, (770, 250), '10 %', 54, INK, FA)
    label(d, (800, 460), '90 %', 70, WHITE, FA, stroke=5)
    return im


def v_four(lt, b):
    im, d = X.new_card()
    title(d, 'AM SCHWERSTEN: 4 °C', 86)
    thermo(d, 190, 380, 360, 0.45, RED)
    k = ease_out(min(1, lt / 0.8))
    bars(d, [('0 °C', 0.7, CYAN, 'leichter'), ('4 °C', 0.7 + 0.28 * k, PINK, 'MAX')], x0=470, y0=300, w=400, h=78, gap=170, lw=46)
    return im


def v_lake(lt, b):
    im, d = X.new_card()
    vis = b['vis']
    if vis == 'lake':
        title(d, '4 °C SINKT AB', 92); lake(d, lt, 'sink')
    elif vis == 'lake2':
        title(d, 'EIS OBEN', 100); lake(d, lt, 'top')
    elif vis == 'lid':
        title(d, 'EIN DECKEL', 100); lake(d, lt, 'lid')
    elif vis == 'sink':
        title(d, 'EIS SINKT?', 100)
        if lt < 1.0:
            lake(d, lt, 'top')
            y = 250 + 300 * ease_out(min(1, lt))
            ice_cube(d, 470, y, 0.8)
        else:
            lake(d, lt, 'solid')
            label(d, (470, 612), 'ALLES GEFROREN', 46, PINK, FA)
    else:
        title(d, 'KEINE CHANCE', 96); lake(d, lt, 'solid')
        cross(d, 820, 140, 40, 14)
    return im


def v_pipe(lt, b):
    im, d = X.new_card()
    title(d, 'ROHR GEPLATZT!', 96)
    d.rectangle([60, 300, 880, 440], fill=GREY, outline=INK, width=8)
    d.rectangle([75, 318, 865, 422], fill=ICE)
    burst = lt > 0.7
    if burst:
        d.polygon([(430, 300), (470, 230), (500, 300), (540, 250), (560, 300)], fill=ICE, outline=INK)
        for k in range(8):
            a = -math.pi / 2 + (k - 3.5) * 0.3
            r0, r1 = 60, 120 + 30 * math.sin(lt * 8 + k)
            d.line([(490 + r0 * math.cos(a), 280 + r0 * math.sin(a)), (490 + r1 * math.cos(a), 280 + r1 * math.sin(a))], fill=WATER, width=10)
        label(d, (470, 560), 'KNACK!', 80, PINK, FA)
    else:
        for x in (200, 470, 740):
            arrow(d, (x, 370), (x, 470), PINK, 10, 28)
    return im


def v_outro(lt, b):
    im, d = X.new_card()
    title(d, 'SCHWEIZER EIS', 96)
    s = 1.0 + 0.04 * math.sin(lt * 4)
    cx, cy = 470, 400
    d.polygon([(cx - 280 * s, cy + 150 * s), (cx + 280 * s, cy + 150 * s), (cx + 280 * s, cy - 40 * s), (cx - 280 * s, cy - 150 * s)],
              fill=ICE, outline=INK)
    d.line([(cx - 280 * s, cy + 150 * s), (cx + 280 * s, cy + 150 * s), (cx + 280 * s, cy - 40 * s), (cx - 280 * s, cy - 150 * s),
            (cx - 280 * s, cy + 150 * s)], fill=INK, width=8)
    for (hx, hy, r) in ((-170, 20, 40), (-40, 80, 30), (90, -10, 45), (200, 90, 28), (-150, -80, 22), (10, -40, 20)):
        d.ellipse([cx + hx * s - r, cy + hy * s - r, cx + hx * s + r, cy + hy * s + r], fill=(235, 250, 255), outline=ICE_D, width=6)
    head_y = 612
    label(d, (470, head_y), 'voller Löcher = schwimmt', 44, PINK, FB)
    return im


VISUALS = {'teaser': v_teaser, 'normal': v_normal, 'normal2': v_normal, 'grow': v_grow, 'nine': v_grow,
           'bonds': v_bonds, 'lattice': v_lattice, 'holes': v_lattice, 'iceberg': v_iceberg, 'four': v_four,
           'lake': v_lake, 'lake2': v_lake, 'lid': v_lake, 'sink': v_lake, 'dead': v_lake, 'pipe': v_pipe,
           'outro': v_outro}
