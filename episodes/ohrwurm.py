# Folge: Warum bleibt ein Lied im Kopf stecken?  (Ohrwürmer)
import math
import explainer as X
from shapes import *

TITLE = "Warum bleibt ein Lied im Kopf stecken?"
SLUG = 'ohrwurm'
CAPTION = ("Kaugummi gegen Ohrwürmer? Forscher haben's getestet – und es klappt 🎵🧠 "
           "#wissen #wusstestdu #lernenmittiktok #ohrwurm #musik #gehirn")
SOURCES = [
    'https://www.apa.org/news/press/releases/2016/11/earworms',
    'https://archive.reading.ac.uk/news-events/2015/April/pr631000.html',
    'https://pmc.ncbi.nlm.nih.gov/articles/PMC4624826/',
    'https://health.clevelandclinic.org/songs-get-stuck-head',
]
BEATS = [
    ('BIG:DER SONG|IN DEINEM KOPF?|KAUGUMMI|HILFT', 'point', "Der Song in deinem Kopf? *Kaugummi* hilft."),
    ('teaser',  'point', "Forscher haben es getestet. Ein Drittel weniger *Ohrwurm*. Kein Witz."),
    ('intro',   'up',    "Ich bin Doktor Lumen. Folg mir, und du kriegst jeden Tag ein neues *Alltagsrätsel*."),
    ('percent', 'shrug', "Fast neun von zehn Menschen haben *jede* Woche einen Ohrwurm."),
    ('loop',    'point', "Und es ist fast nie das ganze Lied. Nur ein kurzes *Stück*, in Dauerschleife."),
    ('loop2',   'down',  "Meist fünfzehn bis dreißig Sekunden. Oft genau der *Refrain*."),
    ('voice',   'point', "Dein Gehirn spielt Musik nämlich innerlich ab. Wie eine leise *Stimme* im Kopf."),
    ('trigger', 'point', "Was startet die Schleife? Am häufigsten: Du hast das Lied *gerade* gehört."),
    ('idle',    'shrug', "Und sie kommt gern, wenn dein Kopf nichts zu tun hat. Beim Abwaschen oder *Spazierengehen*."),
    ('clock',   'down',  "Und er bleibt lange. In einer Studie meist über eine *halbe* Stunde."),
    ('survey',  'point', "Jetzt wird's spannend. Forscher fragten *dreitausend* Leute nach ihren Ohrwürmern."),
    ('top',     'up',    "Platz eins: ein Song von Lady *Gaga*."),
    ('tempo',   'point', "Was haben Ohrwürmer gemeinsam? Sie sind meist *schneller* als andere Lieder."),
    ('contour', 'down',  "Die Melodie geht hoch und wieder runter. Wie bei Morgen kommt der *Weihnachtsmann*."),
    ('jumps',   'point', "Dazu ein paar *überraschende* Sprünge zwischen den Tönen."),
    ('gum',     'point', "Zurück zum Kaugummi. An einer Uni in England testeten Forscher achtundneunzig *Freiwillige*."),
    ('gum2',    'down',  "Lied hören, dann drei Minuten nicht dran denken. Mit Kaugummi kam es ein Drittel *seltener* zurück."),
    ('mouth',   'up',    "Der Grund: Kauen stört vermutlich dein *inneres* Mitsingen."),
    ('tips',    'point', "Noch ein Tipp: Hör das Lied einmal *komplett* zu Ende. Oder lös ein Rätsel."),
    ('outro',   'shrug', "Und falls jetzt Lady Gaga in deinem Kopf läuft... sorry. Hier, *Kaugummi*."),
]

GUM = (255, 140, 190); MINT = (120, 225, 200)


