# Folge: Warum schnurren Katzen?   (Stimmlippen-Polster Wien 2023, Schnurren auch bei Stress, Gepard vs. Löwe,
#                                     "Bettel-Schnurren" mit verstecktem Miau-Ton, Sussex 2009)
import math
import explainer as X
from shapes import *

TITLE = "Warum schnurren Katzen?"
SLUG = 'schnurren'
CAPTION = ("Im Schnurren deiner Katze steckt ein Geheimcode 🐈🔊 Und der bringt dich dazu, sie zu füttern. "
           "#wissen #wusstestdu #lernenmittiktok #katzen #tiere #fakten")
SOURCES = [
    'https://medienportal.univie.ac.at/en/media/recent-press-releases/detailansicht-en/artikel/cats-purr-differently-than-previously-thought',
    'https://www.sciencedaily.com/releases/2009/07/090713121348.htm',
    'https://panthera.org/blog-post/which-big-cats-purr',
    'https://www.scientificamerican.com/article/why-do-cats-purr/',
]
BEATS = [
    ('BIG:IM SCHNURREN|DEINER KATZE|STECKT EIN|GEHEIMCODE', 'point', "Im Schnurren deiner Katze steckt ein *Geheimcode*."),
    ('teaser',  'point', "Und der bringt dich dazu, sie zu *füttern*."),
    ('intro',   'up',    "Ich bin Doktor Lumen. Folg mir, und du kriegst jeden Tag ein neues *Alltagsrätsel*."),
    ('old',     'shrug', "Lange dachte man: Schnurren klappt nur mit Muskeln im Hals, die ständig *zucken*."),
    ('old2',    'down',  "Zwanzig bis dreißig Mal pro Sekunde, jedes Mal gesteuert vom *Gehirn*."),
    ('vienna',  'point', "Dann testete ein Team aus *Wien* Kehlköpfe von Katzen im Labor. Ganz ohne Gehirn."),
    ('air',     'up',    "Sie bliesen nur Luft hindurch. Und der Kehlkopf schnurrte *trotzdem*!"),
    ('pad',     'point', "Das Geheimnis: kleine *Polster* in den Stimmlippen."),
    ('pad2',    'down',  "Damit schafft ein Tier von ein paar Kilo diesen super *tiefen* Ton."),
    ('breath',  'point', "Und das beim Einatmen und beim Ausatmen. Ohne *Pause*."),
    ('fry',     'shrug', "Fast wie deine *Knarzstimme*. Probier's mal: ganz tief und ganz langsam."),
    ('why',     'point', "Aber schnurren Katzen nur aus *Glück*? Nein."),
    ('vet',     'down',  "Sie schnurren auch beim Tierarzt. Oder wenn sie *verletzt* sind."),
    ('heal',    'shrug', "Manche Forscher vermuten, die tiefen Töne helfen beim *Heilen*. Bewiesen ist das aber nicht."),
    ('big',     'point', "Jetzt wird's verrückt: Ein *Gepard* kann schnurren. Ein Löwe nicht."),
    ('roar',    'down',  "Löwen und Tiger können dafür *brüllen*. Echtes Schnurren schaffen sie nicht."),
    ('code',    'point', "Jetzt zum Geheimcode. Forscher in England nahmen Katzen auf, die *Futter* wollten."),
    ('cry',     'up',    "Im Schnurren versteckt: ein hoher Ton, fast wie ein *Miauen*."),
    ('cry2',    'down',  "Den Ton übertreiben die Katzen mit der Zeit. Sie haben *gelernt*, was wirkt."),
    ('people',  'point', "Menschen fanden dieses Schnurren viel *dringender*. Sogar Leute ohne eigene Katze!"),
    ('nocry',   'down',  "Forscher schnitten den hohen Ton heraus. Und plötzlich klang es *harmloser*."),
    ('outro',   'shrug', "Deine Katze schnurrt also nicht einfach. Sie *verhandelt*."),
]

GRAYC = (160, 160, 175); LION = (230, 180, 90); MANE = (180, 110, 40); CHEE = (245, 200, 110); THROAT = (255, 175, 185)


def bowl(d, cx, cy, s=1.0, full=True):
    if full:
        for k in range(7):
            x = cx - 90 * s + k * 30 * s
            d.ellipse([x - 22 * s, cy - 50 * s, x + 22 * s, cy - 8 * s], fill=BROWN, outline=INK, width=int(4 * s))
    d.chord([cx - 140 * s, cy - 90 * s, cx + 140 * s, cy + 80 * s], 0, 180, fill=RED, outline=INK, width=int(8 * s))
    d.line([(cx - 140 * s, cy - 5 * s), (cx + 140 * s, cy - 5 * s)], fill=INK, width=int(8 * s))


