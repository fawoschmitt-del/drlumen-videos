# Folge: Warum haben wir Fingerabdrücke?   (kein besserer Griff, Tastsinn, Entstehung im Mutterleib, Koalas)
import math
import explainer as X
from shapes import *

TITLE = "Warum haben wir Fingerabdrücke?"
SLUG = 'fingerabdruck'
CAPTION = ("Deine Fingerabdrücke helfen dir NICHT beim Festhalten 🖐️ Und Koalas haben fast die gleichen 🐨 "
           "#wissen #wusstestdu #lernenmittiktok #fingerabdruck #koala #fakten")
SOURCES = [
    'https://www.sciencedaily.com/releases/2009/06/090612092729.htm',
    'https://www.nature.com/articles/news.2009.68',
    'https://arxiv.org/abs/0911.4885',
    'https://www.sciencenews.org/article/fingerprints-form-mystery',
    'https://medlineplus.gov/genetics/understanding/traits/fingerprints',
    'https://www.pbs.org/wgbh/nova/article/koala-fingerprints',
]
BEATS = [
    ('BIG:DEINE|FINGERABDRÜCKE|HELFEN NICHT|BEIM FESTHALTEN', 'point', "Deine Fingerabdrücke helfen dir *nicht* beim Festhalten."),
    ('teaser',  'point', "Und ein Tier hat fast genau die gleichen wie du. Ein *Koala*!"),
    ('intro',   'up',    "Ich bin Doktor Lumen. Folg mir, und du kriegst jeden Tag ein neues *Alltagsrätsel*."),
    ('finger',  'shrug', "Schau mal auf deine Fingerkuppe. Lauter feine *Rillen*, im Kreis und in Schleifen."),
    ('tire',    'point', "Lange dachte man: Das ist wie das Profil von einem *Reifen*. Für besseren Halt."),
    ('lab',     'down',  "Dann haben Forscher in Manchester das getestet. Mit einer glatten *Plexiglasplatte*."),
    ('drag',    'point', "Sie drückten die Platte auf einen Finger, zogen sie drüber und maßen die *Reibung*."),
    ('area',    'up',    "Ergebnis: Die Rillen berühren die Platte nur oben. Ein Drittel weniger *Kontakt*!"),
    ('slip',    'shrug', "Und weniger Kontakt heißt hier: eher *weniger* Halt als mit glatter Haut."),
    ('water',   'point', "Wozu dann das Ganze? Eine Idee: Die Rillen leiten *Wasser* ab, wie kleine Rinnen."),
    ('robo',    'up',    "Noch spannender: In Paris bauten Forscher eine künstliche *Fingerkuppe*. Mit Rillen und ohne."),
    ('vibe',    'point', "Mit Rillen zitterte sie beim Drüberstreichen genau so, dass Nerven feine *Muster* besser spüren."),
    ('womb',    'down',  "Und weißt du, wann deine Abdrücke entstanden sind? Im Bauch deiner Mutter, ab dem dritten *Monat*."),
    ('waves',   'point', "Die Rillen wachsen dort wie *Wellen*, von drei Startpunkten auf jeder Fingerkuppe."),
    ('twins',   'shrug', "Darum sind sie bei jedem anders. Sogar eineiige *Zwillinge* haben verschiedene."),
    ('koala',   'up',    "Jetzt zum Koala. Ein Forscher in Australien schaute sich Koalapfoten an. Und fand *Fingerabdrücke*."),
    ('koala2',  'point', "Unterm Mikroskop sahen sie aus wie unsere. Kaum zu *unterscheiden*!"),
    ('koala3',  'shrug', "Dabei sind wir gar nicht nah verwandt. Die Natur hat das Ganze einfach *zweimal* erfunden."),
    ('outro',   'shrug', "Also: Fehlt am Tatort Eukalyptus, verhör zuerst den *Koala*."),
]

KGREY = (165, 165, 178); KLIGHT = (225, 225, 232); PLEX = (180, 225, 255)


