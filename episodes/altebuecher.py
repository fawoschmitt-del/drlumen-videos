# Folge: Warum riechen alte Bücher so?   (Lignin -> Vanillin, Furfural/Benzaldehyd = Mandel, Hexanal = muffig,
#                                         UCL 2017 "Historic Paper Odour Wheel": 79 Besucher sagen Schokolade/Kaffee,
#                                         St Paul's Bibliothek "holzig", Strlič 2009 Degradomics: Zustand am Geruch)
import math
import explainer as X
from shapes import *

TITLE = "Warum riechen alte Bücher so?"
SLUG = 'altebuecher'
CAPTION = ("Alte Bücher riechen nach Schokolade 📚🍫 Und Forscher erkennen am Duft, wie krank ein Buch ist. "
           "#wissen #wusstestdu #lernenmittiktok #bücher #chemie #fakten")
SOURCES = [
    'https://www.sciencehistory.org/stories/magazine/whats-that-smell-youre-reading/',
    'https://axial.acs.org/publishing/why-do-old-books-smell-so-good',
    'https://heritagesciencejournal.springeropen.com/articles/10.1186/s40494-016-0114-1',
    'https://www.popsci.com/old-book-smell/',
    'https://pubmed.ncbi.nlm.nih.gov/21274517/',
]
BEATS = [
    ('BIG:ALTE BÜCHER|RIECHEN NACH|SCHOKOLADE', 'point', "Alte Bücher riechen nach *Schokolade*. Kein Witz."),
    ('teaser',  'point', "Und Forscher erkennen am Geruch, wie *krank* ein Buch ist."),
    ('intro',   'up',    "Ich bin Doktor Lumen. Folg mir, und du kriegst jeden Tag ein neues *Alltagsrätsel*."),
    ('sniff',   'shrug', "Schnupper mal an einem alten Buch. Süß, staubig, irgendwie *gemütlich*."),
    ('wood',    'point', "Der Grund: Papier wird meistens aus *Holz* gemacht."),
    ('lignin',  'down',  "Im Holz steckt ein Stoff, der die Fasern zusammenhält. Er heißt *Lignin*."),
    ('vanilla', 'up',    "Und Lignin ist chemisch verwandt mit *Vanillin*. Dem Duft der Vanille."),
    ('decay',   'point', "Mit den Jahren zerfällt das Papier ganz langsam. Säure knackt die Fasern *auf*."),
    ('gas',     'down',  "Dabei steigen Hunderte winzige Duftstoffe in die *Luft*."),
    ('almond',  'point', "Vanillin riecht nach Vanille. Benzaldehyd und Furfural nach *Mandeln*."),
    ('musty',   'shrug', "Und Hexanal bringt den muffigen Geruch von einem alten *Dachboden*."),
    ('test',    'point', "Jetzt wird's lecker. Forscher aus London ließen neunundsiebzig Besucher an einem alten Buch *schnüffeln*."),
    ('choco',   'up',    "Das häufigste Wort? *Schokolade*! Gleich danach: Kaffee."),
    ('why',     'point', "Kein Zufall. Schokolade und Kaffee haben teils dieselben Duftstoffe. Zum Beispiel *Vanillin*."),
    ('library', 'down',  "In einer uralten Kirchenbibliothek in London fanden alle den Duft *holzig*."),
    ('protect', 'shrug', "Und die Bibliothek will, dass dieser Geruch *erhalten* bleibt."),
    ('fast',    'point', "Jetzt wird's traurig. Viele Bücher aus dem neunzehnten und zwanzigsten Jahrhundert zerfallen *zehnmal* schneller."),
    ('resin',   'down',  "Ihr Papier steckt voller Harz, und das beschleunigt den *Zerfall*."),
    ('nose',    'point', "Deshalb schnüffeln Forscher mit Messgeräten an Büchern. Der Duftmix verrät, wie *krank* das Papier ist."),
    ('nose2',   'up',    "Ganz ohne eine Seite herauszureißen. Ein Gesundheitscheck nur durch *Riechen*."),
    ('newbook', 'shrug', "Und neue Bücher? Die riechen nach Tinte und *Klebstoff*."),
    ('outro',   'shrug', "Ein altes Buch ist also fast eine Tafel *Schokolade*. Nur bitte nicht reinbeißen."),
]