def purr_wave(d, x0, y0, w, amp, lt, col=PINK, cyc=10, spike=None, width=9):
    """low wobbly purr line; spike = (pos 0..1) adds a high squiggle (the hidden cry)"""
    pts = []
    for i in range(201):
        t = i / 200
        v = amp * math.sin(t * cyc * 2 * math.pi + lt * 8)
        if spike is not None:
            g = math.exp(-((t - spike) / 0.08) ** 2)
            v += amp * 0.9 * g * math.sin(t * 90 * 2 * math.pi)
        pts.append((x0 + w * t, y0 + v))
    d.line(pts, fill=col, width=width, joint='curve')


def larynx(d, cx, cy, s=1.0, open_k=0.5, pads=False, glow=False):
    """top view of the vocal folds: a tube ring with two folds (optionally with fat pads)"""
    d.ellipse([cx - 170 * s, cy - 150 * s, cx + 170 * s, cy + 150 * s], fill=THROAT, outline=INK, width=int(8 * s))
    gap = 12 * s + 30 * s * open_k
    d.ellipse([cx - gap, cy - 110 * s, cx + gap, cy + 110 * s], fill=(90, 30, 50))
    for sgn in (-1, 1):
        x_in = cx + sgn * gap
        x_out = cx + sgn * 130 * s
        d.polygon([(x_in, cy - 110 * s), (x_out, cy - 70 * s), (x_out, cy + 70 * s), (x_in, cy + 110 * s)],
                  fill=(250, 235, 225), outline=INK)
        d.line([(x_in, cy - 110 * s), (x_in, cy + 110 * s)], fill=INK, width=int(6 * s))
        if pads:
            px = cx + sgn * (gap + 32 * s)
            col = YEL if glow else (255, 220, 120)
            d.ellipse([px - 30 * s, cy - 55 * s, px + 30 * s, cy + 55 * s], fill=col, outline=INK, width=int(5 * s))


def lion(d, cx, cy, s=1.0, roar=False, lt=0.0):
    for k in range(18):
        a = k / 18 * 2 * math.pi
        x = cx + 150 * s * math.cos(a); y = cy + 150 * s * math.sin(a)
        d.ellipse([x - 55 * s, y - 55 * s, x + 55 * s, y + 55 * s], fill=MANE, outline=INK, width=int(5 * s))
    d.ellipse([cx - 150 * s, cy - 150 * s, cx + 150 * s, cy + 150 * s], fill=MANE)
    d.ellipse([cx - 115 * s, cy - 110 * s, cx + 115 * s, cy + 120 * s], fill=LION, outline=INK, width=int(7 * s))
    for ex in (-45, 45):
        d.ellipse([cx + ex * s - 13 * s, cy - 45 * s, cx + ex * s + 13 * s, cy - 15 * s], fill=INK)
    d.polygon([(cx - 22 * s, cy + 5 * s), (cx + 22 * s, cy + 5 * s), (cx, cy + 30 * s)], fill=(120, 60, 50))
    if roar:
        k = 0.7 + 0.3 * abs(math.sin(lt * 5))
        d.ellipse([cx - 45 * s, cy + 40 * s, cx + 45 * s, cy + (60 + 50 * k) * s], fill=(120, 30, 50), outline=INK, width=int(6 * s))
    else:
        d.arc([cx - 40 * s, cy + 25 * s, cx + 40 * s, cy + 70 * s], 20, 160, fill=INK, width=int(6 * s))


def cheetah(d, cx, cy, s=1.0, lt=0.0):
    cat(d, cx, cy, s, CHEE, lt)
    rr = [(-100, -70), (90, -80), (-30, -100), (40, 70), (-90, 60), (110, 20), (0, -60)]
    for (x, y) in rr:
        d.ellipse([cx + x * s - 11 * s, cy + y * s - 11 * s, cx + x * s + 11 * s, cy + y * s + 11 * s], fill=INK)
    for ex in (-1, 1):   # tear marks
        d.line([(cx + ex * 55 * s, cy - 2 * s), (cx + ex * 35 * s, cy + 45 * s)], fill=INK, width=int(7 * s))


