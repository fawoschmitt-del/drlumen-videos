# Folge: Warum knurrt dein Magen?   (Putzwelle MMC, Dünndarm, Motilin, leerer Bauch = Trommel, Ballon-Experiment 1912)
import math
import explainer as X
from shapes import *

TITLE = "Warum knurrt dein Magen?"
SLUG = 'magenknurren'
CAPTION = ("Dein Bauch knurrt nicht nur vor Hunger – er macht gerade sauber 🧹 Und ein Forscher hat dafür einen Ballon geschluckt 🎈 "
           "#wissen #wusstestdu #lernenmittiktok #körper #magen #fakten")
SOURCES = [
    'https://www.scientificamerican.com/article/why-does-your-stomach-gro/',
    'https://vivo.colostate.edu/hbooks/pathphys/digestion/stomach/mmcomplex.html',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC5137267',
    'https://www.livescience.com/health/food-diet/why-do-our-stomachs-growl',
    'https://time.com/3966643/stomach-growling/',
    'https://wellcomecollection.org/works/jf59cmsa',
    'https://www.gutenberg.org/ebooks/73932',
    'https://digfir-published.macmillanusa.com/myers11e/asset/img_ch11/Myers11e_ch11_fig_4.html',
]
BEATS = [
    ('BIG:DEIN BAUCH|KNURRT,|WEIL ER|PUTZT', 'point', "Dein Bauch knurrt, weil er gerade *putzt*."),
    ('teaser',   'point', "Und ein Forscher hat dafür sogar einen *Ballon* geschluckt."),
    ('intro',    'up',    "Ich bin Doktor Lumen. Folg mir, und du kriegst jeden Tag ein neues *Alltagsrätsel*."),
    ('greek',    'shrug', "Das Knurren hat einen Namen: *Borborygmus*. Die alten Griechen haben einfach das Geräusch nachgemacht."),
    ('where',    'point', "Und es kommt gar nicht nur aus dem Magen. Genauso oft knurrt dein *Dünndarm*."),
    ('squeeze',  'down',  "Dein Verdauungstrakt ist ein Muskelschlauch. Er drückt alles weiter, in *Wellen*."),
    ('rhythm',   'point', "Der Magen etwa dreimal pro Minute. Der Dünndarm sogar *zwölfmal*."),
    ('empty',    'shrug', "Nach etwa *zwei* Stunden ohne Essen ist alles leer. Und dann startet ein Programm."),
    ('sweep',    'point', "Eine starke Welle fegt vom Magen durch den ganzen Darm. Wie eine *Kehrmaschine*."),
    ('sweep2',   'down',  "Sie schiebt Essensreste, Schleim und *Bakterien* weiter. Großputz im Bauch."),
    ('clock',    'point', "Das dauert ein paar Minuten und kommt alle *anderthalb* bis zwei Stunden wieder."),
    ('motilin',  'up',    "Den Startschuss gibt ein Hormon aus dem Dünndarm: *Motilin*."),
    ('drum',     'point', "Aber warum hört man das so laut? Ein leerer Bauch ist voller Luft und *Gas*."),
    ('drum2',    'shrug', "Nichts dämpft den Schall. Dein Bauch wird zur *Trommel*."),
    ('full',     'down',  "Mit vollem Bauch knurrt es übrigens auch. Das Essen *schluckt* nur den Lärm."),
    ('balloon',  'point', "Jetzt zum Ballon. Neunzehnhundertzwölf, Harvard: Ein Forscher schluckt einen Ballon an einem *Schlauch*."),
    ('balloon2', 'down',  "Im Magen wird er aufgeblasen. Jedes Zusammenziehen drückt ihn, und ein Stift malt eine *Kurve*."),
    ('balloon3', 'up',    "Immer wenn die Kurve ausschlug, drückte er eine Taste. Genau dann spürte er *Hunger*!"),
    ('eat',      'point', "Und sobald du isst, stoppt das ganze *Putzprogramm*."),
    ('outro',    'shrug', "Wenn dein Bauch also im Unterricht knurrt: Er saugt nur gerade *Staub*."),
]

STOM = (255, 160, 170); STOM_D = (215, 95, 120); GUT = (255, 190, 150); BALL = (255, 90, 110)


