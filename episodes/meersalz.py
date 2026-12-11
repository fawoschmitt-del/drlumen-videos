# Folge: Warum ist das Meer salzig?
import math
import explainer as X
from shapes import *

TITLE = "Warum ist das Meer salzig?"
SLUG = 'meersalz'
CAPTION = ("Das Salz im Meer kommt aus Steinen 🪨🌊 Auf dem Land verteilt wäre es so hoch wie ein Hochhaus. "
           "#wissen #wusstestdu #lernenmittiktok #meer #ozean #fakten")
SOURCES = [
    'https://www.usgs.gov/water-science-school/science/why-ocean-salty',
    'https://www.usgs.gov/faqs/why-ocean-salty',
    'https://oceanservice.noaa.gov/facts/riversnotsalty.html',
    'https://oceanliteracy.unesco.org/ocean-salty',
    'https://www.whoi.edu/ocean-learning-hub/ocean-facts/what-makes-the-ocean-salty/',
]
BEATS = [
    ('BIG:DAS SALZ|IM MEER|KOMMT AUS|STEINEN', 'point', "Das Salz im Meer kommt aus *Steinen*."),
    ('teaser',   'point', "Holt man es raus, läge auf allem Land eine Salzschicht, so hoch wie ein *Hochhaus*."),
    ('intro',    'up',    "Ich bin Doktor Lumen. Folg mir, und du kriegst jeden Tag ein neues *Alltagsrätsel*."),
    ('salty',    'shrug', "Meerwasser besteht im Schnitt zu dreieinhalb Prozent aus *Salz*."),
    ('gram',     'down',  "Das sind etwa fünfunddreißig Gramm in jedem *Kilo* Meerwasser."),
    ('rain',     'point', "Aber woher kommt das ganze Salz? Alles fängt mit *Regen* an."),
    ('acid',     'down',  "Regen nimmt Kohlendioxid aus der Luft auf. Dadurch wird er ganz leicht *sauer*."),
    ('rock',     'point', "Dieser saure Regen nagt an Steinen und löst winzige Teilchen *heraus*."),
    ('river',    'up',    "Flüsse tragen sie ins Meer. Weltweit rund vier *Milliarden* Tonnen Salz pro Jahr."),
    ('fresh',    'shrug', "Moment, warum schmecken Flüsse dann nicht salzig? Weil Regen sie ständig *nachfüllt*."),
    ('trap',     'point', "Das Meer dagegen ist die Endstation. Wasser verdunstet, aber das Salz bleibt *drin*."),
    ('nacl',     'down',  "Über neunzig Prozent davon sind Natrium und Chlorid. Zusammen: *Kochsalz*."),
    ('vents',    'up',    "Jetzt wird's verrückt. Tief am Meeresboden gibt es heiße *Quellen*."),
    ('vents2',   'point', "Meerwasser sickert in die Erdkruste, wird heiß und löst Minerale aus dem *Gestein*."),
    ('cycle',    'shrug', "Forscher schätzen: Alle zehn bis zwanzig Millionen Jahre fließt das ganze Meer einmal *hindurch*."),
    ('balance',  'point', "Wird das Meer also immer salziger? Wahrscheinlich *nicht*."),
    ('sediment', 'down',  "Ungefähr so viel Salz, wie dazukommt, landet als Ablagerung auf dem *Meeresboden*."),
    ('dead',     'point', "Ganz anders im Toten Meer. Kein Weg nach draußen, nur Verdunstung. Darum ist es extrem *salzig*."),
    ('tower',    'up',    "Und das Salz aller Ozeane, verteilt übers Land? Über hundertsechzig Meter hoch, wie ein *Hochhaus*."),
    ('outro',    'shrug', "Wenn du also Meerwasser schluckst, trinkst du ein kleines Stück *Gebirge*."),
]

WATER = (70, 150, 235); WATER_D = (40, 100, 190); SALT = (222, 222, 236); ROCK = (150, 140, 135); ROCK_D = (110, 100, 95)
SAND = (230, 200, 140); SKY = (200, 230, 255); LAVA = (255, 110, 50); MUD = (140, 110, 80)


def sea(d, top=330, lt=0.0, col=WATER):
    pts = [(20, CH - 30)]
    for i in range(0, 21):
        x = 20 + i * (CW - 50) / 20
        pts.append((x, top + 10 * math.sin(lt * 3 + i * 0.9)))
    pts.append((CW - 30, CH - 30))
    d.polygon(pts, fill=col)
    d.line(pts[1:-1], fill=INK, width=6, joint='curve')