# ------------------------------------------------------------------ helpers
def print_pad(d, cx, cy, rx, ry, n=7, col=SKIN, line=SKIN_D, grow=1.0, w=7, outline=True):
    """Fingertip pad with a whorl of ridges. grow 0..1 lets the ridges appear from the centre."""
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=col, outline=INK if outline else None, width=7)
    for i in range(n, 0, -1):
        f = i / (n + 1)
        if f > grow:
            continue
        ox, oy = rx * f * 0.95, ry * f * 0.95
        dy = (1 - f) * ry * 0.12
        d.arc([cx - ox, cy - oy + dy, cx + ox, cy + oy + dy], 200 + 15 * (i % 2), 520 - 10 * (i % 3), fill=line, width=w)


def loop_pad(d, cx, cy, rx, ry, n=7, col=SKIN, line=SKIN_D, w=7):
    """Loop-type print (for 'different' prints)."""
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=col, outline=INK, width=7)
    for i in range(1, n + 1):
        f = i / (n + 1)
        ox, oy = rx * f * 0.9, ry * f * 0.9
        d.arc([cx - ox - rx * 0.15, cy - oy, cx + ox - rx * 0.15, cy + oy], 180, 360, fill=line, width=w)
        d.line([(cx - ox - rx * 0.15, cy), (cx - ox - rx * 0.15 + rx * 0.5, cy + ry * 0.8)], fill=line, width=w)


def koala(d, cx, cy, s=1.0, lt=0.0, mouth='smile'):
    for ex in (-1, 1):  # fluffy ears
        d.ellipse([cx + ex * 150 * s - 85 * s, cy - 150 * s, cx + ex * 150 * s + 85 * s, cy + 10 * s], fill=KGREY, outline=INK, width=int(7 * s))
        d.ellipse([cx + ex * 150 * s - 48 * s, cy - 110 * s, cx + ex * 150 * s + 48 * s, cy - 25 * s], fill=KLIGHT)
    d.ellipse([cx - 140 * s, cy - 120 * s, cx + 140 * s, cy + 130 * s], fill=KGREY, outline=INK, width=int(7 * s))
    blink = (lt % 3) > 2.85
    for ex in (-60, 60):
        if blink:
            d.line([(cx + ex * s - 16 * s, cy - 20 * s), (cx + ex * s + 16 * s, cy - 20 * s)], fill=INK, width=int(6 * s))
        else:
            d.ellipse([cx + ex * s - 14 * s, cy - 34 * s, cx + ex * s + 14 * s, cy - 6 * s], fill=INK)
    d.rounded_rectangle([cx - 36 * s, cy - 15 * s, cx + 36 * s, cy + 70 * s], int(30 * s), fill=(60, 55, 70), outline=INK, width=int(5 * s))
    if mouth == 'smile':
        d.arc([cx - 30 * s, cy + 60 * s, cx + 30 * s, cy + 100 * s], 20, 160, fill=INK, width=int(5 * s))
    else:
        d.ellipse([cx - 14 * s, cy + 78 * s, cx + 14 * s, cy + 104 * s], fill=INK)


def leaf(d, cx, cy, s=1.0, ang=0.0):
    pts = []
    for k in range(21):
        t = k / 20 * 2 * math.pi
        x = 70 * s * math.cos(t); y = 22 * s * math.sin(t) * (1 if t < math.pi else 1)
        pts.append((cx + x * math.cos(ang) - y * math.sin(ang), cy + x * math.sin(ang) + y * math.cos(ang)))
    d.polygon(pts, fill=(110, 190, 140), outline=INK)
    d.line([(cx - 70 * s * math.cos(ang), cy - 70 * s * math.sin(ang)), (cx + 70 * s * math.cos(ang), cy + 70 * s * math.sin(ang))],
           fill=(60, 130, 90), width=int(4 * s))


def finger_side(d, x0, y0, x1, h, ridges=True, n=9, amp=16):
    """Side view of a finger pad (bottom edge ridged) from x0..x1, bottom at y0."""
    d.rounded_rectangle([x0, y0 - h, x1, y0], int(h / 2), fill=SKIN, outline=INK, width=7)
    if ridges:
        step = (x1 - x0 - 80) / n
        for i in range(n):
            x = x0 + 40 + i * step
            d.ellipse([x, y0 - amp, x + step * 0.7, y0 + amp], fill=SKIN, outline=INK, width=5)
        d.rectangle([x0 + 30, y0 - h + 30, x1 - 30, y0 - amp + 2], fill=SKIN)


