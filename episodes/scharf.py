# Folge: Warum brennt scharfes Essen im Mund?   (Capsaicin, Hitzesensor TRPV1, Vögel, Milch)
import math
import explainer as X
from shapes import *

TITLE = "Warum brennt scharfes Essen im Mund?"
SLUG = 'scharf'
CAPTION = ("Dein Mund brennt – aber er ist gar nicht heiß 🌶️🔥 Und Vögel spüren davon nichts. "
           "#wissen #wusstestdu #lernenmittiktok #chili #essen #fakten")
SOURCES = [
    'https://www.nobelprize.org/prizes/medicine/2021/press-release/',
    'https://archive.news.ufl.edu/articles/2001/07/for-peppers-hot-quite-literally-the-spice-of-life-uf-research-shows.html',
    'https://www.nature.com/articles/35086653',
    'https://www.psu.edu/news/research/story/proteins-milk-not-just-fat-may-help-reduce-oral-burn-spicy-food',
    'https://theconversation.com/why-doesnt-water-help-with-spicy-food-what-about-milk-or-beer-226624',
]
BEATS = [
    ('BIG:SCHARFES ESSEN|LÜGT|DICH AN!', 'point', "Scharfes Essen *lügt* dich an."),
    ('teaser',   'point', "Ein Vogel frisst Chilis wie Gummibärchen. Und spürt *nichts*."),
    ('intro',    'up',    "Ich bin Doktor Lumen. Folg mir, und du kriegst jeden Tag ein neues *Alltagsrätsel*."),
    ('fire',     'shrug', "Du beißt in eine Chili, und dein Mund steht in *Flammen*."),
    ('thermo',   'point', "Aber miss mal nach: Deine Zunge ist kein bisschen *heißer* geworden."),
    ('capsa',    'point', "Schuld ist ein Stoff in der Schote. Er heißt *Capsaicin*."),
    ('sensor',   'down',  "In deinem Mund sitzen winzige *Hitzemelder*, auf den Nervenenden."),
    ('soup',     'point', "Die schlagen Alarm, wenn etwas zu heiß ist. Zum Beispiel frische *Suppe*."),
    ('key',      'up',    "Capsaicin passt wie ein *Schlüssel* genau in diesen Melder."),
    ('alarm',    'point', "Der Melder springt an, und dein Gehirn denkt: *Feuer*! Obwohl da gar keins ist."),
    ('sweat',    'shrug', "Darum schwitzt du und kriegst einen roten Kopf. Dein Körper will sich *abkühlen*."),
    ('nobel',    'up',    "Jetzt wird's verrückt. Für die Entdeckung dieses Melders gab es den *Nobelpreis*."),
    ('nobel2',   'point', "Zweitausendeinundzwanzig. Und gefunden hat man ihn mit Hilfe von, na klar, *Chili*."),
    ('desert',   'point', "Zurück zum Vogel. In der Wüste von Arizona beobachteten Forscher wilde *Chilis*."),
    ('rats',     'down',  "Wüstenmäuse und Ratten ließen die Früchte liegen. Vögel fraßen sie *begeistert*."),
    ('birdok',   'up',    "Denn Vögeln macht das Capsaicin *nichts* aus."),
    ('seeds',    'point', "Und das ist der Trick der Pflanze: Mäuse zerkauen die Samen. Bei Vögeln kommen sie *heil* wieder raus."),
    ('water',    'shrug', "Und wenn's bei dir brennt? Wasser bringt wenig. Capsaicin mag Wasser nicht, es ist wie *Öl*."),
    ('milk',     'point', "Besser ist Milch. Ihr Eiweiß schnappt sich das Capsaicin. Sogar *Magermilch* hilft."),
    ('outro',    'shrug', "Die Chili hat dich also reingelegt. Du bist halt kein *Vogel*."),
]

CHILI = (225, 40, 50); STEM = (60, 160, 70); FLAME = (255, 120, 30); MILK = (250, 250, 245); SAND = (240, 205, 140)