def rock(d, cx, cy, s=1.0, col=ROCK):
    pts = [(cx - 120 * s, cy + 70 * s), (cx - 100 * s, cy - 30 * s), (cx - 40 * s, cy - 80 * s), (cx + 50 * s, cy - 70 * s),
           (cx + 115 * s, cy - 10 * s), (cx + 125 * s, cy + 70 * s)]
    d.polygon(pts, fill=col, outline=INK)
    d.line(pts + [pts[0]], fill=INK, width=int(7 * s), joint='curve')
    d.line([(cx - 40 * s, cy - 20 * s), (cx + 10 * s, cy + 10 * s), (cx + 60 * s, cy - 5 * s)], fill=ROCK_D, width=int(6 * s))


def drop(d, cx, cy, s=1.0, col=CYAN):
    d.polygon([(cx, cy - 34 * s), (cx - 20 * s, cy + 2 * s), (cx + 20 * s, cy + 2 * s)], fill=col)
    d.ellipse([cx - 20 * s, cy - 16 * s, cx + 20 * s, cy + 22 * s], fill=col, outline=INK, width=int(4 * s))


def cloud(d, cx, cy, s=1.0, col=WHITE):
    for (dx, dy, r) in ((-80, 10, 55), (-20, -25, 70), (55, 0, 60), (100, 20, 45)):
        d.ellipse([cx + (dx - r) * s, cy + (dy - r) * s, cx + (dx + r) * s, cy + (dy + r) * s], fill=col, outline=INK, width=int(6 * s))
    for (dx, dy, r) in ((-80, 10, 50), (-20, -25, 65), (55, 0, 55), (100, 20, 40)):
        d.ellipse([cx + (dx - r) * s, cy + (dy - r) * s, cx + (dx + r) * s, cy + (dy + r) * s], fill=col)


def grain(d, x, y, r=10, col=SALT):
    d.rectangle([x - r, y - r, x + r, y + r], fill=col, outline=INK, width=3)


def tower_bldg(d, x0, base, w, h, floors=40, lit=1.0):
    d.rectangle([x0, base - h, x0 + w, base], fill=(130, 150, 190), outline=INK, width=6)
    rows = int(floors * lit)
    for f in range(rows):
        y = base - 8 - (f + 1) * (h - 16) / floors
        d.line([(x0 + 12, y), (x0 + w - 12, y)], fill=YEL, width=3)


def vent(d, cx, base, lt):
    d.polygon([(cx - 70, base), (cx - 35, base - 200), (cx + 35, base - 200), (cx + 70, base)], fill=(80, 70, 70), outline=INK)
    d.line([(cx - 70, base), (cx - 35, base - 200), (cx + 35, base - 200), (cx + 70, base)], fill=INK, width=7)
    for k in range(6):
        p = (lt * 0.8 + k / 6) % 1
        r = 25 + 45 * p
        y = base - 220 - 170 * p
        x = cx + 30 * math.sin(lt * 2 + k)
        c = int(60 + 120 * p)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(c, c, c + 10))


# ------------------------------------------------------------------ cards
def v_teaser(lt, b):
    im, d = X.new_card()
    title(d, 'SALZ SO HOCH?!', 96)
    base = 600
    d.rectangle([20, base, CW - 30, CH - 30], fill=(140, 200, 110))
    k = ease_out(min(1, lt / 1.2))
    h = 360 * k
    d.rectangle([20, base - h, CW - 30, base], fill=SALT)
    for i in range(int(h / 40)):
        for j in range(14):
            d.rectangle([40 + j * 64 + (i % 2) * 30, base - 25 - i * 40, 50 + j * 64 + (i % 2) * 30, base - 15 - i * 40], fill=WHITE)
    d.line([(20, base - h), (CW - 30, base - h)], fill=INK, width=6)
    tower_bldg(d, 640, base, 130, 360, 40, 1.0)
    person_x = 120
    d.ellipse([person_x - 18, base - 70, person_x + 18, base - 34], fill=SKIN, outline=INK, width=4)
    d.line([(person_x, base - 34), (person_x, base)], fill=INK, width=8)
    if lt > 1.0:
        label(d, (330, 400), 'SALZ', 80, PINK, FA)
    return im