def note(d, x, y, s=1.0, col=PINK, double=False):
    """a music note whose head sits at (x, y)"""
    r = 26 * s
    d.ellipse([x - r * 1.25, y - r, x + r * 1.25, y + r], fill=col, outline=INK, width=int(5 * s))
    d.line([(x + r * 1.1, y), (x + r * 1.1, y - 110 * s)], fill=INK, width=int(9 * s))
    if double:
        x2 = x + 90 * s
        d.ellipse([x2 - r * 1.25, y - r, x2 + r * 1.25, y + r], fill=col, outline=INK, width=int(5 * s))
        d.line([(x2 + r * 1.1, y), (x2 + r * 1.1, y - 110 * s)], fill=INK, width=int(9 * s))
        d.polygon([(x + r * 1.1 - 4 * s, y - 110 * s), (x2 + r * 1.1 + 4 * s, y - 110 * s),
                   (x2 + r * 1.1 + 4 * s, y - 84 * s), (x + r * 1.1 - 4 * s, y - 84 * s)], fill=INK)
    else:
        d.line([(x + r * 1.1, y - 110 * s), (x + r * 1.1 + 40 * s, y - 70 * s)], fill=INK, width=int(9 * s))


def gum(d, cx, cy, s=1.0, ang=0):
    """a stick of chewing gum in a wrapper"""
    w, h = 300 * s, 90 * s
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], int(18 * s), fill=GUM, outline=INK, width=int(7 * s))
    d.rectangle([cx - w * 0.18, cy - h / 2 + 4 * s, cx + w * 0.18, cy + h / 2 - 4 * s], fill=WHITE)
    label(d, (cx, cy), 'GUM', int(46 * s), INK, FA)


def bubble(d, cx, cy, r, col=GUM):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col, outline=INK, width=7)
    d.ellipse([cx - r * 0.55, cy - r * 0.6, cx - r * 0.25, cy - r * 0.3], fill=WHITE)


def person(d, cx, cy, s=1.0, col=CYAN):
    d.ellipse([cx - 32 * s, cy - 110 * s, cx + 32 * s, cy - 46 * s], fill=col, outline=INK, width=int(6 * s))
    d.rounded_rectangle([cx - 46 * s, cy - 40 * s, cx + 46 * s, cy + 70 * s], int(30 * s), fill=col, outline=INK, width=int(6 * s))


def loop_arrow(d, cx, cy, r, lt, col=PINK):
    a0 = (lt * 220) % 360
    d.arc([cx - r, cy - r, cx + r, cy + r], a0, a0 + 300, fill=col, width=22)
    a = math.radians(a0 + 300)
    tip = (cx + r * math.cos(a), cy + r * math.sin(a))
    tang = a + math.pi / 2
    p1 = (tip[0] - 50 * math.cos(tang - 0.5), tip[1] - 50 * math.sin(tang - 0.5))
    p2 = (tip[0] - 50 * math.cos(tang + 0.5), tip[1] - 50 * math.sin(tang + 0.5))
    d.polygon([tip, p1, p2], fill=col)


# ------------------------------------------------------------------ cards
def v_teaser(lt, b):
    im, d = X.new_card()
    title(d, 'KAUGUMMI-TEST', 92)
    gum(d, 270, 360, 1.05)
    k = popk(lt, 0.5)
    if k > 0.05:
        bubble(d, 270, 230, 60 * k)
    label(d, (680, 340), '−1/3', int(170 * max(0.2, k)), PINK, FA)
    sub(d, 'weniger Ohrwurm', 625, 46)
    return im


def v_percent(lt, b):
    im, d = X.new_card()
    title(d, '9 VON 10', 110, PINK)
    for i in range(10):
        x = 110 + i * 80
        col = PINK if i < 9 and lt > 0.12 * i else (205, 205, 215)
        person(d, x, 380, 0.85, col)
        if i < 9 and lt > 0.12 * i:
            note(d, x - 4, 255 - 8 * math.sin(lt * 6 + i), 0.33, YEL)
    sub(d, 'jede Woche einen Ohrwurm', 590, 46)
    return im