def chili(d, cx, cy, s=1.0, ang=0.0, col=CHILI):
    """a curved chili pod, stem at the top-left"""
    pts = []
    for i in range(13):
        u = i / 12
        x = -150 + 300 * u; y = 60 * math.sin(u * math.pi * 0.9) - 20
        w = 52 * (1 - u) ** 0.8 + 6
        pts.append((x, y, w))
    top = [(x, y - w) for x, y, w in pts]; bot = [(x, y + w) for x, y, w in reversed(pts)]
    ca, sa = math.cos(ang), math.sin(ang)
    P = [(cx + (x * ca - y * sa) * s, cy + (x * sa + y * ca) * s) for x, y in top + bot]
    d.polygon(P, fill=col, outline=INK, width=int(7 * s))
    # shine
    hx, hy = -60, -10
    d.line([(cx + ((hx + k * 8) * ca - (hy + 2 * k) * sa) * s, cy + ((hx + k * 8) * sa + (hy + 2 * k) * ca) * s) for k in range(8)],
           fill=(255, 140, 140), width=int(10 * s))
    # stem
    sx, sy = -150, -20
    S = [(sx + 5, sy - 45), (sx - 30, sy - 70), (sx - 60, sy - 60)]
    d.line([(cx + (x * ca - y * sa) * s, cy + (x * sa + y * ca) * s) for x, y in [(sx + 10, sy)] + S], fill=STEM, width=int(18 * s), joint='curve')
    d.ellipse([cx + ((sx - 20) * ca - (sy - 25) * sa) * s - 35 * s, cy + ((sx - 20) * sa + (sy - 25) * ca) * s - 25 * s,
               cx + ((sx - 20) * ca - (sy - 25) * sa) * s + 35 * s, cy + ((sx - 20) * sa + (sy - 25) * ca) * s + 25 * s],
              fill=STEM, outline=INK, width=int(5 * s))


def flame(d, cx, cy, s=1.0, lt=0.0, ph=0.0):
    k = 1 + 0.12 * math.sin(lt * 12 + ph)
    h = 150 * s * k; w = 70 * s
    d.polygon([(cx - w, cy), (cx - w * 0.6, cy - h * 0.5), (cx - w * 0.15, cy - h * 0.35), (cx, cy - h),
               (cx + w * 0.35, cy - h * 0.45), (cx + w * 0.7, cy - h * 0.6), (cx + w, cy)], fill=FLAME, outline=INK)
    d.ellipse([cx - w, cy - w * 0.9, cx + w, cy + w * 0.6], fill=FLAME, outline=INK, width=int(5 * s))
    d.ellipse([cx - w * 0.5, cy - w * 0.8, cx + w * 0.5, cy + w * 0.3], fill=YEL)


def mouth(d, cx, cy, s=1.0, lt=0.0, fire=False):
    d.ellipse([cx - 200 * s, cy - 110 * s, cx + 200 * s, cy + 130 * s], fill=(120, 30, 50), outline=INK, width=int(9 * s))
    d.ellipse([cx - 130 * s, cy + 10 * s, cx + 130 * s, cy + 120 * s], fill=(255, 120, 140), outline=INK, width=int(6 * s))
    for i in range(5):
        x = cx - 120 * s + i * 60 * s
        d.rounded_rectangle([x - 22 * s, cy - 110 * s, x + 22 * s, cy - 60 * s], int(8 * s), fill=WHITE, outline=INK, width=int(4 * s))
    if fire:
        for j, dx in enumerate((-90, 0, 90)):
            flame(d, cx + dx * s, cy + 40 * s - 20 * s * (j == 1), 0.75 * s, lt, j)