PAPER = (245, 230, 195); OLDP = (225, 200, 140); CHOC = (110, 65, 40); CHOC_L = (150, 95, 60)
GREEN = (90, 170, 90); VAN = (250, 240, 200)


# ------------------------------------------------------------------ helpers
def book(d, cx, cy, s=1.0, col=(170, 60, 60), page=OLDP, open_=False):
    if open_:
        w, h = 200 * s, 260 * s
        d.polygon([(cx, cy - h / 2 + 20 * s), (cx - w, cy - h / 2), (cx - w, cy + h / 2), (cx, cy + h / 2 + 20 * s)],
                  fill=page, outline=INK)
        d.polygon([(cx, cy - h / 2 + 20 * s), (cx + w, cy - h / 2), (cx + w, cy + h / 2), (cx, cy + h / 2 + 20 * s)],
                  fill=page, outline=INK)
        d.line([(cx - w, cy - h / 2), (cx, cy - h / 2 + 20 * s), (cx + w, cy - h / 2)], fill=INK, width=int(7 * s))
        d.line([(cx - w, cy + h / 2), (cx, cy + h / 2 + 20 * s), (cx + w, cy + h / 2)], fill=INK, width=int(7 * s))
        d.line([(cx - w, cy - h / 2), (cx - w, cy + h / 2)], fill=INK, width=int(7 * s))
        d.line([(cx + w, cy - h / 2), (cx + w, cy + h / 2)], fill=INK, width=int(7 * s))
        d.line([(cx, cy - h / 2 + 20 * s), (cx, cy + h / 2 + 20 * s)], fill=INK, width=int(6 * s))
        for k in range(6):
            y = cy - h / 2 + 50 * s + k * 34 * s
            d.line([(cx - w + 30 * s, y), (cx - 30 * s, y + 8 * s)], fill=(150, 130, 100), width=int(6 * s))
            d.line([(cx + 30 * s, y + 8 * s), (cx + w - 30 * s, y)], fill=(150, 130, 100), width=int(6 * s))
    else:
        w, h = 120 * s, 170 * s
        d.rectangle([cx - w + 14 * s, cy - h + 10 * s, cx + w + 14 * s, cy + h + 10 * s], fill=page, outline=INK, width=int(6 * s))
        d.rounded_rectangle([cx - w, cy - h, cx + w, cy + h], int(12 * s), fill=col, outline=INK, width=int(8 * s))
        d.rectangle([cx - w + 20 * s, cy - h, cx - w + 40 * s, cy + h], fill=tuple(max(0, c - 40) for c in col))
        d.rectangle([cx - 60 * s, cy - 80 * s, cx + 80 * s, cy - 20 * s], fill=YEL, outline=INK, width=int(5 * s))


def puff(d, x, y, r, col=(235, 225, 255)):
    for dx, dy in ((-0.6, 0), (0.6, 0), (0, -0.5), (0, 0.3)):
        d.ellipse([x + dx * r - r * 0.7, y + dy * r - r * 0.7, x + dx * r + r * 0.7, y + dy * r + r * 0.7], fill=col)


def wisps(d, cx, cy, lt, col=PINK, n=3, h=200, spread=110):
    for k in range(n):
        x0 = cx + (k - (n - 1) / 2) * spread
        pts = [(x0 + 25 * math.sin(lt * 4 + j * 0.8 + k), cy - j * h / 8) for j in range(9)]
        d.line(pts, fill=col, width=12, joint='curve')


def nose(d, cx, cy, s=1.0, lt=0.0):
    d.polygon([(cx, cy - 150 * s), (cx + 90 * s, cy + 70 * s), (cx - 20 * s, cy + 80 * s)], fill=SKIN, outline=INK)
    d.line([(cx, cy - 150 * s), (cx + 90 * s, cy + 70 * s), (cx - 20 * s, cy + 80 * s)], fill=INK, width=int(8 * s))
    k = 1 + 0.12 * math.sin(lt * 9)
    d.ellipse([cx + 5 * s, cy + 40 * s, cx + (5 + 40 * k) * s, cy + 70 * s], fill=SKIN_D, outline=INK, width=int(5 * s))


