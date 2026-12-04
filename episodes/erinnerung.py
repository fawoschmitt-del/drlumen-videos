# Folge: Warum erinnerst du dich nicht ans Babyalter?   (deutsches Format, Vorlage für neue Folgen)
import math
import explainer as X
from shapes import *

TITLE = "Warum erinnerst du dich nicht ans Babyalter?"
SLUG = 'erinnerung'
CAPTION = ("Deine Babyerinnerungen sind nicht weg – nur verschlossen 🔒👶 Forscher haben eine mit Licht zurückgeholt. "
           "#wissen #wusstestdu #lernenmittiktok #gehirn #erinnerung #fakten")
SOURCES = [
    'https://news.yale.edu/2025/03/20/why-dont-we-remember-being-baby-new-study-provides-clues',
    'https://www.scientificamerican.com/article/babies-do-make-memories-so-why-cant-we-remember-them-as-adults/',
    'https://www.citystgeorges.ac.uk/news-and-events/news/2018/07/forty-per-cent-of-people-have-a-fictional-first-memory-says-study',
    'https://www.sickkids.ca/en/news/archive/2018/our-earliest-memories-may-be-forgotten-but-not-lost-/',
]
BEATS = [
    ('BIG:DEIN GEHIRN|HAT DEINE|BABYERINNERUNGEN|NICHT GELÖSCHT', 'point', "Dein Gehirn hat deine Babyerinnerungen *nicht* gelöscht."),
    ('teaser',    'point', "Forscher haben so eine verlorene Erinnerung zurückgeholt. Mit einem *Lichtblitz*."),
    ('intro',     'up',    "Ich bin Doktor Lumen. Folg mir, und du kriegst jeden Tag ein neues *Alltagsrätsel*."),
    ('blank',     'shrug', "Erst mal das Problem: Fast niemand erinnert sich an die Zeit vor dem *dritten* Geburtstag."),
    ('sponge',    'point', "Dabei hast du als Baby gelernt wie *verrückt*."),
    ('sponge2',   'down',  "Gesichter, Wörter, Laufen. Dein Gehirn war eine echte *Lernmaschine*."),
    ('yale',      'point', "Speichern Babys überhaupt etwas? Forscher in Yale testeten *sechsundzwanzig* Babys."),
    ('scanner',   'down',  "Die Babys schauten Bilder an, im *Hirnscanner*. Gesichter, Spielzeug, Orte."),
    ('looking',   'point', "Später starrten sie länger auf Bilder, die sie schon kannten. Sie hatten sich *erinnert*!"),
    ('hippo',     'up',    "Je stärker ihr Gedächtniszentrum aufleuchtete, der *Hippocampus*, desto besser klappte es."),
    ('age1',      'point', "Am stärksten bei Babys über einem *Jahr*. Genau wie bei Erwachsenen."),
    ('locked',    'shrug', "Die Erinnerungen entstehen also. Uns fehlt vielleicht nur der *Schlüssel*."),
    ('fake',      'point', "Du glaubst, du erinnerst dich ans Babyalter? Vorsicht. In einer Umfrage mit über *sechstausend* Leuten..."),
    ('fake2',     'down',  "behaupteten fast vier von zehn, sie wüssten noch etwas mit *zwei* Jahren oder früher."),
    ('photo',     'shrug', "Forscher glauben: Die meisten davon sind gebaut aus *Fotos* und Familiengeschichten."),
    ('mice',      'point', "Jetzt zum Licht. In Toronto bekamen *Babymäuse* eine Erinnerung an einen besonderen Ort."),
    ('forgot',    'down',  "Wochen später? Vergessen. Komplett *weg*."),
    ('light',     'up',    "Dann leuchteten Forscher genau auf die Hirnzellen, die sie gespeichert hatten. Und die Erinnerung war *zurück*!"),
    ('outro',     'shrug', "Deine Babyerinnerungen sind also vielleicht noch da. Nur mit *Passwort* geschützt."),
]

BABY = (255, 215, 185); LIGHTB = (120, 200, 255); FRAME = (200, 160, 110)