def bird(d, cx, cy, s=1.0, lt=0.0, col=(120, 110, 100), happy=True):
    d.polygon([(cx + 90 * s, cy + 10 * s), (cx + 230 * s, cy - 20 * s), (cx + 220 * s, cy + 40 * s)], fill=col, outline=INK)
    d.ellipse([cx - 120 * s, cy - 80 * s, cx + 130 * s, cy + 90 * s], fill=col, outline=INK, width=int(7 * s))
    d.ellipse([cx - 20 * s, cy - 30 * s, cx + 100 * s, cy + 60 * s], fill=(150, 140, 128), outline=INK, width=int(5 * s))
    d.ellipse([cx - 190 * s, cy - 170 * s, cx - 50 * s, cy - 30 * s], fill=col, outline=INK, width=int(7 * s))
    # long curved beak (thrasher)
    d.polygon([(cx - 180 * s, cy - 110 * s), (cx - 290 * s, cy - 60 * s), (cx - 300 * s, cy - 40 * s), (cx - 175 * s, cy - 80 * s)],
              fill=(60, 55, 50), outline=INK)
    d.ellipse([cx - 150 * s, cy - 135 * s, cx - 115 * s, cy - 100 * s], fill=(255, 170, 40), outline=INK, width=int(3 * s))
    d.ellipse([cx - 140 * s, cy - 125 * s, cx - 125 * s, cy - 110 * s], fill=INK)
    for lx in (-20, 40):
        d.line([(cx + lx * s, cy + 85 * s), (cx + lx * s, cy + 150 * s)], fill=INK, width=int(8 * s))
        d.line([(cx + lx * s - 25 * s, cy + 150 * s), (cx + lx * s + 25 * s, cy + 150 * s)], fill=INK, width=int(7 * s))


def mouse(d, cx, cy, s=1.0, lt=0.0):
    g = (190, 170, 150); pk = (255, 170, 190)
    d.line([(cx + 120 * s, cy + 30 * s), (cx + 200 * s, cy - 10 * s + 10 * s * math.sin(lt * 4)), (cx + 250 * s, cy + 30 * s)],
           fill=pk, width=int(10 * s), joint='curve')
    d.ellipse([cx - 130 * s, cy - 70 * s, cx + 140 * s, cy + 90 * s], fill=g, outline=INK, width=int(7 * s))
    d.ellipse([cx - 210 * s, cy - 80 * s, cx - 60 * s, cy + 40 * s], fill=g, outline=INK, width=int(7 * s))
    for ex in (-170, -95):
        d.ellipse([cx + ex * s - 42 * s, cy - 150 * s, cx + ex * s + 42 * s, cy - 66 * s], fill=pk, outline=INK, width=int(6 * s))
    d.ellipse([cx - 165 * s, cy - 45 * s, cx - 140 * s, cy - 20 * s], fill=INK)
    d.ellipse([cx - 228 * s, cy - 18 * s, cx - 198 * s, cy + 10 * s], fill=pk, outline=INK, width=int(5 * s))


def sensor(d, cx, cy, s=1.0, on=False, lt=0.0):
    """a receptor in a membrane: a little gate with a keyhole-shaped slot"""
    d.rectangle([cx - 160 * s, cy - 20 * s, cx + 160 * s, cy + 20 * s], fill=(255, 215, 150), outline=INK, width=int(5 * s))
    col = (255, 80 + int(60 * math.sin(lt * 14)), 60) if on else CYAN
    for dx in (-55, 55):
        d.rounded_rectangle([cx + dx * s - 40 * s, cy - 90 * s, cx + dx * s + 40 * s, cy + 90 * s], int(30 * s), fill=col, outline=INK, width=int(6 * s))
    d.polygon([(cx - 22 * s, cy - 60 * s), (cx + 22 * s, cy - 60 * s), (cx, cy - 20 * s)], fill=WHITE, outline=INK)


def molecule(d, cx, cy, s=1.0, col=CHILI):
    pts = [(-120, 0), (-60, -35), (0, 0), (60, -35), (120, 0)]
    d.line([(cx + x * s, cy + y * s) for x, y in pts], fill=INK, width=int(10 * s))
    for i, (x, y) in enumerate(pts):
        r = (30 if i % 2 == 0 else 22) * s
        d.ellipse([cx + x * s - r, cy + y * s - r, cx + x * s + r, cy + y * s + r], fill=col if i % 2 == 0 else WHITE, outline=INK, width=int(5 * s))