def chocolate(d, cx, cy, s=1.0, bite=False):
    w, h = 170 * s, 120 * s
    d.rounded_rectangle([cx - w, cy - h, cx + w, cy + h], int(14 * s), fill=CHOC, outline=INK, width=int(8 * s))
    for i in range(4):
        for j in range(3):
            x = cx - w + 18 * s + i * (2 * w - 36 * s) / 4; y = cy - h + 18 * s + j * (2 * h - 36 * s) / 3
            d.rounded_rectangle([x + 4 * s, y + 4 * s, x + (2 * w - 36 * s) / 4 - 4 * s, y + (2 * h - 36 * s) / 3 - 4 * s],
                                int(6 * s), fill=CHOC_L)
    if bite:
        d.ellipse([cx + w - 60 * s, cy - h - 60 * s, cx + w + 60 * s, cy - h + 60 * s], fill=X.CARD if hasattr(X, 'CARD') else WHITE)


def cup(d, cx, cy, s=1.0, lt=0.0):
    d.arc([cx + 60 * s, cy - 50 * s, cx + 150 * s, cy + 40 * s], 270, 90, fill=INK, width=int(18 * s))
    d.rounded_rectangle([cx - 100 * s, cy - 90 * s, cx + 100 * s, cy + 100 * s], int(30 * s), fill=WHITE, outline=INK, width=int(8 * s))
    d.ellipse([cx - 90 * s, cy - 100 * s, cx + 90 * s, cy - 70 * s], fill=CHOC, outline=INK, width=int(5 * s))
    wisps(d, cx, cy - 120 * s, lt, GREY, 2, 140 * s, 70 * s)


def person(d, cx, cy, s=1.0, col=CYAN):
    d.ellipse([cx - 32 * s, cy - 110 * s, cx + 32 * s, cy - 46 * s], fill=col, outline=INK, width=int(6 * s))
    d.rounded_rectangle([cx - 46 * s, cy - 40 * s, cx + 46 * s, cy + 70 * s], int(30 * s), fill=col, outline=INK, width=int(6 * s))


def tree(d, cx, cy, s=1.0):
    d.rectangle([cx - 28 * s, cy, cx + 28 * s, cy + 170 * s], fill=BROWN, outline=INK, width=int(6 * s))
    for dx, dy, r in ((0, -60, 120), (-90, 10, 90), (90, 10, 90)):
        d.ellipse([cx + (dx - r) * s, cy + (dy - r) * s, cx + (dx + r) * s, cy + (dy + r) * s], fill=GREEN, outline=INK, width=int(6 * s))


def molecule(d, cx, cy, s, col, name=None, lt=0.0):
    pts = [(cx + 55 * s * math.cos(a), cy + 55 * s * math.sin(a)) for a in [k * math.pi / 3 + 0.5 * math.sin(lt) * 0 for k in range(6)]]
    d.polygon(pts, fill=col, outline=INK)
    d.line(pts + [pts[0]], fill=INK, width=int(7 * s))
    d.line([pts[0], (pts[0][0] + 50 * s, pts[0][1])], fill=INK, width=int(7 * s))
    d.ellipse([pts[0][0] + 40 * s, pts[0][1] - 14 * s, pts[0][0] + 68 * s, pts[0][1] + 14 * s], fill=RED, outline=INK, width=int(4 * s))
    if name:
        label(d, (cx, cy + 95 * s), name, int(40 * s), INK, FA)


def shelf(d, x0, y0, w, lt, n=9):
    d.rectangle([x0, y0, x0 + w, y0 + 18], fill=BROWN, outline=INK, width=5)
    cols = [(170, 60, 60), (60, 100, 160), (80, 140, 80), (150, 110, 60), (120, 70, 140)]
    x = x0 + 10
    for i in range(n):
        bw = 52 + (i * 13) % 25; bh = 150 + (i * 37) % 50
        d.rectangle([x, y0 - bh, x + bw, y0], fill=cols[i % 5], outline=INK, width=5)
        d.line([(x + 10, y0 - bh + 30), (x + bw - 10, y0 - bh + 30)], fill=YEL, width=5)
        x += bw + 6
        if x > x0 + w - 60:
            break


# ------------------------------------------------------------------ cards
def v_teaser(lt, b):
    im, d = X.new_card()
    title(d, 'KRANKES BUCH?', 96)
    book(d, 330, 380, 1.0, (120, 90, 70))
    # thermometer next to the book
    thermo(d, 680, 420, 300, 0.3 + 0.5 * min(1, lt / 0.8))
    label(d, (330, 600), 'am Geruch erkannt', 44, PINK, FA)
    return im