def stomach(d, cx, cy, s=1.0, squeeze=0.0, col=STOM):
    """bean-shaped cartoon stomach with food pipe (top left) and exit (lower right). squeeze 0..1 pulses it."""
    k = 1 - 0.12 * squeeze
    for a_, b_, w in (((cx - 70 * s, cy - 60 * s), (cx - 95 * s, cy - 200 * s), 46), ((cx + 110 * s, cy + 50 * s), (cx + 215 * s, cy + 105 * s), 42)):
        d.line([a_, b_], fill=INK, width=int(w * s)); d.line([a_, b_], fill=col, width=int((w - 16) * s))
    pts = []
    for i in range(48):
        a = i / 48 * 2 * math.pi
        rx = 155 * s * k; ry = 105 * s * (2 - k) * 0.5 + 50 * s
        x = cx + rx * math.cos(a)
        y = cy + ry * math.sin(a) + 35 * s * math.sin(2 * a) * 0.0 + 30 * s * math.cos(a) * math.sin(a)
        pts.append((x, y))
    d.polygon(pts, fill=col, outline=INK, width=int(8 * s))
    d.arc([cx - 70 * s, cy - 40 * s, cx + 90 * s, cy + 90 * s], 200, 330, fill=STOM_D, width=int(7 * s))
    # cover the joints so tubes look attached
    d.line([(cx - 72 * s, cy - 70 * s), (cx - 80 * s, cy - 115 * s)], fill=col, width=int(28 * s))
    d.line([(cx + 100 * s, cy + 50 * s), (cx + 140 * s, cy + 70 * s)], fill=col, width=int(24 * s))


def gut_path(x0, y0, x1, y1, rows=4):
    """zig-zag 'small intestine' polyline in a box"""
    pts = []
    for r in range(rows):
        y = y0 + (y1 - y0) * r / max(1, rows - 1)
        xs = (x0, x1) if r % 2 == 0 else (x1, x0)
        for k in range(13):
            t = k / 12
            pts.append((xs[0] + (xs[1] - xs[0]) * t, y + 10 * math.sin(t * 6 * math.pi)))
    return pts


def gut(d, pts, w=34, col=GUT, wave=None):
    d.line(pts, fill=INK, width=w + 14, joint='curve')
    d.line(pts, fill=col, width=w, joint='curve')
    if wave is not None:                       # a pink squeeze travelling along
        n = len(pts)
        i = int(wave * (n - 1))
        seg = pts[max(0, i - 3): i + 1]
        if len(seg) > 1:
            d.line(seg, fill=PINK, width=w + 4, joint='curve')


def blob(d, x, y, r, col):
    d.ellipse([x - r, y - r, x + r, y + r], fill=col, outline=INK, width=5)


def balloon(d, cx, cy, r, col=BALL):
    d.ellipse([cx - r, cy - r * 1.15, cx + r, cy + r * 1.15], fill=col, outline=INK, width=7)
    d.ellipse([cx - r * 0.55, cy - r * 0.8, cx - r * 0.25, cy - r * 0.35], fill=(255, 200, 210))


def sweeper(d, x, y, s=1.0):
    d.rounded_rectangle([x - 90 * s, y - 60 * s, x + 90 * s, y + 40 * s], int(20 * s), fill=YEL, outline=INK, width=int(7 * s))
    for k in range(-3, 4):
        d.line([(x + k * 24 * s, y + 40 * s), (x + k * 30 * s, y + 85 * s)], fill=BROWN, width=int(9 * s))
    d.line([(x - 70 * s, y - 60 * s), (x - 120 * s, y - 150 * s)], fill=INK, width=int(12 * s))


def curve(d, x0, y0, w, h, lt, spikes=(0.3, 0.72), upto=1.0):
    pts = []
    for i in range(121):
        t = i / 120
        if t > upto:
            break
        v = 0.08 * math.sin(t * 40)
        for sp in spikes:
            v += 0.9 * math.exp(-((t - sp) / 0.035) ** 2)
        pts.append((x0 + w * t, y0 - h * v))
    if len(pts) > 1:
        d.line(pts, fill=INK, width=7, joint='curve')
    return pts