def baby(d, cx, cy, s=1.0, lt=0.0, mouth='smile'):
    head(d, cx, cy, s, mouth, lt, col=BABY)
    # little curl of hair
    d.arc([cx - 30 * s, cy - 175 * s, cx + 30 * s, cy - 115 * s], 90, 360, fill=INK, width=int(8 * s))
    # rosy cheeks
    for ex in (-90, 90):
        d.ellipse([cx + ex * s - 22 * s, cy + 5 * s, cx + ex * s + 22 * s, cy + 35 * s], fill=(255, 160, 170))


def mouse(d, cx, cy, s=1.0, lt=0.0, glow=False):
    g = (200, 200, 212); pk = (255, 170, 190)
    d.line([(cx + 120 * s, cy + 30 * s), (cx + 200 * s, cy - 20 * s + 10 * s * math.sin(lt * 4)), (cx + 250 * s, cy + 30 * s)],
           fill=pk, width=int(10 * s), joint='curve')
    d.ellipse([cx - 130 * s, cy - 70 * s, cx + 140 * s, cy + 90 * s], fill=g, outline=INK, width=int(7 * s))
    d.ellipse([cx - 210 * s, cy - 80 * s, cx - 60 * s, cy + 40 * s], fill=g, outline=INK, width=int(7 * s))
    for ex in (-170, -95):
        d.ellipse([cx + ex * s - 42 * s, cy - 150 * s, cx + ex * s + 42 * s, cy - 66 * s], fill=pk, outline=INK, width=int(6 * s))
    d.ellipse([cx - 165 * s, cy - 45 * s, cx - 140 * s, cy - 20 * s], fill=INK)
    d.ellipse([cx - 228 * s, cy - 18 * s, cx - 198 * s, cy + 10 * s], fill=pk, outline=INK, width=int(5 * s))
    if glow:
        k = 0.5 + 0.5 * math.sin(lt * 10)
        r = (40 + 14 * k) * s
        d.ellipse([cx - 120 * s - r, cy - 90 * s - r, cx - 120 * s + r, cy - 90 * s + r], fill=YEL, outline=INK, width=int(5 * s))


def lock(d, cx, cy, s=1.0, open_=False):
    d.arc([cx - 70 * s, cy - 150 * s - (40 * s if open_ else 0), cx + 70 * s, cy - 10 * s - (40 * s if open_ else 0)],
          180, 360, fill=GREY, width=int(26 * s))
    d.line([(cx + 57 * s, cy - 80 * s - (40 * s if open_ else 0)), (cx + 57 * s, cy - 20 * s)], fill=GREY, width=int(26 * s))
    if not open_:
        d.line([(cx - 57 * s, cy - 80 * s), (cx - 57 * s, cy - 20 * s)], fill=GREY, width=int(26 * s))
    d.rounded_rectangle([cx - 110 * s, cy - 40 * s, cx + 110 * s, cy + 130 * s], int(24 * s), fill=YEL, outline=INK, width=int(8 * s))
    d.ellipse([cx - 22 * s, cy + 15 * s, cx + 22 * s, cy + 59 * s], fill=INK)
    d.polygon([(cx - 12 * s, cy + 45 * s), (cx + 12 * s, cy + 45 * s), (cx + 8 * s, cy + 95 * s), (cx - 8 * s, cy + 95 * s)], fill=INK)


def picture(d, x0, y0, w, h, kind, col=WHITE):
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], 14, fill=col, outline=INK, width=6)
    cx, cy = x0 + w / 2, y0 + h / 2
    if kind == 'face':
        head(d, cx, cy, min(w, h) / 420, 'smile')
    elif kind == 'ball':
        r = min(w, h) * 0.3
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED, outline=INK, width=6)
        d.arc([cx - r, cy - r * 0.4, cx + r, cy + r * 0.4], 0, 180, fill=WHITE, width=8)
    elif kind == 'house':
        r = min(w, h) * 0.3
        d.rectangle([cx - r, cy - r * 0.1, cx + r, cy + r], fill=ORANGE, outline=INK, width=6)
        d.polygon([(cx - r * 1.25, cy - r * 0.1), (cx, cy - r * 1.1), (cx + r * 1.25, cy - r * 0.1)], fill=RED, outline=INK)
        d.rectangle([cx - r * 0.25, cy + r * 0.4, cx + r * 0.25, cy + r], fill=BROWN)