def magnifier(d, cx, cy, r, s=1.0):
    d.line([(cx + r * 0.7, cy + r * 0.7), (cx + r * 1.6, cy + r * 1.6)], fill=BROWN, width=int(30 * s))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=int(16 * s))


# ------------------------------------------------------------------ cards
def v_teaser(lt, b):
    im, d = X.new_card()
    title(d, 'FAST GLEICH?!', 96)
    print_pad(d, 200, 380, 130, 170)
    label(d, (200, 600), 'DU', 54, INK, FA)
    k = popk(lt)
    label(d, (470, 380), '=', int(40 + 80 * k), PINK, FA)
    koala(d, 710, 360, 0.75, lt)
    label(d, (710, 600), 'KOALA', 54, INK, FA)
    return im


def v_finger(lt, b):
    im, d = X.new_card()
    title(d, 'RILLEN', 104)
    print_pad(d, 470, 390, 210 + 8 * math.sin(lt * 2), 230, n=9, grow=min(1, 0.2 + lt / 1.2), w=9)
    label(d, (800, 250), 'Kreise', 44, PINK, FB); label(d, (800, 320), 'Schleifen', 44, PINK, FB)
    return im


def v_tire(lt, b):
    im, d = X.new_card()
    title(d, 'WIE EIN REIFEN?', 92)
    cx, cy, r = 300, 380, 200
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(50, 50, 60), outline=INK, width=8)
    for k in range(16):
        a = k * math.pi / 8 + lt * 2
        d.line([(cx + (r - 35) * math.cos(a), cy + (r - 35) * math.sin(a)), (cx + (r - 2) * math.cos(a), cy + (r - 2) * math.sin(a))],
               fill=(110, 110, 125), width=14)
    d.ellipse([cx - 90, cy - 90, cx + 90, cy + 90], fill=GREY, outline=INK, width=6)
    print_pad(d, 700, 370, 120, 150)
    label(d, (700, 590), 'PROFIL = HALT?', 46, INK, FA)
    if lt > 0.5:
        label(d, (520, 220), '?', 110, PINK, FA)
    return im


def v_lab(lt, b):
    im, d = X.new_card()
    title(d, 'TEST IN MANCHESTER', 84)
    k = ease_out(min(1, lt / 0.7))
    d.rounded_rectangle([130, 300 - 20 * k, 810, 380 - 20 * k], 14, fill=PLEX, outline=INK, width=6)
    d.line([(170, 315 - 20 * k), (400, 315 - 20 * k)], fill=WHITE, width=8)
    label(d, (470, 230), 'GLATTES PLEXIGLAS', 44, BLUE, FA)
    finger_side(d, 230, 520, 710, 140)
    sub(d, 'Universität Manchester  •  2009', 625, 40)
    return im


def v_drag(lt, b):
    im, d = X.new_card()
    title(d, 'REIBUNG MESSEN', 92)
    off = 90 * math.sin(lt * 2.5)
    d.rounded_rectangle([170 + off, 210, 770 + off, 280], 14, fill=PLEX, outline=INK, width=6)
    arrow(d, (470 + off - 120, 175), (470 + off + 120, 175), PINK, 10, 28)
    finger_side(d, 230, 420, 710, 140)
    label(d, (190, 560), 'REIBUNG', 44, INK, FA)
    fr = 0.45 + 0.1 * math.sin(lt * 5)
    d.rounded_rectangle([290, 535, 820, 585], 25, fill=(225, 220, 212), outline=INK, width=6)
    d.rounded_rectangle([298, 543, 298 + 514 * fr, 577], 17, fill=CYAN)
    return im


def v_area(lt, b):
    im, d = X.new_card()
    title(d, '⅓ WENIGER KONTAKT', 86)
    d.rounded_rectangle([90, 470, 850, 540], 10, fill=PLEX, outline=INK, width=6)
    finger_side(d, 130, 470, 810, 220, n=9, amp=22)
    if lt > 0.4:
        step = (810 - 130 - 80) / 9
        for i in range(9):
            x = 130 + 40 + i * step + step * 0.35
            d.ellipse([x - 12, 458, x + 12, 482], fill=PINK)
        for i in range(8):
            x = 130 + 40 + (i + 1) * step - step * 0.15
            label(d, (x, 505), '·', 40, DGREY, FA)
    label(d, (470, 610), 'nur die Spitzen berühren', 44, PINK, FB)
    return im