# ------------------------------------------------------------------ cards
def v_teaser(lt, b):
    im, d = X.new_card()
    title(d, 'EIN BALLON?!', 96)
    head(d, 300, 400, 1.0, 'o', lt)
    k = min(1, lt / 0.9)
    bx, by = 690, 350 + 60 * k
    d.line([(390, 470), (bx - 10, by + 80)], fill=INK, width=8)
    balloon(d, bx, by, 70 + 25 * math.sin(lt * 4))
    label(d, (690, 590), 'GESCHLUCKT!', 54, PINK, FA)
    return im


def v_greek(lt, b):
    im, d = X.new_card()
    title(d, 'BORBORYGMUS', 96)
    stomach(d, 300, 400, 0.9, 0.5 + 0.5 * math.sin(lt * 5))
    for j, w in enumerate(('BORBOR...', 'RYGMUS!')):
        if lt > 0.3 + 0.4 * j:
            label(d, (680, 300 + 110 * j + 8 * math.sin(lt * 6 + j)), w, 62, PINK, FA)
    sub(d, 'Griechisch – klingt wie das Geräusch', 625, 42)
    return im


def v_where(lt, b):
    im, d = X.new_card()
    title(d, 'WER KNURRT?', 100)
    stomach(d, 260, 330, 0.65)
    pts = gut_path(470, 260, 860, 470, 4)
    gut(d, pts, 30)
    label(d, (260, 540), 'MAGEN', 50, INK, FA)
    label(d, (665, 560), 'DÜNNDARM', 50, PINK, FA)
    if (lt * 2) % 1 < 0.6:
        waves(d, 665, 360, lt)
    if (lt * 2 + 0.5) % 1 < 0.6:
        waves(d, 260, 330, lt)
    return im


def waves(d, cx, cy, t, col=PINK):
    for k in range(3):
        r = 60 + 40 * k + 15 * ((t * 3) % 1)
        d.arc([cx - r, cy - r, cx + r, cy + r], -40, 40, fill=col, width=9)
        d.arc([cx - r, cy - r, cx + r, cy + r], 140, 220, fill=col, width=9)


def v_squeeze(lt, b):
    im, d = X.new_card()
    title(d, 'MUSKELSCHLAUCH', 88)
    y = 380
    p = (lt * 0.45) % 1
    for i in range(60):
        x = 90 + i * 13
        t = i / 59
        sq = math.exp(-((t - p) / 0.06) ** 2)
        r = 90 - 50 * sq
        d.line([(x, y - r), (x, y + r)], fill=GUT, width=15)
        d.ellipse([x - 7, y - r - 7, x + 7, y - r + 7], fill=INK)
        d.ellipse([x - 7, y + r - 7, x + 7, y + r + 7], fill=INK)
    bx = 90 + 780 * min(1, p + 0.08)
    blob(d, bx, y, 32, BROWN)
    arrow(d, (360, 560), (600, 560), PINK, 14, 36)
    return im


def v_rhythm(lt, b):
    im, d = X.new_card()
    title(d, 'PRO MINUTE', 96)
    k = ease_out(min(1, lt / 0.8))
    bars(d, [('Magen', 0.4, CYAN, '3×'), ('Dünndarm', 1.0, PINK, '12×')], x0=360, y0=280, w=480, h=80, gap=180, k=k, lw=48)
    sub(d, 'Muskelwellen', 620, 44)
    return im


def v_empty(lt, b):
    im, d = X.new_card()
    title(d, '2 STUNDEN SPÄTER', 84)
    stomach(d, 290, 400, 0.95, col=(255, 200, 205))
    stopwatch(d, 700, 380, 140, min(1, lt / 1.2))
    label(d, (290, 400), 'LEER', 56, DGREY, FA)
    return im


def stopwatch(d, cx, cy, r, frac):
    d.rectangle([cx - 22, cy - r - 40, cx + 22, cy - r], fill=INK)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=WHITE, outline=INK, width=9)
    d.pieslice([cx - r + 18, cy - r + 18, cx + r - 18, cy + r - 18], -90, -90 + 360 * frac, fill=YEL)
    a = -math.pi / 2 + 2 * math.pi * frac
    d.line([(cx, cy), (cx + (r - 30) * math.cos(a), cy + (r - 30) * math.sin(a))], fill=INK, width=10)
    d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=INK)