def person(d, cx, cy, s=1.0, col=CYAN):
    d.ellipse([cx - 32 * s, cy - 110 * s, cx + 32 * s, cy - 46 * s], fill=col, outline=INK, width=int(6 * s))
    d.rounded_rectangle([cx - 46 * s, cy - 40 * s, cx + 46 * s, cy + 70 * s], int(30 * s), fill=col, outline=INK, width=int(6 * s))


# ------------------------------------------------------------------ cards
def v_blank(lt, b):
    im, d = X.new_card()
    title(d, 'VOR 3 JAHREN: LEER', 82)
    d.line([(80, 380), (860, 380)], fill=INK, width=10)
    for i, a in enumerate(('0', '1', '2', '3', '4', '5')):
        x = 110 + i * 145
        d.line([(x, 360), (x, 400)], fill=INK, width=8)
        label(d, (x, 440), a, 54, INK, FA)
    k = ease_out(min(1, lt / 0.6))
    d.rounded_rectangle([95, 230, 95 + (440 - 95) * k + 20, 345], 20, fill=(225, 220, 212), outline=INK, width=6)
    if k > 0.6:
        label(d, (275, 288), '???', 70, DGREY, FA)
    for j, x in enumerate((545, 690, 835)):
        if lt > 0.3 + 0.2 * j:
            d.ellipse([x - 40, 245, x + 40, 325], fill=YEL, outline=INK, width=6)
            label(d, (x, 286), '!', 52, INK, FA)
    label(d, (470, 560), 'ALTER', 60, INK, FA)
    return im


def v_teaser(lt, b):
    im, d = X.new_card()
    title(d, 'EIN LICHTBLITZ', 90)
    on = (lt * 2) % 1 < 0.6
    if on:
        for k in range(12):
            a = k * math.pi / 6 + lt
            d.line([(470 + 120 * math.cos(a), 340 + 120 * math.sin(a)), (470 + 230 * math.cos(a), 340 + 230 * math.sin(a))],
                   fill=YEL, width=16)
    X.brain(d, 470, 350, 0.62, glow=[(-40, -20)] if on else None)
    baby(d, 150, 520, 0.45, lt)
    label(d, (790, 500), 'ERINNERUNG', 54, PINK, FA)
    label(d, (790, 565), 'ZURÜCK?', 54, PINK, FA)
    return im


def v_sponge(lt, b):
    im, d = X.new_card()
    if b['vis'] == 'sponge':
        title(d, 'BABY = LERNEN', 92)
        baby(d, 470, 400, 1.1, lt)
        for k, w in enumerate(('MAMA', 'BALL', 'WAUWAU', 'NEIN!')):
            ph = (lt * 0.5 + k / 4) % 1
            a = k * math.pi / 2 + 0.6
            r = 320 - 160 * ph
            x = 470 + r * math.cos(a) * 1.2; y = 400 + r * math.sin(a) * 0.8
            label(d, (x, y), w, 50, [PINK, BLUE, GRN, RED][k], FA)
    else:
        title(d, 'LERNMASCHINE', 90)
        k = 0.5 + 0.5 * math.sin(lt * 6)
        X.brain(d, 470, 380, 0.95, glow=[(-90, -40), (40, -70), (120, 0), (-20, 40)][:1 + int(lt * 4) % 4])
        sub(d, 'Gesichter  •  Wörter  •  Laufen', 620, 46)
    return im