def glass(d, cx, cy, s=1.0, col=MILK, fill=0.75, label_=''):
    w, h = 110 * s, 230 * s
    d.polygon([(cx - w, cy - h / 2), (cx + w, cy - h / 2), (cx + w * 0.8, cy + h / 2), (cx - w * 0.8, cy + h / 2)], fill=(190, 215, 245), outline=INK)
    top = cy + h / 2 - h * fill
    d.polygon([(cx - w * (0.8 + 0.2 * fill) + 6, top), (cx + w * (0.8 + 0.2 * fill) - 6, top), (cx + w * 0.8 - 6, cy + h / 2 - 6), (cx - w * 0.8 + 6, cy + h / 2 - 6)],
              fill=col)
    d.line([(cx - w, cy - h / 2), (cx - w * 0.8, cy + h / 2), (cx + w * 0.8, cy + h / 2), (cx + w, cy - h / 2)], fill=INK, width=int(7 * s))
    if label_:
        label(d, (cx, cy + h / 2 + 50 * s), label_, int(46 * s), INK, FA)


# ------------------------------------------------------------------ cards
def v_teaser(lt, b):
    im, d = X.new_card()
    title(d, 'KEIN BRENNEN?!', 92)
    bird(d, 560, 380, 0.95, lt)
    for j in range(3):
        y = 330 + ((lt * 0.8 + j / 3) % 1) * 40
        chili(d, 140 + j * 20, 260 + j * 120, 0.42, 0.3)
    k = popk(lt, 0.5)
    label(d, (780, 600), '0 %', int(80 * max(0.2, k)), PINK, FA)
    sub(d, 'Brennen:', 600, 46)
    return im


def v_fire(lt, b):
    im, d = X.new_card()
    title(d, 'MUND IN FLAMMEN', 88)
    mouth(d, 470, 390, 1.15, lt, fire=lt > 0.25)
    return im


def v_thermo(lt, b):
    im, d = X.new_card()
    title(d, 'GAR NICHT HEISS', 90)
    thermo(d, 330, 360, 360, 0.42, RED)
    k = ease_out(min(1, lt / 0.6))
    label(d, (620, 300), '37 °C', int(110 * max(0.3, k)), INK, FA)
    label(d, (620, 420), 'wie immer', 52, DGREY, FB)
    if lt > 0.6:
        check(d, 620, 540, 50, 14)
    return im


def v_capsa(lt, b):
    im, d = X.new_card()
    title(d, 'CAPSAICIN', 104, CHILI)
    chili(d, 280, 360, 1.0, -0.15)
    k = popk(max(0, lt - 0.2), 0.5)
    if k > 0.02:
        molecule(d, 680, 360, 1.05 * max(0.05, k))
    arrow(d, (430, 360), (520, 360), PINK, 10, 30)
    sub(d, 'der Scharfmacher', 615, 46)
    return im


def v_sensor(lt, b):
    im, d = X.new_card()
    title(d, 'HITZEMELDER', 96)
    d.rounded_rectangle([60, 330, 870, 440], 50, fill=(255, 140, 160), outline=INK, width=7)
    label(d, (465, 480), 'ZUNGE', 40, DGREY, FA)
    n = min(5, 1 + int(lt * 6))
    for i in range(n):
        sensor(d, 140 + i * 165, 320, 0.45)
    # nerve
    d.line([(140, 440), (300, 540), (800, 560)], fill=YEL, width=14, joint='curve')
    sub(d, 'auf deinen Nervenenden', 620, 44)
    return im