def cat_purr(d, cx, cy, s, lt, col=ORANGE):
    """cat face with small purr ripples on both sides"""
    cat(d, cx, cy, s, col, lt)
    for sgn in (-1, 1):
        for k in range(3):
            ph = (lt * 1.5 + k / 3) % 1
            r = (170 + 90 * ph) * s
            a0, a1 = (-35, 35) if sgn > 0 else (145, 215)
            d.arc([cx - r, cy - r, cx + r, cy + r], a0, a1, fill=PINK, width=int(9 * s))


def person(d, cx, cy, s=1.0, col=CYAN):
    d.ellipse([cx - 32 * s, cy - 110 * s, cx + 32 * s, cy - 46 * s], fill=col, outline=INK, width=int(6 * s))
    d.rounded_rectangle([cx - 46 * s, cy - 40 * s, cx + 46 * s, cy + 70 * s], int(30 * s), fill=col, outline=INK, width=int(6 * s))


# ------------------------------------------------------------------ cards
def v_teaser(lt, b):
    im, d = X.new_card()
    title(d, 'SCHNURR = FUTTER?', 86)
    cat_purr(d, 280, 390, 0.85, lt)
    k = ease_out(min(1, lt / 0.7))
    bowl(d, 700, 420 - 40 * (1 - k), 0.9, full=lt > 0.5)
    arrow(d, (440, 400), (560, 400), PINK, 12, 32)
    sub(d, 'ein versteckter Trick', 625, 46)
    return im


def v_old(lt, b):
    im, d = X.new_card()
    if b['vis'] == 'old':
        title(d, 'DIE ALTE IDEE', 92)
        cat(d, 300, 380, 0.8, GRAYC, lt)
        # throat muscle twitching
        z = 8 * math.sin(lt * 40)
        d.rounded_rectangle([560, 300 + z, 840, 440 - z], 50, fill=(240, 110, 120), outline=INK, width=7)
        for j in range(4):
            x = 600 + j * 65
            d.line([(x, 320 + z), (x, 420 - z)], fill=(190, 60, 80), width=6)
        label(d, (700, 500), 'MUSKEL ZUCKT', 46, PINK, FA)
        sub(d, '„Schnurren = Muskelzucken“', 620, 44)
    else:
        title(d, '20–30 MAL PRO SEKUNDE', 72)
        X.brain(d, 250, 360, 0.6)
        on = (lt * 6) % 1 < 0.5
        for j in range(5):
            x = 430 + j * 70
            col = YEL if on else (230, 220, 180)
            d.polygon([(x, 330), (x + 40, 330), (x + 20, 370), (x + 50, 370), (x, 430), (x + 12, 385), (x - 15, 385)],
                      fill=col, outline=INK)
        d.rounded_rectangle([780, 300, 880, 440], 40, fill=(240, 110, 120) if on else (250, 170, 175), outline=INK, width=7)
        sub(d, 'Gehirn  →  Signal  →  Muskel', 615, 46)
    return im


def v_vienna(lt, b):
    im, d = X.new_card()
    if b['vis'] == 'vienna':
        title(d, 'LABOR IN WIEN', 92)
        # lab table with larynx in a dish
        d.rectangle([90, 470, 850, 500], fill=BROWN, outline=INK, width=6)
        d.ellipse([300, 410, 640, 490], fill=(215, 235, 245), outline=INK, width=6)
        larynx(d, 470, 395, 0.45, 0.3)
        # crossed brain
        X.brain(d, 760, 300, 0.33, dim=True)
        cross(d, 760, 300, 80, 14)
        label(d, (210, 290), 'KEHLKOPF', 48, INK, FA)
        sub(d, 'Universität Wien  •  2023', 615, 44)
    else:
        title(d, 'NUR LUFT – UND...', 86)
        larynx(d, 560, 380, 0.85, 0.5 + 0.5 * math.sin(lt * 30))
        for j in range(4):   # air puffs from the left
            ph = (lt * 1.2 + j / 4) % 1
            x = 100 + 260 * ph
            d.ellipse([x - 28, 360 - 22 + (j % 2) * 40, x + 28, 360 + 22 + (j % 2) * 40], fill=(200, 230, 255), outline=INK, width=4)
        label(d, (200, 260), 'LUFT', 52, BLUE, FA)
        if lt > 0.6:
            label(d, (560, 600), 'SCHNURRRR!', 66, PINK, FA)
    return im