def v_sniff(lt, b):
    im, d = X.new_card()
    title(d, 'SCHNUPPER MAL', 94)
    book(d, 330, 420, 0.95, open_=True)
    wisps(d, 330, 260, lt, PINK, 3, 130, 90)
    nose(d, 720, 330, 1.1, lt)
    for k, w in enumerate(('süß', 'staubig', 'gemütlich')):
        if lt > 0.25 * k:
            label(d, (720, 470 + k * 60), w, 46, [PINK, DGREY, GRN][k], FA)
    return im


def v_wood(lt, b):
    im, d = X.new_card()
    title(d, 'PAPIER = HOLZ', 96)
    tree(d, 220, 330, 1.0)
    arrow(d, (390, 380), (540, 380), PINK, 14, 38)
    k = ease_out(min(1, lt / 0.6))
    for i in range(3):
        y = 260 + i * 25
        d.rectangle([600 + i * 20, y, 820 + i * 20, y + 280], fill=PAPER, outline=INK, width=6)
    label(d, (470, 620), 'Holzfasern', 48, DGREY, FA)
    return im


def v_lignin(lt, b):
    im, d = X.new_card()
    title(d, 'LIGNIN', 110)
    # fibers held together by yellow glue dots
    for i in range(5):
        y = 220 + i * 75
        d.line([(110, y), (830, y + 20 * math.sin(i))], fill=(200, 170, 120), width=30)
        d.line([(110, y), (830, y + 20 * math.sin(i))], fill=INK, width=4)
    n = min(10, int(lt * 14) + 1)
    for j in range(n):
        x = 160 + (j * 137) % 650; y = 255 + (j * 61) % 290
        d.ellipse([x - 26, y - 26, x + 26, y + 26], fill=YEL, outline=INK, width=6)
    label(d, (470, 630), 'hält die Fasern zusammen', 46, PINK, FA)
    return im


def v_vanilla(lt, b):
    im, d = X.new_card()
    title(d, 'VANILLIN', 106)
    molecule(d, 220, 340, 1.2, YEL, 'Lignin')
    k = 0.5 + 0.5 * math.sin(lt * 5)
    label(d, (470, 330), '≈', 110, PINK, FA)
    molecule(d, 690, 340, 1.2, VAN, 'Vanillin')
    # vanilla pods
    for i in range(3):
        x = 620 + i * 50
        d.line([(x, 520), (x + 30, 640)], fill=INK, width=20)
        d.line([(x, 520), (x + 30, 640)], fill=(80, 50, 30), width=12)
    label(d, (260, 580), 'chemisch verwandt', 44, DGREY, FA)
    return im


def v_decay(lt, b):
    im, d = X.new_card()
    title(d, 'SÄURE KNACKT', 96)
    k = min(1, lt / 0.9)
    for i in range(5):
        y = 230 + i * 70
        gap = 60 * k * (1 if i % 2 else 0.6)
        d.line([(120, y), (440 - gap / 2, y)], fill=(200, 170, 120), width=30)
        d.line([(440 + gap / 2, y), (820, y)], fill=(200, 170, 120), width=30)
    for j in range(5):
        x = 440 + 40 * math.sin(lt * 3 + j); y = 220 + j * 72
        d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=GRN, outline=INK, width=5)
        label(d, (x, y), 'H', 28, INK, FA)
    label(d, (470, 625), 'ganz langsam, über Jahre', 46, PINK, FA)
    return im


def v_gas(lt, b):
    im, d = X.new_card()
    title(d, 'HUNDERTE DUFTSTOFFE', 80)
    book(d, 470, 520, 0.8, open_=True)
    rnd = [(i * 97 % 700 + 120, i * 53 % 1) for i in range(26)]
    for i in range(26):
        ph = (lt * 0.6 + i / 26) % 1
        x = 120 + (i * 97) % 700 + 20 * math.sin(lt * 3 + i)
        y = 420 - ph * 260
        r = 12 + (i % 3) * 5
        d.ellipse([x - r, y - r, x + r, y + r], fill=[PINK, YEL, CYAN, GRN][i % 4], outline=INK, width=4)
    return im