def v_soup(lt, b):
    im, d = X.new_card()
    title(d, 'ZU HEISS!', 104, RED)
    d.chord([140, 260, 520, 560], 0, 180, fill=(250, 250, 250), outline=INK, width=8)
    d.ellipse([140, 360, 520, 450], fill=ORANGE, outline=INK, width=7)
    for j in range(3):
        x = 230 + j * 100; ph = lt * 3 + j
        d.line([(x + 15 * math.sin(ph + y / 30), 330 - y) for y in range(0, 120, 10)], fill=GREY, width=10)
    sensor(d, 720, 400, 0.7, on=True, lt=lt)
    if (lt * 3) % 1 < 0.6:
        label(d, (720, 240), '!!!', 80, RED, FA)
    return im


def v_key(lt, b):
    im, d = X.new_card()
    title(d, 'PASST GENAU', 96)
    sensor(d, 470, 450, 1.0, on=lt > 0.8, lt=lt)
    k = ease_out(min(1, lt / 0.8))
    my = 200 + (400 - 200) * k
    molecule(d, 470, my - 60, 0.7)
    d.polygon([(450, my - 25), (490, my - 25), (470, my + 10)], fill=CHILI, outline=INK)
    if lt > 0.8:
        label(d, (780, 300), 'KLICK', 56, PINK, FA)
    return im


def v_alarm(lt, b):
    im, d = X.new_card()
    title(d, 'FEUER?!', 110, RED)
    X.brain(d, 600, 360, 0.75, glow=[(-60, -40), (50, -60)] if (lt * 2) % 1 < 0.6 else None)
    for j, x in enumerate((150, 250)):
        flame(d, x, 520, 0.9, lt, j)
    if lt > 0.6:
        cross(d, 200, 420, 110, 18, INK)
        label(d, (200, 620), 'gar kein Feuer', 40, INK, FB)
    return im


def v_sweat(lt, b):
    im, d = X.new_card()
    title(d, 'ABKÜHLEN!', 104)
    k = min(1, lt / 0.8)
    col = (255, int(205 - 90 * k), int(170 - 90 * k))
    head(d, 470, 400, 1.2, 'o', lt, col=col)
    for j, (x, y) in enumerate(((290, 260), (640, 240), (660, 380))):
        yy = y + ((lt * 0.9 + j * 0.3) % 1) * 80
        d.polygon([(x, yy - 30), (x - 18, yy + 5), (x + 18, yy + 5)], fill=(120, 200, 255), outline=INK)
        d.ellipse([x - 18, yy - 10, x + 18, yy + 25], fill=(120, 200, 255), outline=INK, width=4)
    sub(d, 'Schwitzen  •  roter Kopf', 625, 44)
    return im


def v_nobel(lt, b):
    im, d = X.new_card()
    if b['vis'] == 'nobel':
        title(d, 'NOBELPREIS', 104)
        r = max(2, 170 * popk(lt, 0.6))
        d.ellipse([470 - r, 370 - r, 470 + r, 370 + r], fill=(245, 190, 50), outline=INK, width=9)
        if r > 100:
            d.ellipse([470 - r * 0.78, 370 - r * 0.78, 470 + r * 0.78, 370 + r * 0.78], outline=(200, 140, 30), width=6)
            label(d, (470, 370), '2021', 84, INK, FA)
        sub(d, 'Medizin', 610, 48)
    else:
        title(d, 'DANK CHILI', 104, CHILI)
        chili(d, 300, 380, 0.95, 0.2)
        sensor(d, 690, 400, 0.85, on=True, lt=lt)
        arrow(d, (460, 390), (560, 390), PINK, 10, 30)
        sub(d, 'David Julius  •  2021', 620, 44)
    return im