def v_slip(lt, b):
    im, d = X.new_card()
    title(d, 'WENIGER HALT', 96)
    bars(d, [('glatt', 0.9, GRN, 'mehr Kontakt'), ('Rillen', 0.6, PINK, 'weniger')], x0=300, y0=240, w=520, h=80, gap=170,
         k=ease_out(min(1, lt / 0.8)), lw=48)
    sub(d, 'auf glatten Flächen', 610, 44)
    return im


def v_water(lt, b):
    im, d = X.new_card()
    title(d, 'WASSER-RINNEN?', 94)
    print_pad(d, 330, 380, 190, 220, n=8, w=10)
    for j in range(5):
        p = (lt * 0.6 + j / 5) % 1
        x = 220 + j * 55; y = 230 + p * 320
        d.ellipse([x - 14, y - 20, x + 14, y + 16], fill=CYAN, outline=INK, width=3)
    arrow(d, (560, 380), (700, 380), CYAN, 12, 30)
    for j in range(3):
        y = 330 + j * 50 + 10 * math.sin(lt * 4 + j)
        d.ellipse([740, y - 18, 780, y + 18], fill=CYAN, outline=INK, width=4)
    label(d, (760, 560), 'nur eine Idee', 40, DGREY, FB)
    return im


def v_robo(lt, b):
    im, d = X.new_card()
    title(d, 'KUNSTFINGER', 100)
    for k, (x, rid, lab) in enumerate(((250, False, 'OHNE'), (690, True, 'MIT RILLEN'))):
        d.rounded_rectangle([x - 130, 200, x + 130, 470], 60, fill=(190, 200, 220), outline=INK, width=7)
        d.ellipse([x - 40, 280, x + 40, 360], fill=YEL, outline=INK, width=5)  # sensor
        if rid:
            for j in range(7):
                yy = 420 + 0 * j
                d.arc([x - 120 + j * 34, 440, x - 90 + j * 34, 490], 0, 180, fill=INK, width=6)
        else:
            d.line([(x - 120, 468), (x + 120, 468)], fill=INK, width=6)
        label(d, (x, 540), lab, 46, PINK if rid else DGREY, FA)
    sub(d, 'Paris, 2009', 625, 42)
    return im


def v_vibe(lt, b):
    im, d = X.new_card()
    title(d, 'ZITTERN = FÜHLEN', 90)
    for i in range(14):
        x = 90 + i * 55
        d.rectangle([x, 470, x + 26, 520], fill=DGREY)
    d.line([(80, 520), (870, 520)], fill=INK, width=6)
    fx = 340 + 110 * math.sin(lt * 1.5)
    finger_side(d, fx - 170, 466 + 4 * math.sin(lt * 40), fx + 170, 150, n=6, amp=14)
    X.waves(d, fx, 300, lt, PINK, 3)
    label(d, (740, 260), 'NERVEN', 50, PINK, FA)
    label(d, (740, 320), 'merken mehr', 40, INK, FB)
    return im


def v_womb(lt, b):
    im, d = X.new_card()
    title(d, 'AB DEM 3. MONAT', 92)
    d.ellipse([170, 160, 600, 590], fill=(255, 210, 220), outline=INK, width=8)
    head(d, 380, 330, 0.55, 'smile', lt, eyes='closed')
    d.ellipse([310, 400, 470, 540], fill=SKIN, outline=INK, width=6)
    print_pad(d, 760, 380, 110, 140, n=6, grow=min(1, lt / 2.0))
    arrow(d, (600, 380), (645, 380), PINK, 10, 24)
    sub(d, 'fertig etwa im 6. Monat', 630, 40)
    return im