def v_almond(lt, b):
    im, d = X.new_card()
    title(d, 'VANILLE + MANDEL', 88)
    # vanilla flower
    for k in range(5):
        a = k * 2 * math.pi / 5 + lt * 0.5
        d.ellipse([240 + 70 * math.cos(a) - 50, 330 + 70 * math.sin(a) - 50, 240 + 70 * math.cos(a) + 50, 330 + 70 * math.sin(a) + 50],
                  fill=VAN, outline=INK, width=6)
    d.ellipse([210, 300, 270, 360], fill=YEL, outline=INK, width=6)
    label(d, (240, 500), 'Vanillin', 48, INK, FA)
    # almonds
    for i, (x, y) in enumerate(((620, 300), (730, 340), (660, 400))):
        d.ellipse([x - 55, y - 35, x + 55, y + 35], fill=(205, 150, 95), outline=INK, width=6)
    label(d, (680, 500), 'Benzaldehyd', 42, INK, FA)
    label(d, (680, 550), 'Furfural', 42, INK, FA)
    return im


def v_musty(lt, b):
    im, d = X.new_card()
    title(d, 'MUFFIG: HEXANAL', 86)
    d.polygon([(130, 400), (470, 200), (810, 400)], fill=(200, 175, 140), outline=INK)
    d.line([(130, 400), (470, 200), (810, 400)], fill=INK, width=8)
    d.rectangle([180, 400, 760, 580], fill=(185, 160, 125), outline=INK, width=8)
    # cobweb
    for k in range(5):
        a = math.pi + k * math.pi / 8
        d.line([(470, 230), (470 + 160 * math.cos(a) * -1 * 0 + 160 * math.cos(a), 230 - 160 * math.sin(a) * -1)], fill=GREY, width=3)
    for i in range(3):
        book(d, 300 + i * 170, 510, 0.35, [(120, 90, 70), (90, 110, 90), (130, 80, 100)][i])
    for k in range(6):
        x = 220 + k * 100 + 15 * math.sin(lt * 2 + k); y = 330 - 30 * ((lt * 0.5 + k / 6) % 1)
        d.ellipse([x - 6, y - 6, x + 6, y + 6], fill=GREY)
    return im