def v_yale(lt, b):
    im, d = X.new_card()
    title(d, '26 BABYS', 100)
    n = min(26, int(lt * 18) + 1)
    for i in range(n):
        x = 115 + (i % 9) * 89; y = 240 + (i // 9) * 140
        baby(d, x, y, 0.26, lt)
    sub(d, 'Yale University  •  4 Monate bis 2 Jahre', 625, 40)
    return im


def v_scanner(lt, b):
    im, d = X.new_card()
    title(d, 'HIRNSCANNER', 96)
    d.ellipse([240, 170, 700, 630], fill=(225, 225, 235), outline=INK, width=8)
    d.ellipse([350, 280, 590, 520], fill=(60, 65, 90), outline=INK, width=8)
    baby(d, 470, 400, 0.55, lt)
    kinds = ['face', 'ball', 'house']
    picture(d, 740, 280, 160, 160, kinds[int(lt * 1.5) % 3], YEL)
    arrow(d, (735, 360), (610, 380), PINK, 10, 30)
    return im


def v_looking(lt, b):
    im, d = X.new_card()
    title(d, 'SCHON GESEHEN!', 92)
    picture(d, 90, 200, 300, 300, 'ball', YEL)
    picture(d, 550, 200, 300, 300, 'house')
    label(d, (240, 550), 'ALT', 56, PINK, FA); label(d, (700, 550), 'NEU', 56, DGREY, FA)
    # eyes looking to the old picture
    ex = 470 - 30 * min(1, lt / 0.5)
    for dx in (-35, 35):
        d.ellipse([470 + dx - 28, 560, 470 + dx + 28, 640], fill=WHITE, outline=INK, width=5)
        d.ellipse([ex + dx - 12, 585, ex + dx + 12, 615], fill=INK)
    if lt > 0.6:
        check(d, 330, 260, 50, 14)
    return im


def v_hippo(lt, b):
    im, d = X.new_card()
    title(d, 'HIPPOCAMPUS', 100)
    X.brain(d, 470, 340, 0.95)
    k = 0.5 + 0.5 * math.sin(lt * 7)
    # seahorse-ish curl for the hippocampus
    pts = [(415 + 66 * math.cos(a) * (1 - a / 9), 355 + 52 * math.sin(a) * (1 - a / 9)) for a in [i * 0.3 for i in range(22)]]
    d.line(pts, fill=(255, 200 + int(55 * k), 40), width=26, joint='curve')
    d.line(pts, fill=INK, width=4, joint='curve')
    label(d, (470, 640), 'mehr Leuchten = besser erinnert', 42, PINK, FB)
    return im


def v_age1(lt, b):
    im, d = X.new_card()
    title(d, 'ÄLTER ALS 1 JAHR', 86)
    k = ease_out(min(1, lt / 0.8))
    bars(d, [('unter 1', 0.4, CYAN, 'schwächer'), ('über 1', 0.95, PINK, 'STARK')], x0=320, y0=270, w=520, h=80, gap=170, k=k, lw=48)
    sub(d, 'wie bei Erwachsenen', 610, 44)
    return im


def v_locked(lt, b):
    im, d = X.new_card()
    title(d, 'SCHLÜSSEL WEG?', 96)
    lock(d, 330, 360, 1.15)
    # key drifting away
    p = (lt * 0.35) % 1
    kx, ky = 600 + 100 * p, 340 + 60 * math.sin(lt * 3)
    d.ellipse([kx - 50, ky - 50, kx + 50, ky + 50], outline=YEL, width=22)
    d.ellipse([kx - 50, ky - 50, kx + 50, ky + 50], outline=INK, width=5)
    d.line([(kx + 45, ky), (kx + 180, ky)], fill=INK, width=24); d.line([(kx + 45, ky), (kx + 180, ky)], fill=YEL, width=14)
    d.line([(kx + 150, ky), (kx + 150, ky + 40)], fill=INK, width=14)
    sub(d, 'gespeichert... aber schwer zu finden', 615, 46)
    return im


def v_fake(lt, b):
    im, d = X.new_card()
    if b['vis'] == 'fake':
        title(d, '6.641 LEUTE', 100)
        n = min(48, int(lt * 50) + 1)
        for i in range(n):
            person(d, 105 + (i % 12) * 66, 270 + (i // 12) * 88, 0.42, [CYAN, PINK, GRN, YEL][i % 4])
        sub(d, 'Umfrage  •  UK, 2018', 605, 40)
    else:
        title(d, '4 VON 10', 110, PINK, stroke=0)
        for i in range(10):
            x = 110 + i * 80
            col = PINK if i < 4 and lt > 0.15 * i else (205, 205, 215)
            person(d, x, 380, 0.85, col)
        sub(d, '„Ich weiß noch, wie ich zwei war!“', 590, 40)
    return im


def v_photo(lt, b):
    im, d = X.new_card()
    title(d, 'FOTOS + GESCHICHTEN', 90)
    d.rounded_rectangle([110, 190, 470, 560], 10, fill=WHITE, outline=INK, width=8)
    d.rectangle([140, 220, 440, 470], fill=(170, 220, 255))
    baby(d, 290, 360, 0.55, lt)
    label(d, (290, 515), '1 JAHR ALT', 40, INK, FA)
    # speech bubbles = family stories
    for k, txt in enumerate(('„Das hast du', 'geliebt!“')):
        pass
    d.rounded_rectangle([540, 220, 860, 400], 40, fill=YEL, outline=INK, width=7)
    d.polygon([(600, 395), (570, 470), (660, 398)], fill=YEL, outline=INK)
    label(d, (700, 280), 'DAS HAST DU', 50, INK, FA); label(d, (700, 345), 'GELIEBT!', 50, INK, FA)
    if lt > 0.5:
        arrow(d, (700, 480), (700, 580), PINK, 12, 32)
        label(d, (700, 620), '„ERINNERUNG“', 52, PINK, FA)
    return im


def v_mice(lt, b):
    im, d = X.new_card()
    vis = b['vis']
    if vis == 'mice':
        title(d, 'BABYMÄUSE', 100)
        d.rounded_rectangle([520, 220, 860, 520], 24, fill=(200, 240, 210), outline=INK, width=7)
        label(d, (690, 270), 'BESONDERER ORT', 40, INK, FA)
        for k in range(3):
            d.rectangle([560 + k * 100, 330, 620 + k * 100, 390], fill=[YEL, PINK, CYAN][k], outline=INK, width=5)
        mouse(d, 300, 400, 0.9, lt)
        label(d, (300, 580), 'Toronto, 2018', 46, DGREY, FB)
    elif vis == 'forgot':
        title(d, 'VERGESSEN', 100)
        mouse(d, 330, 410, 0.9, lt)
        for j in range(3):
            label(d, (220 + j * 90, 240 - 10 * math.sin(lt * 3 + j)), '?', 80, DGREY, FA)
        d.rounded_rectangle([600, 250, 860, 470], 24, fill=(230, 230, 230), outline=GREY, width=6)
        label(d, (730, 360), 'WEG', 60, GREY, FA)
        label(d, (470, 610), 'Wochen später', 50, INK, FB)
    else:
        title(d, 'LICHT AN!', 104)
        on = lt > 0.4
        if on:
            for k in range(10):
                a = k * math.pi / 5 + lt
                d.line([(280 + 90 * math.cos(a), 330 + 90 * math.sin(a)), (280 + 160 * math.cos(a), 330 + 160 * math.sin(a))],
                       fill=YEL, width=12)
        mouse(d, 340, 430, 0.9, lt, glow=on)
        d.rounded_rectangle([600, 250, 860, 470], 24, fill=(200, 240, 210), outline=INK, width=7)
        if on:
            label(d, (730, 330), 'DEN ORT', 52, INK, FA); label(d, (730, 395), 'KENN ICH!', 46, INK, FA)
            check(d, 730, 560, 50, 14)
    return im


def v_outro(lt, b):
    im, d = X.new_card()
    title(d, 'PASSWORTGESCHÜTZT', 80)
    baby(d, 260, 400, 0.85, lt)
    d.rounded_rectangle([480, 300, 880, 400], 20, fill=WHITE, outline=INK, width=7)
    n = min(8, int(lt * 6))
    label(d, (680, 352), '•' * n + ('|' if (lt * 3) % 1 < 0.5 else ''), 64, INK, FB)
    lock(d, 680, 520, 0.5)
    return im


VISUALS = {'blank': v_blank, 'teaser': v_teaser, 'sponge': v_sponge, 'sponge2': v_sponge, 'yale': v_yale,
           'scanner': v_scanner, 'looking': v_looking, 'hippo': v_hippo, 'age1': v_age1, 'locked': v_locked,
           'fake': v_fake, 'fake2': v_fake, 'photo': v_photo, 'mice': v_mice, 'forgot': v_mice, 'light': v_mice,
           'outro': v_outro}