def v_loop(lt, b):
    im, d = X.new_card()
    if b['vis'] == 'loop':
        title(d, 'DAUERSCHLEIFE', 96)
        loop_arrow(d, 470, 380, 190, lt)
        note(d, 450, 420, 0.9, YEL, double=True)
        sub(d, 'nur ein kurzes Stück', 625, 46)
    else:
        title(d, 'DER REFRAIN', 100)
        # song timeline
        x0, x1, y = 80, 860, 330
        d.rounded_rectangle([x0, y - 40, x1, y + 40], 20, fill=(225, 225, 235), outline=INK, width=6)
        hx0, hx1 = 400, 600
        k = ease_out(min(1, lt / 0.6))
        d.rounded_rectangle([hx0, y - 40, hx0 + (hx1 - hx0) * k, y + 40], 20, fill=PINK, outline=INK, width=6)
        label(d, (240, y), 'Strophe', 40, DGREY, FB); label(d, (740, y), 'Strophe', 40, DGREY, FB)
        if k > 0.9:
            loop_arrow(d, 500, 470, 70, lt, PINK)
        label(d, (500, 600), '15–30 SEKUNDEN', 62, INK, FA)
    return im


def v_voice(lt, b):
    im, d = X.new_card()
    title(d, 'KOPF-MUSIK', 100)
    head(d, 300, 400, 1.05, 'smile', lt)
    # thought bubble with notes
    for j, (x, y, r) in enumerate(((430, 260, 16), (470, 220, 24))):
        d.ellipse([x - r, y - r, x + r, y + r], fill=WHITE, outline=INK, width=5)
    d.ellipse([500, 150, 880, 420], fill=WHITE, outline=INK, width=7)
    note(d, 610, 330 - 12 * math.sin(lt * 5), 0.8, PINK)
    note(d, 720, 320 - 12 * math.sin(lt * 5 + 1), 0.8, CYAN, double=True)
    sub(d, 'leise, aber in Dauerschleife', 620, 44)
    return im


def v_trigger(lt, b):
    im, d = X.new_card()
    title(d, 'GERADE GEHÖRT', 96)
    # radio
    d.rounded_rectangle([90, 250, 390, 470], 30, fill=ORANGE, outline=INK, width=8)
    d.ellipse([130, 300, 260, 430], fill=DGREY, outline=INK, width=6)
    d.rectangle([285, 300, 360, 340], fill=WHITE, outline=INK, width=5)
    d.line([(150, 250), (110, 180)], fill=INK, width=8)
    for k in range(3):
        ph = (lt * 0.8 + k / 3) % 1
        note(d, 420 + 300 * ph, 360 - 120 * math.sin(ph * math.pi), 0.55, [PINK, YEL, CYAN][k])
    X.brain(d, 770, 380, 0.42)
    label(d, (470, 600), 'häufigster Auslöser', 46, PINK, FB)
    return im


def v_idle(lt, b):
    im, d = X.new_card()
    title(d, 'KOPF IM LEERLAUF', 88)
    # dishes: plate + sponge
    d.ellipse([90, 250, 400, 470], fill=WHITE, outline=INK, width=8)
    d.ellipse([160, 300, 330, 420], outline=GREY, width=6)
    sx = 245 + 60 * math.sin(lt * 6)
    d.rounded_rectangle([sx - 60, 330, sx + 60, 390], 14, fill=YEL, outline=INK, width=6)
    for k in range(4):
        bx = 120 + k * 70; by = 230 - 20 * ((lt * 1.5 + k * 0.3) % 1) * 3
        d.ellipse([bx - 14, by - 14, bx + 14, by + 14], outline=CYAN, width=5)
    # footprints
    for k in range(5):
        on = (lt * 3) % 5 >= k
        if on:
            x = 560 + k * 70; y = 440 - k * 45 + (20 if k % 2 else -20)
            d.ellipse([x - 22, y - 34, x + 22, y + 34], fill=BROWN)
    note(d, 470, 560, 0.6, PINK); note(d, 760, 250, 0.55, YEL, double=True)
    sub(d, 'Abwaschen  •  Spazierengehen', 625, 44)
    return im


def v_clock(lt, b):
    im, d = X.new_card()
    title(d, '½ STUNDE', 104)
    X.stopwatch(d, 330, 390, 170, min(0.6, lt * 0.35))
    loop_arrow(d, 690, 370, 120, lt)
    note(d, 675, 400, 0.6, YEL, double=True)
    sub(d, 'oft länger als eine halbe Stunde', 625, 44)
    return im