def v_sweep(lt, b):
    im, d = X.new_card()
    if b['vis'] == 'sweep':
        title(d, 'KEHRMASCHINE', 92)
        pts = gut_path(110, 230, 840, 520, 3)
        gut(d, pts, 46)
        p = (lt * 0.4) % 1
        i = int(p * (len(pts) - 1))
        x, y = pts[i]
        for j in range(i + 4, len(pts), 5):
            blob(d, pts[j][0], pts[j][1], 12, BROWN)
        sweeper(d, x, y - 20, 0.6)
        sub(d, 'Magen  →  ganzer Dünndarm', 625, 42)
    else:
        title(d, 'GROSSPUTZ', 100)
        p = (lt * 0.5) % 1
        d.rounded_rectangle([90, 300, 850, 470], 80, fill=GUT, outline=INK, width=9)
        xs = 160 + 500 * p
        for j, (dx, col, lab) in enumerate(((110, BROWN, 'Reste'), (300, (190, 230, 120), 'Schleim'), (490, GRN, 'Bakterien'))):
            x = min(790 - (2 - j) * 190, xs + dx)
            blob(d, x, 385, 34, col)
            label(d, (x, 520), lab, 38, INK, FB)
        sweeper(d, xs - 30, 400, 0.75)
    return im


def v_clock(lt, b):
    im, d = X.new_card()
    title(d, 'ALLE 1,5–2 STUNDEN', 78)
    d.line([(90, 420), (860, 420)], fill=INK, width=8)
    for k in range(4):
        x = 140 + k * 230
        label(d, (x, 470), f'{k * 1.5:g} h'.replace('.', ','), 40, DGREY, FB)
        d.line([(x, 405), (x, 435)], fill=INK, width=6)
        if lt > 0.25 * k:
            h = 150 * popk(lt - 0.25 * k)
            d.rounded_rectangle([x - 30, 420 - h, x + 30, 420], 14, fill=PINK, outline=INK, width=6)
    sub(d, 'Putzwelle  •  bis zum nächsten Essen', 610, 42)
    return im


def v_motilin(lt, b):
    im, d = X.new_card()
    title(d, 'MOTILIN', 110, PINK)
    pts = gut_path(120, 380, 520, 560, 3)
    gut(d, pts, 26)
    k = popk(lt)
    badge(d, 690, 330, 'START!', int(60 + 20 * k), YEL, lt)
    for j in range(5):
        a = lt * 2 + j * 1.2
        p = (lt * 0.6 + j / 5) % 1
        x = 520 + 150 * p; y = 470 - 100 * p + 12 * math.sin(a)
        blob(d, x, y, 16, CYAN)
    sub(d, 'Hormon aus dem Dünndarm', 625, 42)
    return im


def v_drum(lt, b):
    im, d = X.new_card()
    if b['vis'] == 'drum':
        title(d, 'LUFT + GAS', 100)
        stomach(d, 470, 400, 1.15, col=(255, 200, 205))
        for j in range(7):
            a = j * 0.9 + lt * 1.5
            x = 470 + 110 * math.cos(a); y = 400 + 70 * math.sin(a * 1.3)
            d.ellipse([x - 26, y - 26, x + 26, y + 26], outline=CYAN, width=7)
    else:
        title(d, 'BAUCH = TROMMEL', 88)
        d.ellipse([200, 470, 740, 560], fill=RED, outline=INK, width=8)
        d.rectangle([200, 300, 740, 515], fill=RED)
        d.line([(200, 300), (200, 515)], fill=INK, width=8); d.line([(740, 300), (740, 515)], fill=INK, width=8)
        for k in range(6):
            x = 200 + k * 108
            d.line([(x, 300), (x + 54, 515)], fill=YEL, width=6)
        d.ellipse([200, 250, 740, 350], fill=(250, 240, 225), outline=INK, width=8)
        hit = (lt * 2.5) % 1 < 0.3
        ty = 270 if hit else 190
        d.line([(640, 150), (500, ty)], fill=INK, width=22); d.line([(640, 150), (500, ty)], fill=BROWN, width=12)
        d.ellipse([480, ty - 22, 524, ty + 22], fill=BROWN, outline=INK, width=5)
        if hit:
            waves(d, 470, 290, lt)
            label(d, (800, 210), 'BRUMM!', 54, PINK, FA)
    return im