def v_waves(lt, b):
    from PIL import Image, ImageDraw
    im, d = X.new_card()
    title(d, 'WIE WELLEN', 100)
    cx, cy, rx, ry = 520, 385, 220, 240
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=SKIN, outline=INK, width=7)
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    starts = [(cx, cy), (cx, cy - ry + 50), (cx, cy + ry - 50)]
    for si, (sx, sy) in enumerate(starts):
        for k in range(6):
            r = ((lt * 50 + k * 32) % 190) * (1 if si == 0 else 0.6)
            ld.arc([sx - r, sy - r * 0.8, sx + r, sy + r * 0.8], 0, 360, fill=SKIN_D, width=6)
    mask = Image.new('L', im.size, 0)
    ImageDraw.Draw(mask).ellipse([cx - rx + 8, cy - ry + 8, cx + rx - 8, cy + ry - 8], fill=255)
    im.paste(lay, (0, 0), Image.composite(lay.split()[3], Image.new('L', im.size, 0), mask))
    d = ImageDraw.Draw(im)
    for sx, sy in starts:
        d.ellipse([sx - 16, sy - 16, sx + 16, sy + 16], fill=PINK, outline=INK, width=4)
    label(d, (160, 360), '3', 130, PINK, FA); label(d, (160, 460), 'Start-', 38, INK, FB); label(d, (160, 502), 'punkte', 38, INK, FB)
    return im


def v_twins(lt, b):
    im, d = X.new_card()
    title(d, 'EINEIIGE ZWILLINGE', 84)
    head(d, 250, 250, 0.42, 'smile', lt); head(d, 690, 250, 0.42, 'smile', lt)
    print_pad(d, 250, 460, 100, 115, n=6)
    loop_pad(d, 690, 460, 100, 115, n=6)
    k = popk(max(0, lt - 0.4))
    label(d, (470, 460), '=', int(30 + 110 * k), PINK, FA)
    if lt > 0.6:
        d.line([(440, 510), (500, 410)], fill=PINK, width=12)
    sub(d, 'gleiche Gene, andere Abdrücke', 630, 38)
    return im


def v_koala(lt, b):
    im, d = X.new_card()
    vis = b['vis']
    if vis == 'koala':
        title(d, 'KOALA-PFOTE', 98)
        koala(d, 280, 380, 0.95, lt)
        d.ellipse([560, 220, 860, 520], fill=KLIGHT, outline=INK, width=7)
        print_pad(d, 710, 370, 100, 120, n=6, col=(205, 195, 200), line=(120, 110, 125))
        magnifier(d, 710, 370, 150, 0.8)
        sub(d, 'Australien  •  1990er', 625, 42)
    elif vis == 'koala2':
        title(d, 'MENSCH ODER KOALA?', 82)
        print_pad(d, 250, 370, 150, 180, n=8)
        print_pad(d, 690, 370, 150, 180, n=8, col=(215, 205, 205))
        label(d, (250, 600), '?', 70, PINK, FA); label(d, (690, 600), '?', 70, PINK, FA)
        if lt > 0.6:
            magnifier(d, 470 + 200 * math.sin(lt * 2), 330, 90, 0.7)
    else:
        title(d, 'ZWEIMAL ERFUNDEN', 90)
        d.line([(470, 560), (470, 420)], fill=BROWN, width=22)
        d.line([(470, 430), (230, 280)], fill=BROWN, width=18)
        d.line([(470, 430), (710, 280)], fill=BROWN, width=18)
        head(d, 220, 230, 0.4, 'smile', lt)
        koala(d, 720, 230, 0.5, lt)
        sub(d, 'gar nicht nah verwandt', 620, 42)
        if lt > 0.5:
            check(d, 120, 380, 40, 12); check(d, 830, 380, 40, 12)
    return im


def v_outro(lt, b):
    im, d = X.new_card()
    title(d, 'TATVERDÄCHTIG!', 96, PINK)
    koala(d, 300, 400, 0.95, lt, mouth='o')
    leaf(d, 360, 560, 1.0, -0.4)
    d.rounded_rectangle([600, 230, 880, 560], 16, fill=WHITE, outline=INK, width=6)
    label(d, (740, 275), 'BEWEIS', 40, INK, FA)
    print_pad(d, 740, 420, 90, 110, n=6, col=(215, 205, 205), line=INK, w=5)
    return im


VISUALS = {'teaser': v_teaser, 'finger': v_finger, 'tire': v_tire, 'lab': v_lab, 'drag': v_drag, 'area': v_area,
           'slip': v_slip, 'water': v_water, 'robo': v_robo, 'vibe': v_vibe, 'womb': v_womb, 'waves': v_waves,
           'twins': v_twins, 'koala': v_koala, 'koala2': v_koala, 'koala3': v_koala, 'outro': v_outro}