def v_desert(lt, b):
    im, d = X.new_card()
    if b['vis'] == 'desert':
        title(d, 'WÜSTE ARIZONA', 96)
        d.rounded_rectangle([40, 470, 890, 650], 30, fill=SAND, outline=INK, width=6)
        d.ellipse([700, 170, 820, 290], fill=YEL, outline=INK, width=6)
        # cactus
        d.rounded_rectangle([160, 260, 220, 520], 30, fill=STEM, outline=INK, width=6)
        d.rounded_rectangle([100, 330, 150, 430], 25, fill=STEM, outline=INK, width=6)
        d.rounded_rectangle([230, 300, 280, 400], 25, fill=STEM, outline=INK, width=6)
        # chili bush
        d.ellipse([400, 330, 680, 520], fill=(70, 150, 80), outline=INK, width=7)
        for j, (x, y) in enumerate(((470, 400), (560, 380), (620, 450), (520, 460))):
            chili(d, x, y, 0.18, 1.2 + 0.2 * j)
        sub(d, 'wilde Chilis', 610, 46)
    else:  # rats
        title(d, 'WER FRISST?', 100)
        mouse(d, 250, 400, 0.75, lt)
        cross(d, 250, 400, 120, 16, RED)
        bird(d, 660, 380, 0.7, lt)
        check(d, 680, 560, 50, 14)
        chili(d, 470, 560, 0.3, 0)
    return im


def v_birdok(lt, b):
    im, d = X.new_card()
    title(d, 'VOGEL: EGAL!', 100)
    bird(d, 520, 380, 1.05, lt)
    j = (lt * 1.2) % 1
    chili(d, 190 + 60 * j, 270 + 20 * j, 0.35, 0.6)
    badge(d, 470, 610, 'kein Brennen', 52, YEL, lt)
    return im


def v_seeds(lt, b):
    im, d = X.new_card()
    title(d, 'SAMEN-TAXI', 100)
    mouse(d, 230, 330, 0.6, lt)
    for j in range(5):
        x = 140 + j * 45
        d.polygon([(x, 520), (x + 20, 505), (x + 30, 530), (x + 8, 540)], fill=(240, 220, 160), outline=INK)
    label(d, (230, 600), 'zerkaut', 44, RED, FA)
    bird(d, 690, 330, 0.6, lt)
    for j in range(4):
        x = 610 + j * 50
        d.ellipse([x - 16, 505, x + 16, 535], fill=(245, 225, 160), outline=INK, width=4)
    if lt > 0.4:
        check(d, 820, 520, 34, 10)
    label(d, (690, 600), 'heil', 44, GRN, FA)
    return im


def v_water(lt, b):
    im, d = X.new_card()
    title(d, 'WASSER? NAJA.', 96)
    glass(d, 260, 360, 1.0, (140, 200, 255), 0.7, 'WASSER')
    # oil drops beading on water
    for j in range(5):
        x = 560 + j * 70; y = 330 + 25 * math.sin(lt * 3 + j)
        d.ellipse([x - 30, y - 22, x + 30, y + 22], fill=(250, 200, 60), outline=INK, width=5)
    label(d, (700, 450), 'wie Öl', 56, INK, FA)
    cross(d, 260, 330, 70, 14, RED) if lt > 0.5 else None
    return im


def v_milk(lt, b):
    im, d = X.new_card()
    title(d, 'MILCH HILFT', 100)
    glass(d, 260, 350, 1.0, MILK, 0.8, 'MILCH')
    glass(d, 640, 350, 1.0, (240, 245, 255), 0.8, 'MAGERMILCH')
    for x in (260, 640):
        if lt > 0.4:
            check(d, x, 230, 40, 12)
    return im


def v_outro(lt, b):
    im, d = X.new_card()
    title(d, 'REINGELEGT!', 104, CHILI)
    chili(d, 260, 380, 0.85, -0.3)
    # chili winks
    d.arc([200, 330, 240, 360], 200, 340, fill=INK, width=6)
    bird(d, 680, 380, 0.7, lt)
    label(d, (470, 610), 'Du bist kein Vogel', 52, INK, FA)
    return im


VISUALS = {'teaser': v_teaser, 'fire': v_fire, 'thermo': v_thermo, 'capsa': v_capsa, 'sensor': v_sensor,
           'soup': v_soup, 'key': v_key, 'alarm': v_alarm, 'sweat': v_sweat, 'nobel': v_nobel, 'nobel2': v_nobel,
           'desert': v_desert, 'rats': v_desert, 'birdok': v_birdok, 'seeds': v_seeds, 'water': v_water,
           'milk': v_milk, 'outro': v_outro}