def v_salty(lt, b):
    im, d = X.new_card()
    if b['vis'] == 'salty':
        title(d, '3,5 % SALZ', 110, PINK)
        # glass of sea water with salt slice
        x0, y0, w, h = 300, 200, 340, 400
        d.rectangle([x0, y0 + 40, x0 + w, y0 + h], fill=WATER)
        k = 0.3 + 0.7 * ease_out(min(1, lt / 0.8))
        d.rectangle([x0, y0 + h - 40 * k, x0 + w, y0 + h], fill=SALT, outline=INK, width=4)
        d.line([(x0, y0), (x0, y0 + h), (x0 + w, y0 + h), (x0 + w, y0)], fill=INK, width=8)
        label(d, (x0 + w + 120, y0 + h - 20), 'SALZ', 48, INK, FA)
        label(d, (x0 + w / 2, y0 + 180), '96,5 %', 60, WHITE, FA, stroke=4)
        label(d, (x0 + w / 2, y0 + 250), 'WASSER', 46, WHITE, FA, stroke=4)
    else:
        title(d, '35 GRAMM PRO KILO', 86)
        # scale
        d.rounded_rectangle([140, 470, 420, 540], 16, fill=GREY, outline=INK, width=7)
        d.rectangle([180, 300, 380, 470], fill=WATER, outline=INK, width=7)
        label(d, (280, 385), '1 KG', 60, WHITE, FA, stroke=4)
        label(d, (280, 590), 'MEERWASSER', 42, INK, FA)
        arrow(d, (450, 400), (550, 400), PINK, 12, 34)
        n = min(35, int(lt * 30) + 1)
        for i in range(n):
            gx = 620 + (i % 7) * 36; gy = 520 - (i // 7) * 36
            grain(d, gx, gy, 14)
        label(d, (730, 590), '35 g SALZ', 48, PINK, FA)
    return im


def v_rain(lt, b):
    im, d = X.new_card()
    if b['vis'] == 'rain':
        title(d, 'ES FÄNGT MIT REGEN AN', 78)
        cloud(d, 470, 270, 1.1)
        for k in range(10):
            x = 230 + k * 52
            y = 330 + ((lt * 300 + k * 47) % 260)
            drop(d, x, y, 0.8)
    else:
        title(d, 'LEICHT SAUER', 100)
        cloud(d, 300, 240, 1.0)
        label(d, (720, 230), 'CO₂', 80, DGREY, FA)
        arrow(d, (640, 250), (450, 250), DGREY, 10, 30)
        p = (lt * 0.7) % 1
        drop(d, 300, 360 + 160 * p, 1.6, (180, 240, 120))
        label(d, (620, 470), 'KOHLENSÄURE', 52, PINK, FA)
        sub(d, 'CO₂ + Wasser = schwache Säure', 615, 42)
    return im


def v_rock(lt, b):
    im, d = X.new_card()
    title(d, 'REGEN NAGT AN STEIN', 82)
    rock(d, 330, 420, 1.6)
    for k in range(6):
        x = 220 + k * 45
        y = 190 + ((lt * 260 + k * 40) % 120)
        drop(d, x, y, 0.6, (180, 240, 120))
    # particles leaving the rock
    for k in range(7):
        p = (lt * 0.6 + k / 7) % 1
        x = 480 + 380 * p
        y = 470 + 20 * math.sin(k + lt * 4)
        d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=[PINK, YEL, CYAN][k % 3], outline=INK, width=3)
    label(d, (700, 590), 'gelöste Teilchen', 44, PINK, FB)
    return im


def v_river(lt, b):
    im, d = X.new_card()
    if b['vis'] == 'river':
        title(d, '4 MILLIARDEN TONNEN', 84)
        # mountain -> river -> sea
        d.polygon([(30, 560), (190, 220), (350, 560)], fill=ROCK, outline=INK)
        d.polygon([(150, 300), (190, 220), (230, 300)], fill=WHITE)
        d.line([(30, 560), (190, 220), (350, 560)], fill=INK, width=7)
        pts = [(220, 400), (330, 450), (420, 420), (520, 480), (600, 470)]
        d.line(pts, fill=WATER, width=40, joint='curve')
        d.rectangle([600, 380, CW - 30, CH - 30], fill=WATER)
        d.line([(600, 380), (CW - 30, 380)], fill=INK, width=6)
        for k in range(5):
            p = (lt * 0.5 + k / 5) % 1
            i = min(len(pts) - 2, int(p * (len(pts) - 1)))
            f = p * (len(pts) - 1) - i
            x = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f
            y = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f
            grain(d, x, y, 9)
        label(d, (770, 600), 'PRO JAHR', 50, WHITE, FA, stroke=4)
    else:
        title(d, 'FLUSS: NIE SALZIG?', 86)
        cloud(d, 470, 210, 0.9)
        for k in range(8):
            drop(d, 320 + k * 42, 290 + ((lt * 200 + k * 30) % 90), 0.6)
        d.rectangle([60, 430, CW - 70, 540], fill=WATER, outline=INK, width=6)
        for k in range(6):
            x = 60 + ((lt * 260 + k * 150) % (CW - 130))
            arrow(d, (x, 485), (x + 70, 485), WHITE, 8, 22)
        label(d, (470, 610), 'ständig frisch nachgefüllt', 44, PINK, FB)
    return im