def v_pad(lt, b):
    im, d = X.new_card()
    if b['vis'] == 'pad':
        title(d, 'GEHEIME POLSTER', 90)
        larynx(d, 470, 380, 1.15, 0.35, pads=True, glow=(lt * 3) % 1 < 0.5)
        arrow(d, (160, 220), (380, 340), PINK, 10, 30)
        arrow(d, (780, 220), (560, 340), PINK, 10, 30)
        sub(d, 'in den Stimmlippen', 625, 46)
    else:
        title(d, 'KLEIN, ABER TIEF', 90)
        cat(d, 230, 390, 0.6, GRAYC, lt)
        label(d, (230, 560), 'ein paar Kilo', 42, DGREY, FB)
        purr_wave(d, 430, 380, 430, 70, lt, PINK, cyc=4, width=12)
        label(d, (645, 520), '20–30 Hz', 64, INK, FA)
    return im


def v_breath(lt, b):
    im, d = X.new_card()
    title(d, 'EIN + AUS', 100)
    cat_purr(d, 470, 390, 0.8, lt, GRAYC)
    inhale = (lt * 0.8) % 1 < 0.5
    if inhale:
        arrow(d, (110, 390), (230, 390), BLUE, 12, 32); label(d, (150, 330), 'EIN', 44, BLUE, FA)
    else:
        arrow(d, (710, 390), (830, 390), PINK, 12, 32); label(d, (790, 330), 'AUS', 44, PINK, FA)
    sub(d, 'schnurrt ohne Pause', 620, 46)
    return im


def v_learn(lt, b):
    im, d = X.new_card()
    title(d, 'GELERNT!', 104)
    cat_purr(d, 260, 390, 0.7, lt)
    person(d, 700, 420, 1.3, CYAN)
    k = min(3, int(lt * 4))
    d.rounded_rectangle([470, 210, 640, 290], 30, fill=YEL, outline=INK, width=6)
    label(d, (555, 250), 'MIAU' + '!' * (1 + k), 40, INK, FA)
    sub(d, 'Trick verfeinert', 625, 46)
    return im


def v_fry(lt, b):
    im, d = X.new_card()
    title(d, 'KNARZSTIMME', 96)
    head(d, 260, 390, 0.9, 'o', lt)
    purr_wave(d, 450, 300, 400, 30, lt, PINK, cyc=6)
    purr_wave(d, 450, 450, 400, 30, lt + 0.3, ORANGE, cyc=6)
    label(d, (650, 230), 'DU', 48, PINK, FA)
    label(d, (650, 380), 'KATZE', 48, ORANGE, FA)
    sub(d, 'ähnliche Technik!', 615, 48)
    return im


def v_why(lt, b):
    im, d = X.new_card()
    if b['vis'] == 'why':
        title(d, 'NUR AUS GLÜCK?', 96)
        cat_purr(d, 470, 390, 0.95, lt)
        if lt > 0.5:
            label(d, (820, 250), '?', 140, PINK, FA)
    elif b['vis'] == 'vet':
        title(d, 'AUCH BEIM TIERARZT', 82)
        cat_purr(d, 300, 390, 0.75, lt, GRAYC)
        # bandage
        d.rounded_rectangle([170, 250, 330, 290], 14, fill=WHITE, outline=INK, width=5)
        # vet cross sign
        d.rounded_rectangle([600, 240, 840, 480], 30, fill=WHITE, outline=INK, width=7)
        d.rectangle([690, 270, 750, 450], fill=RED); d.rectangle([630, 330, 810, 390], fill=RED)
        sub(d, 'Stress  •  Schmerzen', 620, 46)
    else:
        title(d, 'HEILEN? VIELLEICHT', 84)
        # bone
        k = 0.5 + 0.5 * math.sin(lt * 4)
        for (x, y) in ((260, 330), (260, 430), (680, 330), (680, 430)):
            d.ellipse([x - 60, y - 60, x + 60, y + 60], fill=WHITE, outline=INK, width=7)
        d.rectangle([260, 330, 680, 430], fill=WHITE)
        d.line([(260, 330), (680, 330)], fill=INK, width=7); d.line([(260, 430), (680, 430)], fill=INK, width=7)
        purr_wave(d, 200, 380, 540, 18, lt, PINK, cyc=8)
        badge(d, 470, 560, 'NICHT BEWIESEN', 50, YEL, lt)
    return im