def v_survey(lt, b):
    im, d = X.new_card()
    title(d, '3.000 LEUTE', 104)
    n = min(48, int(lt * 50) + 1)
    for i in range(n):
        person(d, 105 + (i % 12) * 66, 270 + (i // 12) * 88, 0.42, [CYAN, PINK, GRN, YEL][i % 4])
    sub(d, 'Studie in England  •  2016', 605, 40)
    return im


def v_top(lt, b):
    im, d = X.new_card()
    title(d, 'TOP-OHRWÜRMER', 92)
    rows = [('1', 'Bad Romance', 'Lady Gaga', YEL), ('2', "Can't Get You Out Of My Head", 'Kylie Minogue', (225, 225, 235)),
            ('3', "Don't Stop Believin'", 'Journey', (240, 200, 160))]
    for i, (n, song, art, col) in enumerate(rows):
        if lt < 0.25 * (2 - i):
            continue
        y = 210 + i * 140
        d.rounded_rectangle([70, y, 860, y + 115], 26, fill=col if i == 0 else WHITE, outline=INK, width=6)
        d.ellipse([90, y + 17, 170, y + 97], fill=col, outline=INK, width=5)
        label(d, (130, y + 57), n, 52, INK, FA)
        label(d, (200, y + 40), song, 40 if i else 46, INK, FI, anchor='lm')
        label(d, (200, y + 86), art, 32, DGREY, FB, anchor='lm')
    return im


def v_tempo(lt, b):
    im, d = X.new_card()
    title(d, 'SCHNELLER', 104)
    # metronome
    cx, cy = 470, 560
    d.polygon([(cx - 150, cy), (cx + 150, cy), (cx + 70, cy - 380), (cx - 70, cy - 380)], fill=ORANGE, outline=INK)
    d.line([(cx - 150, cy), (cx - 70, cy - 380), (cx + 70, cy - 380), (cx + 150, cy), (cx - 150, cy)], fill=INK, width=8)
    a = math.radians(32 * math.sin(lt * 9))
    tip = (cx + 330 * math.sin(a), cy - 40 - 330 * math.cos(a))
    d.line([(cx, cy - 40), tip], fill=INK, width=12)
    d.rectangle([tip[0] * 0.3 + cx * 0.7 - 30 + (tip[0] - cx) * 0.4, cy - 260, tip[0] * 0.3 + cx * 0.7 + 30 + (tip[0] - cx) * 0.4, cy - 220],
                fill=YEL, outline=INK, width=5)
    label(d, (170, 330), 'TICK', 60, PINK, FA); label(d, (770, 330), 'TACK', 60, PINK, FA)
    return im


def v_contour(lt, b):
    im, d = X.new_card()
    title(d, 'HOCH + RUNTER', 96)
    ys = [470, 470, 330, 330, 260, 260, 330, 400, 400, 440, 440, 470]
    n = min(len(ys), int(lt * 9) + 1)
    pts = [(110 + i * 66, ys[i]) for i in range(len(ys))]
    if n > 1:
        d.line(pts[:n], fill=PINK + (140,), width=10, joint='curve')
    for i in range(n):
        note(d, pts[i][0], pts[i][1], 0.42, YEL if i % 2 else CYAN)
    sub(d, '„Morgen kommt der Weihnachtsmann“', 610, 40)
    return im


def v_jumps(lt, b):
    im, d = X.new_card()
    title(d, 'SPRÜNGE', 104)
    for k in range(5):
        d.line([(80, 260 + k * 55), (860, 260 + k * 55)], fill=GREY, width=4)
    seq = [(170, 480), (330, 260), (490, 480), (650, 300), (800, 300)]
    n = min(len(seq), int(lt * 4) + 1)
    for i in range(n):
        x, y = seq[i]
        if i > 0:
            px, py = seq[i - 1]
            d.arc([px, min(py, y) - 80, x, max(py, y) + 20], 200, 340, fill=PINK, width=8)
        note(d, x, y, 0.6, YEL)
    sub(d, 'große Sprünge  •  wiederholte Töne', 620, 42)
    return im


def v_gum(lt, b):
    im, d = X.new_card()
    if b['vis'] == 'gum':
        title(d, '98 FREIWILLIGE', 96)
        n = min(36, int(lt * 40) + 1)
        for i in range(n):
            person(d, 110 + (i % 12) * 66, 250 + (i // 12) * 88, 0.42, [GUM, MINT, YEL][i % 3])
        gum(d, 470, 545, 0.8)
        label(d, (470, 630), 'Uni Reading, England  •  2015', 36, DGREY, FB)
    else:
        title(d, 'EIN DRITTEL WENIGER', 82)
        k = ease_out(min(1, lt / 0.8))
        bars(d, [('ohne', 0.9, CYAN, ''), ('mit Gum', 0.6, PINK, '−1/3')], x0=300, y0=230, w=520, h=90, gap=170, k=k, lw=44)
        sub(d, '3 Minuten: wie oft kam das Lied zurück?', 600, 38)
    return im


def v_mouth(lt, b):
    im, d = X.new_card()
    title(d, 'INNERES MITSINGEN', 88)
    chew = 'o' if (lt * 4) % 1 < 0.5 else 'smile'
    head(d, 290, 400, 1.05, chew, lt)
    k = popk(lt, 0.5)
    bubble(d, 360, 470, 34 * k)
    d.ellipse([530, 190, 880, 450], fill=WHITE, outline=INK, width=7)
    note(d, 680, 360, 0.75, PINK, double=True)
    if lt > 0.5:
        cross(d, 705, 320, 110, 20)
    sub(d, 'Kauen stört die innere Stimme', 620, 44)
    return im


def v_tips(lt, b):
    im, d = X.new_card()
    title(d, 'NOCH 2 TIPPS', 96)
    # full song: play button + full bar
    d.ellipse([110, 200, 330, 420], fill=GRN, outline=INK, width=8)
    d.polygon([(190, 250), (190, 370), (290, 310)], fill=WHITE, outline=INK)
    k = ease_out(min(1, lt / 0.8))
    d.rounded_rectangle([90, 450, 350, 490], 16, fill=(225, 225, 235), outline=INK, width=5)
    d.rounded_rectangle([90, 450, 90 + 260 * k, 490], 16, fill=GRN, outline=INK, width=5)
    label(d, (220, 560), 'zu Ende hören', 40, INK, FB)
    # puzzle: 3x3 grid
    if lt > 0.4:
        for r in range(3):
            for c in range(3):
                x = 580 + c * 85; y = 200 + r * 85
                d.rectangle([x, y, x + 80, y + 80], fill=YEL if (r + c) % 2 == 0 else WHITE, outline=INK, width=5)
        label(d, (707, 245 + 85), '?', 70, INK, FA)
        label(d, (707, 560), 'Rätsel lösen', 40, INK, FB)
    return im


def v_outro(lt, b):
    im, d = X.new_card()
    title(d, 'SORRY. HIER!', 104)
    note(d, 250, 400 + 10 * math.sin(lt * 6), 1.0, YEL, double=True)
    label(d, (330, 560), 'Lady Gaga, Dauerschleife', 36, DGREY, FB)
    k = popk(lt, 0.6)
    gum(d, 680, 330, 0.85)
    bubble(d, 680, 470, 30 + 60 * k * (0.9 + 0.1 * math.sin(lt * 4)))
    return im


VISUALS = {'teaser': v_teaser, 'percent': v_percent, 'loop': v_loop, 'loop2': v_loop, 'voice': v_voice,
           'trigger': v_trigger, 'idle': v_idle, 'clock': v_clock, 'survey': v_survey, 'top': v_top, 'tempo': v_tempo,
           'contour': v_contour, 'jumps': v_jumps, 'gum': v_gum, 'gum2': v_gum, 'mouth': v_mouth,
           'tips': v_tips, 'outro': v_outro}