def v_full(lt, b):
    im, d = X.new_card()
    title(d, 'VOLL = LEISER', 96)
    stomach(d, 300, 400, 0.95)
    for j in range(9):
        blob(d, 230 + (j % 3) * 60, 360 + (j // 3) * 45, 26, [BROWN, ORANGE, GRN][j % 3])
    label(d, (700, 300), 'grrr...', int(40 + 6 * math.sin(lt * 6)), GREY, FA)
    arrow(d, (700, 350), (700, 430), INK, 10, 28)
    label(d, (700, 490), 'GEDÄMPFT', 56, PINK, FA)
    return im


def v_balloon(lt, b):
    im, d = X.new_card()
    vis = b['vis']
    if vis == 'balloon':
        title(d, 'HARVARD, 1912', 96)
        head(d, 280, 360, 0.9, 'o', lt)
        d.line([(280, 440), (280, 540)], fill=INK, width=10)
        d.line([(282, 440), (282, 540)], fill=(240, 240, 240), width=5)
        balloon(d, 280, 548, 22 + 6 * math.sin(lt * 3))
        d.line([(280, 440), (500, 300), (650, 300)], fill=INK, width=8, joint='curve')
        d.rounded_rectangle([650, 230, 870, 380], 20, fill=YEL, outline=INK, width=7)
        label(d, (760, 305), 'MESSGERÄT', 36, INK, FA)
        label(d, (755, 440), 'Ballon am Schlauch', 34, PINK, FA)
    elif vis == 'balloon2':
        title(d, 'DIE KURVE', 100)
        stomach(d, 210, 420, 0.65, 0.5 + 0.5 * math.sin(lt * 4))
        balloon(d, 200, 420, 45 - 12 * max(0, math.sin(lt * 4)))
        d.rounded_rectangle([400, 220, 880, 560], 20, fill=WHITE, outline=INK, width=7)
        curve(d, 420, 480, 440, 200, lt, upto=min(1, lt / 1.6))
        label(d, (640, 600), 'Magen zieht sich zusammen', 38, DGREY, FB)
    else:
        title(d, 'JETZT HUNGER!', 96)
        d.rounded_rectangle([60, 200, 880, 470], 20, fill=WHITE, outline=INK, width=7)
        curve(d, 80, 430, 780, 200, lt)
        for sp in (0.3, 0.72):
            x = 80 + 780 * sp
            if lt > sp * 1.2:
                d.line([(x, 200), (x, 470)], fill=PINK, width=6)
                badge(d, x, 550, 'HUNGER', 40, PINK, lt, padx=26, h=72)
    return im


def v_eat(lt, b):
    im, d = X.new_card()
    title(d, 'ESSEN = STOPP', 96)
    stomach(d, 300, 400, 0.95)
    n = min(6, int(lt * 6))
    for j in range(n):
        blob(d, 240 + (j % 3) * 60, 380 + (j // 3) * 50, 26, [BROWN, ORANGE, GRN][j % 3])
    d.regular_polygon((700, 360, 140), 8, rotation=22.5, fill=RED, outline=INK, width=8)
    label(d, (700, 360), 'STOPP', 64, WHITE, FA)
    sub(d, 'Putzprogramm aus', 615, 44)
    return im


def v_outro(lt, b):
    im, d = X.new_card()
    title(d, 'STAUBSAUGER-MODUS', 78)
    stomach(d, 300, 410, 0.95, 0.5 + 0.5 * math.sin(lt * 6))
    # vacuum nozzle
    d.line([(560, 560), (760, 260)], fill=INK, width=22)
    d.rounded_rectangle([480, 540, 640, 600], 16, fill=CYAN, outline=INK, width=7)
    for j in range(4):
        p = (lt * 1.5 + j / 4) % 1
        x = 820 - 260 * p; y = 590 + 10 * math.sin(j)
        blob(d, x, y, 10, GREY)
    label(d, (760, 400), 'grrr...', 54, PINK, FA)
    return im


VISUALS = {'teaser': v_teaser, 'greek': v_greek, 'where': v_where, 'squeeze': v_squeeze, 'rhythm': v_rhythm,
           'empty': v_empty, 'sweep': v_sweep, 'sweep2': v_sweep, 'clock': v_clock, 'motilin': v_motilin,
           'drum': v_drum, 'drum2': v_drum, 'full': v_full, 'balloon': v_balloon, 'balloon2': v_balloon,
           'balloon3': v_balloon, 'eat': v_eat, 'outro': v_outro}