def v_big(lt, b):
    im, d = X.new_card()
    if b['vis'] == 'big':
        title(d, 'GEPARD vs. LÖWE', 88)
        cheetah(d, 240, 380, 0.72, lt)
        lion(d, 700, 380, 0.72)
        check(d, 240, 590, 45, 14)
        if lt > 0.5:
            cross(d, 700, 590, 40, 14)
        label(d, (240, 210), 'SCHNURRT', 40, GRN, FA)
        if lt > 0.5:
            label(d, (700, 200), 'NÖ', 46, RED, FA)
    else:
        title(d, 'BRÜLLEN STATT SCHNURREN', 70)
        lion(d, 330, 380, 0.85, roar=True, lt=lt)
        for j in range(3):
            ph = (lt * 1.6 + j / 3) % 1
            r = 60 + 150 * ph
            d.arc([560 - r, 380 - r, 560 + r, 380 + r], -40, 40, fill=ORANGE, width=12)
        label(d, (740, 560), 'ROAAAR', 56, ORANGE, FA)
    return im


def v_code(lt, b):
    im, d = X.new_card()
    if b['vis'] == 'code':
        title(d, 'AUFNAHME LÄUFT', 90)
        cat_purr(d, 260, 380, 0.7, lt)
        # microphone
        d.rounded_rectangle([560, 240, 640, 380], 40, fill=DGREY, outline=INK, width=7)
        d.arc([540, 300, 660, 420], 0, 180, fill=INK, width=8)
        d.line([(600, 420), (600, 480)], fill=INK, width=8)
        if (lt * 2) % 1 < 0.6:
            d.ellipse([720, 240, 760, 280], fill=RED)
            label(d, (810, 260), 'REC', 40, RED, FA)
        bowl(d, 770, 480, 0.5, full=False)
        sub(d, 'Uni Sussex, England  •  2009', 620, 42)
    else:
        title(d, 'VERSTECKTES MIAU', 88)
        purr_wave(d, 90, 340, 760, 45, lt, DGREY, cyc=8, spike=0.55)
        k = 0.5 + 0.5 * math.sin(lt * 6)
        d.ellipse([400, 230, 600, 450], outline=PINK, width=int(8 + 4 * k))
        label(d, (500, 520), 'hoher Ton', 50, PINK, FA)
        label(d, (210, 520), 'tiefes Schnurren', 36, DGREY, FB)
    return im


def v_people(lt, b):
    im, d = X.new_card()
    if b['vis'] == 'people':
        title(d, 'KLINGT DRINGEND!', 90)
        for i in range(6):
            x = 130 + i * 136
            person(d, x, 360, 0.9, [CYAN, PINK, GRN, YEL, ORANGE, BLUE][i])
            if lt > 0.15 * i:
                label(d, (x, 220), '!', 70, RED, FA)
        sub(d, 'sogar ohne eigene Katze', 600, 46)
    else:
        title(d, 'TON RAUS = HARMLOS', 82)
        k = ease_out(min(1, lt / 0.8))
        bars(d, [('mit Miau', 0.95, PINK, 'DRINGEND'), ('ohne', 0.95 - 0.5 * k, CYAN, 'harmloser')],
             x0=340, y0=290, w=500, h=80, gap=170, k=1.0, lw=44)
        sub(d, 'Wie dringend klingt es?', 615, 44)
    return im


def v_outro(lt, b):
    im, d = X.new_card()
    title(d, 'VERHANDLUNGSPROFI', 84)
    cat_purr(d, 260, 400, 0.75, lt)
    d.rounded_rectangle([500, 230, 880, 380], 40, fill=WHITE, outline=INK, width=7)
    d.polygon([(540, 375), (500, 450), (600, 378)], fill=WHITE, outline=INK)
    d.line([(545, 377), (595, 377)], fill=WHITE, width=8)
    label(d, (690, 305), 'FUTTER. JETZT.', 44, INK, FA)
    bowl(d, 690, 560, 0.55, full=lt > 0.6)
    return im


VISUALS = {'teaser': v_teaser, 'old': v_old, 'old2': v_old, 'vienna': v_vienna, 'air': v_vienna,
           'pad': v_pad, 'pad2': v_pad, 'fry': v_fry, 'breath': v_breath, 'cry2': v_learn, 'why': v_why, 'vet': v_why, 'heal': v_why,
           'big': v_big, 'roar': v_big, 'code': v_code, 'cry': v_code, 'people': v_people, 'nocry': v_people,
           'outro': v_outro}