def v_trap(lt, b):
    im, d = X.new_card()
    title(d, 'ENDSTATION MEER', 92)
    sea(d, 380, lt)
    # vapour rising (water) but salt stays
    for k in range(5):
        p = (lt * 0.6 + k / 5) % 1
        x = 180 + k * 140
        y = 360 - 170 * p
        drop(d, x, y, 0.55)
    label(d, (800, 200), 'H₂O ↑', 54, BLUE, FA)
    for k in range(14):
        grain(d, 100 + (k % 7) * 120, 470 + (k // 7) * 80, 12)
    badge(d, 470, 620, 'SALZ BLEIBT', 50, YEL, lt, h=76)
    return im


def v_nacl(lt, b):
    im, d = X.new_card()
    title(d, 'NATRIUM + CHLORID', 84)
    for i in range(4):
        for j in range(3):
            x = 260 + i * 140; y = 260 + j * 130
            na = (i + j) % 2 == 0
            r = 38 if na else 54
            d.ellipse([x - r, y - r, x + r, y + r], fill=(180, 140, 255) if na else (120, 230, 140), outline=INK, width=5)
            label(d, (x, y), 'Na' if na else 'Cl', 34 if na else 40, INK, FA)
    if lt > 0.5:
        badge(d, 470, 630, '= KOCHSALZ', 52, YEL, lt, h=80)
    return im


def v_vents(lt, b):
    im, d = X.new_card()
    vis = b['vis']
    if vis == 'vents':
        title(d, 'HEISSE QUELLEN', 96)
        d.rectangle([20, 160, CW - 30, CH - 30], fill=WATER_D)
        d.rectangle([20, 560, CW - 30, CH - 30], fill=MUD)
        vent(d, 470, 570, lt)
        label(d, (760, 500), 'TIEFSEE', 46, WHITE, FA, stroke=4)
    elif vis == 'vents2':
        title(d, 'WASSER IM GESTEIN', 86)
        d.rectangle([20, 170, CW - 30, 330], fill=WATER_D)
        d.rectangle([20, 330, CW - 30, 560], fill=ROCK_D)
        d.rectangle([20, 560, CW - 30, CH - 30], fill=LAVA)
        label(d, (470, 610), 'HEISS', 56, INK, FA)
        pts = [(150, 330), (220, 450), (380, 520), (560, 470), (720, 330)]
        p = min(1, lt / 1.6)
        n = max(2, int(p * len(pts)) + 1)
        d.line(pts[:n], fill=CYAN, width=18, joint='curve')
        if lt > 1.2:
            for k in range(4):
                d.ellipse([700 + k * 30 - 10, 280 - k * 25 - 10, 700 + k * 30 + 10, 280 - k * 25 + 10], fill=YEL, outline=INK, width=3)
            label(d, (560, 240), '+ MINERALE', 46, YEL, FA, stroke=4)
    else:
        title(d, 'DAS GANZE MEER', 96)
        cx, cy, r = 470, 390, 200
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=WATER, width=40)
        a = lt * 2.2
        d.ellipse([cx + r * math.cos(a) - 30, cy + r * math.sin(a) - 30, cx + r * math.cos(a) + 30, cy + r * math.sin(a) + 30],
                  fill=YEL, outline=INK, width=5)
        label(d, (cx, cy - 25), '10–20', 72, PINK, FA)
        label(d, (cx, cy + 45), 'Mio. Jahre', 46, INK, FA)
    return im


def v_balance(lt, b):
    im, d = X.new_card()
    if b['vis'] == 'balance':
        title(d, 'IMMER SALZIGER?', 92)
        ang = 0.05 * math.sin(lt * 3)
        cx, cy = 470, 300
        d.polygon([(cx - 40, 560), (cx + 40, 560), (cx, cy)], fill=GREY, outline=INK)
        dx, dy = 300 * math.cos(ang), 300 * math.sin(ang)
        d.line([(cx - dx, cy - dy), (cx + dx, cy + dy)], fill=INK, width=12)
        for sg, txt in ((-1, 'REIN'), (1, 'RAUS')):
            px, py = cx + sg * dx, cy + sg * dy
            d.line([(px, py), (px, py + 90)], fill=INK, width=5)
            d.rounded_rectangle([px - 90, py + 90, px + 90, py + 160], 14, fill=SALT, outline=INK, width=6)
            label(d, (px, py + 125), txt, 44, INK, FA)
        if lt > 0.6:
            label(d, (470, 620), 'eher im Gleichgewicht', 44, PINK, FB)
    else:
        title(d, 'AB AUF DEN BODEN', 90)
        d.rectangle([20, 170, CW - 30, 520], fill=WATER)
        k = min(1, lt / 2.0)
        d.rectangle([20, 520 - 60 * k, CW - 30, CH - 30], fill=SAND)
        d.line([(20, 520 - 60 * k), (CW - 30, 520 - 60 * k)], fill=INK, width=5)
        for i in range(8):
            p = (lt * 0.5 + i / 8) % 1
            grain(d, 90 + i * 105, 190 + (320 - 60 * k) * p, 10)
        label(d, (470, 620), 'Ablagerungen', 48, INK, FA)
    return im


def v_dead(lt, b):
    im, d = X.new_card()
    title(d, 'TOTES MEER', 100)
    d.rectangle([20, 170, CW - 30, CH - 30], fill=SAND)
    d.ellipse([140, 300, 800, 590], fill=(110, 190, 220), outline=INK, width=7)
    d.ellipse([140, 300, 800, 590], outline=SALT, width=16)
    d.ellipse([140, 300, 800, 590], outline=INK, width=4)
    # sun
    d.ellipse([760, 175, 870, 285], fill=YEL, outline=INK, width=6)
    for k in range(4):
        p = (lt * 0.7 + k / 4) % 1
        drop(d, 330 + k * 100, 420 - 160 * p, 0.5)
    cross(d, 80, 235, 30, 10)
    label(d, (125, 235), 'kein Abfluss', 40, INK, FB, anchor='lm')
    return im


def v_tower(lt, b):
    im, d = X.new_card()
    title(d, 'ÜBER 160 METER', 96)
    base = 620
    tower_bldg(d, 560, base, 170, 430, 40, min(1, lt / 1.2))
    k = ease_out(min(1, lt / 1.0))
    d.rectangle([40, base - 430 * k, 500, base], fill=SALT, outline=INK, width=6)
    label(d, (270, base - 215 * k), 'SALZ', 70, PINK, FA)
    label(d, (835, 540), '40', 60, INK, FA); label(d, (835, 595), 'STOCK', 36, INK, FA)
    return im


def v_outro(lt, b):
    im, d = X.new_card()
    title(d, 'PROST, GEBIRGE!', 96)
    # mountain inside a glass
    x0, y0, w, h = 280, 210, 380, 400
    d.rectangle([x0, y0 + 60, x0 + w, y0 + h], fill=WATER)
    s = 1.0 + 0.04 * math.sin(lt * 4)
    d.polygon([(x0 + 40, y0 + h - 10), (x0 + w / 2, y0 + 120 / s), (x0 + w - 40, y0 + h - 10)], fill=ROCK, outline=INK)
    d.polygon([(x0 + w / 2 - 45, y0 + 190), (x0 + w / 2, y0 + 120 / s), (x0 + w / 2 + 45, y0 + 190)], fill=WHITE)
    d.line([(x0, y0), (x0, y0 + h), (x0 + w, y0 + h), (x0 + w, y0)], fill=INK, width=8)
    d.line([(x0 + w - 80, y0 - 40), (x0 + w - 140, y0 + 250)], fill=PINK, width=16)
    return im


VISUALS = {'teaser': v_teaser, 'salty': v_salty, 'gram': v_salty, 'rain': v_rain, 'acid': v_rain, 'rock': v_rock,
           'river': v_river, 'fresh': v_river, 'trap': v_trap, 'nacl': v_nacl, 'vents': v_vents, 'vents2': v_vents,
           'cycle': v_vents, 'balance': v_balance, 'sediment': v_balance, 'dead': v_dead, 'tower': v_tower,
           'outro': v_outro}