def v_test(lt, b):
    im, d = X.new_card()
    title(d, '79 BESUCHER', 100)
    n = min(40, int(lt * 45) + 1)
    for i in range(n):
        person(d, 120 + (i % 10) * 78, 270 + (i // 10) * 85, 0.42, [CYAN, PINK, GRN, YEL][i % 4])
    sub(d, 'Uni London  •  Museum in Birmingham', 625, 40)
    return im


def v_choco(lt, b):
    im, d = X.new_card()
    title(d, 'SCHOKOLADE!', 104, PINK)
    s = 0.9 + 0.08 * math.sin(lt * 6)
    chocolate(d, 330, 360, s)
    cup(d, 720, 400, 0.9, lt)
    label(d, (330, 560), 'PLATZ 1', 52, PINK, FA)
    label(d, (720, 560), 'PLATZ 2', 52, DGREY, FA)
    return im


def v_why(lt, b):
    im, d = X.new_card()
    title(d, 'GLEICHE DUFTSTOFFE', 82)
    book(d, 160, 390, 0.55, (120, 90, 70))
    chocolate(d, 470, 390, 0.55)
    cup(d, 780, 400, 0.6, lt)
    k = ease_out(min(1, lt / 0.6))
    for x in (160, 470, 780):
        arrow(d, (x, 520), (x, 520 + 40 * k), PINK, 10, 26)
    d.rounded_rectangle([220, 575, 720, 655], 30, fill=YEL, outline=INK, width=6)
    label(d, (470, 615), 'VANILLIN', 50, INK, FA)
    return im


def v_library(lt, b):
    im, d = X.new_card()
    title(d, 'ALLE: HOLZIG', 98)
    shelf(d, 90, 360, 760, lt)
    shelf(d, 90, 580, 760, lt, 8)
    wisps(d, 470, 330, lt, (170, 120, 70), 4, 110, 180)
    return im


def v_protect(lt, b):
    im, d = X.new_card()
    title(d, 'GERUCH BEWAHREN', 88)
    shelf(d, 170, 500, 600, lt, 7)
    # protective dome
    d.arc([130, 170, 810, 830], 180, 360, fill=CYAN, width=14)
    d.line([(130, 500), (810, 500)], fill=CYAN, width=14)
    wisps(d, 470, 300, lt, (170, 120, 70), 3, 80, 140)
    check(d, 470, 590, 45, 14)
    return im


def v_fast(lt, b):
    im, d = X.new_card()
    title(d, '10-MAL SCHNELLER', 96, RED)
    k = ease_out(min(1, lt / 0.8))
    bars(d, [('früher', 0.1, CYAN, ''), ('1850–1990', 0.95 * k + 0.05, RED, '10x')],
         x0=330, y0=260, w=500, h=80, gap=170, k=1, lw=40)
    sub(d, 'so schnell zerfällt das Papier', 610, 46)
    return im


def v_resin(lt, b):
    im, d = X.new_card()
    title(d, 'HARZ IM PAPIER', 92)
    d.rectangle([140, 200, 520, 560], fill=OLDP, outline=INK, width=8)
    for j in range(7):
        x = 190 + (j * 113) % 300; y = 250 + (j * 71) % 260
        d.ellipse([x - 22, y - 30, x + 22, y + 30], fill=(230, 150, 40), outline=INK, width=5)
    # crumbling corner
    k = min(1, lt / 0.8)
    for i in range(4):
        fx = 470 + 25 * i * k; fy = 530 + 22 * i * k + 10 * math.sin(lt * 3 + i)
        d.polygon([(fx, fy), (fx + 30, fy + 10), (fx + 10, fy + 35)], fill=OLDP, outline=INK)
    arrow(d, (580, 380), (700, 380), PINK, 14, 36)
    label(d, (770, 330), 'ZERFALL', 48, RED, FA)
    label(d, (770, 400), 'BESCHLEUNIGT', 36, RED, FA)
    return im


def v_nose(lt, b):
    im, d = X.new_card()
    if b['vis'] == 'nose':
        title(d, 'DUFT-CHECK', 100)
        book(d, 250, 400, 0.9, open_=True)
        wisps(d, 250, 260, lt, PINK, 2, 100, 100)
        # measuring device
        d.rounded_rectangle([560, 220, 860, 520], 30, fill=(205, 210, 225), outline=INK, width=8)
        d.rounded_rectangle([600, 260, 820, 400], 14, fill=(40, 50, 70), outline=INK, width=6)
        pts = [(610 + i * 10, 360 - 70 * abs(math.sin(i * 0.7 + lt * 4)) * (i % 3 == 0)) for i in range(21)]
        d.line(pts, fill=GRN, width=5)
        d.line([(560, 360), (420, 300)], fill=INK, width=12)
        label(d, (710, 460), 'Zustand?', 44, INK, FA)
    else:
        title(d, 'KEINE SEITE KAPUTT', 82)
        book(d, 470, 380, 1.0, open_=True)
        check(d, 470, 380, 80, 22)
        label(d, (470, 610), 'nur durch Riechen', 48, PINK, FA)
    return im


def v_newbook(lt, b):
    im, d = X.new_card()
    title(d, 'NEUES BUCH', 100)
    book(d, 250, 380, 0.9, (60, 140, 220), page=WHITE)
    # ink bottle
    d.rounded_rectangle([520, 300, 640, 470], 20, fill=(40, 50, 120), outline=INK, width=7)
    d.rectangle([550, 260, 610, 300], fill=INK)
    label(d, (580, 530), 'Tinte', 44, INK, FA)
    # glue tube
    d.rounded_rectangle([690, 280, 790, 470], 20, fill=WHITE, outline=INK, width=7)
    d.polygon([(710, 280), (770, 280), (740, 230)], fill=YEL, outline=INK)
    label(d, (740, 375), 'KLEBER', 26, INK, FA)
    label(d, (740, 530), 'Klebstoff', 44, INK, FA)
    return im


def v_outro(lt, b):
    im, d = X.new_card()
    title(d, 'NICHT REINBEISSEN!', 84, PINK)
    book(d, 300, 380, 1.0, CHOC)
    label(d, (470, 380), '=', 110, INK, FA)
    chocolate(d, 700, 380, 0.75)
    if lt > 0.5:
        cross(d, 300, 380, 110, 18)
    return im


VISUALS = {'teaser': v_teaser, 'sniff': v_sniff, 'wood': v_wood, 'lignin': v_lignin, 'vanilla': v_vanilla,
           'decay': v_decay, 'gas': v_gas, 'almond': v_almond, 'musty': v_musty, 'test': v_test, 'choco': v_choco,
           'why': v_why, 'library': v_library, 'protect': v_protect, 'fast': v_fast, 'resin': v_resin,
           'nose': v_nose, 'nose2': v_nose, 'newbook': v_newbook, 'outro': v_outro}
