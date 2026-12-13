# Folge: Warum schläft dein Fuß ein?
import math
import explainer as X
from shapes import *

TITLE = "Warum schläft dein Fuß ein?"
SLUG = 'fuss'
CAPTION = ("Dein Fuß schläft gar nicht – er hat Funkloch 📵🦶 Und das Kribbeln danach sind Nerven, die feuern, obwohl sie nicht dürfen. "
           "#wissen #wusstestdu #lernenmittiktok #körper #nerven #fakten")
SOURCES = [
    'https://www.kidshealth.org/CHOC/en/parents/foot-asleep.html',
    'https://www.sciencenorway.no/human-body/why-do-hands-arms-and-legs-fall-asleep/2638868',
    'https://www.the-scientist.com/what-causes-the-pins-and-needles-sensation-73518',
    'https://www.msdmanuals.com/home/multimedia/table/when-the-foot-is-asleep',
    'https://www.iflscience.com/health-and-medicine/why-do-our-limbs-sometimes-fall-asleep/',
]
BEATS = [
    ('BIG:DEIN FUSS|SCHLÄFT EIN?|SCHULD IST|EIN KABEL!', 'point', "Dein Fuß schläft ein? Schuld ist ein *Kabel*."),
    ('teaser',   'point', "Und das Kribbeln danach? Nervenzellen, die feuern, obwohl sie gar nicht *dürfen*."),
    ('intro',    'up',    "Ich bin Doktor Lumen. Folg mir, und du kriegst jeden Tag ein neues *Alltagsrätsel*."),
    ('sit',      'shrug', "Du sitzt im Schneidersitz, stehst auf, und dein Fuß fühlt sich an wie *Pudding*."),
    ('myth',     'point', "Die meisten glauben: Das Blut wurde abgeklemmt. Ein Nervenforscher aus Norwegen sagt: größtenteils ein *Mythos*."),
    ('cable',    'down',  "Die echten Schuldigen sind deine *Nerven*. Lange Kabel vom Fuß bis ins Gehirn."),
    ('sciatic',  'point', "Meistens trifft es den *Ischiasnerv* oder seinen Ast am Knie."),
    ('squash',   'down',  "Sitzt du drauf, wird so ein Kabel *gequetscht*. Wie ein Gartenschlauch mit Knick."),
    ('nosignal', 'shrug', "Die Signale kommen nicht mehr durch. Dein Gehirn hört vom Fuß: *nichts*. Er wird taub."),
    ('oxygen',   'point', "Dazu kommt: Auch der Nerv selbst braucht Blut, für *Sauerstoff* und Zucker."),
    ('battery',  'down',  "Kriegt er zu wenig, geht ihm die Energie aus. Die Zelle hört auf zu *feuern*."),
    ('dispute',  'shrug', "Was ist wichtiger, der Druck oder der Sauerstoffmangel? Da *streiten* die Forscher noch."),
    ('release',  'up',    "Jetzt wird's verrückt: Du stehst auf, und alles strömt *zurück*."),
    ('overfire', 'point', "Die Nervenzellen werden plötzlich übererregbar. Sie feuern wild drauflos, ganz ohne *Grund*."),
    ('thick',    'down',  "Vor allem dicke Fasern für leichte Berührung. Dein Gehirn macht daraus *Ameisenkribbeln*."),
    ('seconds',  'point', "Die gute Nachricht: Meist ist nach ein paar *Sekunden* alles wieder normal."),
    ('elbow',    'up',    "Übrigens: Der Musikantenknochen ist gar kein Knochen. Da stößt du direkt auf einen *Nerv*."),
    ('outro',    'shrug', "Dein Fuß schläft also gar nicht. Er hat nur kurz *Funkloch*."),
]

NERVE = (255, 210, 40); NERVE_D = (220, 150, 0); BLOOD = (220, 50, 70); PANT = (70, 110, 200)


def leg(d, x0, y0, s=1.0, col=PANT):
    """side view: thigh going right, knee, shin down, foot pointing right. returns key points"""
    kx, ky = x0 + 300 * s, y0
    ax, ay = kx, y0 + 250 * s
    d.line([(x0, y0), (kx, ky)], fill=INK, width=int(110 * s)); d.line([(x0, y0), (kx, ky)], fill=col, width=int(94 * s))
    d.ellipse([kx - 55 * s, ky - 55 * s, kx + 55 * s, ky + 55 * s], fill=col, outline=INK, width=int(8 * s))
    d.line([(kx, ky), (ax, ay)], fill=INK, width=int(90 * s)); d.line([(kx, ky), (ax, ay)], fill=col, width=int(74 * s))
    foot(d, ax, ay, s)
    return (kx, ky), (ax, ay)


def foot(d, ax, ay, s=1.0, col=SKIN):
    d.rounded_rectangle([ax - 50 * s, ay - 30 * s, ax + 170 * s, ay + 60 * s], int(40 * s), fill=col, outline=INK, width=int(8 * s))
    for k in range(4):
        tx = ax + (150 - k * 28) * s
        d.ellipse([tx - 16 * s, ay - 24 * s, tx + 16 * s, ay + 8 * s], fill=col, outline=INK, width=int(5 * s))


def spark(d, x, y, r, col=YEL):
    d.polygon([(x, y - r), (x + r * 0.3, y - r * 0.3), (x + r, y), (x + r * 0.3, y + r * 0.3), (x, y + r),
               (x - r * 0.3, y + r * 0.3), (x - r, y), (x - r * 0.3, y - r * 0.3)], fill=col, outline=INK)


def nerve_line(d, pts, w=22, pulse=None):
    d.line(pts, fill=INK, width=w + 10, joint='curve')
    d.line(pts, fill=NERVE, width=w, joint='curve')
    if pulse is not None:
        n = len(pts) - 1
        p = pulse * n; i = min(n - 1, int(p)); f = p - i
        x = pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f; y = pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f
        d.ellipse([x - 22, y - 22, x + 22, y + 22], fill=WHITE, outline=INK, width=5)


def ants(d, x0, y0, x1, y1, lt, n=14, seed=3):
    import random
    rr = random.Random(seed)
    for k in range(n):
        bx = rr.uniform(x0, x1); by = rr.uniform(y0, y1); ph = rr.uniform(0, 6)
        x = bx + 14 * math.sin(lt * 9 + ph); y = by + 10 * math.cos(lt * 11 + ph)
        for j in range(3):
            d.ellipse([x - 9 + j * 14, y - 7, x + 5 + j * 14, y + 7], fill=INK)


# ------------------------------------------------------------------ cards
def v_teaser(lt, b):
    im, d = X.new_card()
    title(d, 'KRIBBEL-ALARM!', 92)
    foot(d, 300, 380, 1.9)
    import random
    rr = random.Random(int(lt * 8))
    for k in range(9):
        spark(d, rr.uniform(230, 640), rr.uniform(250, 520), rr.uniform(18, 34), [YEL, PINK, CYAN][k % 3])
    sub(d, 'Nerven feuern ohne Erlaubnis', 615, 46)
    return im


def v_sit(lt, b):
    im, d = X.new_card()
    title(d, 'WIE PUDDING', 96)
    # wobbling foot
    wob = 8 * math.sin(lt * 10)
    d.ellipse([200, 470, 740, 560], fill=(235, 225, 210))
    foot(d, 330 + wob, 400 + abs(wob), 1.9)
    for k in range(3):
        y = 300 + k * 26
        d.arc([380 + k * 10, y - 20, 560 - k * 10, y + 20], 200 + 10 * math.sin(lt * 6 + k), 340, fill=DGREY, width=6)
    label(d, (720, 250), 'Z', 80, DGREY, FA); label(d, (790, 200), 'z', 60, DGREY, FA)
    sub(d, 'taub  •  schwer  •  wackelig', 625, 46)
    return im


def v_myth(lt, b):
    im, d = X.new_card()
    title(d, 'BLUT ABGEKLEMMT?', 86)
    # blood drop
    cx, cy = 290, 380
    d.polygon([(cx, cy - 160), (cx + 95, cy + 10), (cx - 95, cy + 10)], fill=BLOOD)
    d.ellipse([cx - 100, cy - 60, cx + 100, cy + 140], fill=BLOOD, outline=INK, width=8)
    d.line([(cx, cy - 160), (cx + 95, cy + 5)], fill=INK, width=8); d.line([(cx, cy - 160), (cx - 95, cy + 5)], fill=INK, width=8)
    if lt > 0.5:
        badge(d, 650, 380, 'MYTHOS!', 72, PINK, lt)
        label(d, (650, 480), 'größtenteils', 44, INK, FB)
    if lt > 0.8:
        cross(d, cx, cy, 110, 20)
    sub(d, 'Nervenforscher, Uni NTNU, Norwegen', 615, 40)
    return im


def v_cable(lt, b):
    im, d = X.new_card()
    title(d, 'NERVEN = KABEL', 92)
    X.brain(d, 170, 260, 0.42)
    pts = [(250, 300), (420, 330), (520, 420), (640, 470), (760, 520)]
    nerve_line(d, pts, 20, pulse=(lt * 0.8) % 1)
    foot(d, 740, 520, 0.8)
    label(d, (200, 470), 'GEHIRN', 46, PINK, FA); label(d, (790, 620), 'FUSS', 46, PINK, FA)
    return im


def v_sciatic(lt, b):
    im, d = X.new_card()
    title(d, 'ISCHIASNERV', 96)
    (kx, ky), (ax, ay) = leg(d, 120, 290, 1.0)
    pts = [(130, 290), (kx - 20, 290), (kx + 20, ky + 60), (kx + 10, ay - 30)]
    k = 0.6 + 0.4 * math.sin(lt * 6)
    d.line(pts, fill=INK, width=24, joint='curve'); d.line(pts, fill=(255, int(170 + 70 * k), 30), width=14, joint='curve')
    arrow(d, (620, 260), (kx + 50, ky + 30), PINK, 10, 30)
    label(d, (720, 230), 'Ast am Knie', 46, PINK, FB)
    return im


def v_squash(lt, b):
    im, d = X.new_card()
    title(d, 'GEQUETSCHT!', 96)
    k = ease_out(min(1, lt / 0.6))
    # hose with kink
    mid = 470; pinch = 40 * (1 - k) + 6 * k
    d.line([(80, 360), (mid - 70, 360)], fill=INK, width=60); d.line([(80, 360), (mid - 70, 360)], fill=GRN, width=46)
    d.line([(mid + 70, 360), (860, 360)], fill=INK, width=60); d.line([(mid + 70, 360), (860, 360)], fill=GRN, width=46)
    d.polygon([(mid - 70, 330), (mid, 360 - pinch / 2), (mid + 70, 330), (mid + 70, 390), (mid, 360 + pinch / 2), (mid - 70, 390)],
              fill=GRN, outline=INK)
    # weight pressing
    d.rounded_rectangle([mid - 110, 140 + 140 * k - 140, mid + 110, 330 - 22 + 0 * k], 20, fill=DGREY, outline=INK, width=7)
    label(d, (mid, 250), 'DRUCK', 48, WHITE, FA)
    # water drops only on the left
    for j in range(4):
        x = 120 + ((lt * 200 + j * 70) % 260)
        d.ellipse([x - 10, 350, x + 10, 370], fill=CYAN)
    label(d, (720, 460), 'kommt nix an', 44, INK, FB)
    sub(d, 'wie ein Gartenschlauch mit Knick', 620, 44)
    return im


def v_nosignal(lt, b):
    im, d = X.new_card()
    title(d, 'FUNKSTILLE', 96)
    X.brain(d, 260, 360, 0.6)
    foot(d, 610, 400, 1.1)
    for j in range(3):
        x = 430 + j * 50
        label(d, (x, 300 - 8 * math.sin(lt * 4 + j)), '?', 70, DGREY, FA)
    d.line([(400, 380), (560, 380)], fill=GREY, width=10)
    cross(d, 480, 380, 40, 14)
    label(d, (470, 560), 'Gehirn: „Hallo, Fuß?“', 46, PINK, FB)
    return im


def v_oxygen(lt, b):
    im, d = X.new_card()
    title(d, 'NERV BRAUCHT BLUT', 84)
    nerve_line(d, [(90, 340), (850, 340)], 40)
    d.line([(90, 420), (850, 420)], fill=INK, width=34); d.line([(90, 420), (850, 420)], fill=BLOOD, width=22)
    for j in range(6):
        x = 100 + ((lt * 180 + j * 130) % 740)
        d.ellipse([x - 22, 398, x + 22, 442], fill=(255, 120, 130), outline=INK, width=4)
        d.line([(x, 410), (x, 370)], fill=(255, 120, 130), width=4)
    badge(d, 280, 540, 'O₂', 60, CYAN, lt, padx=40, h=95)
    badge(d, 640, 540, 'ZUCKER', 56, YEL, lt + 1, padx=40, h=95)
    return im


def v_battery(lt, b):
    im, d = X.new_card()
    title(d, 'AKKU LEER', 100)
    frac = max(0.05, 1 - lt / 1.6)
    x0, y0, w, h = 230, 240, 420, 220
    d.rounded_rectangle([x0, y0, x0 + w, y0 + h], 30, fill=WHITE, outline=INK, width=10)
    d.rounded_rectangle([x0 + w, y0 + 70, x0 + w + 50, y0 + h - 70], 10, fill=INK)
    col = GRN if frac > 0.5 else (YEL if frac > 0.25 else RED)
    d.rounded_rectangle([x0 + 18, y0 + 18, x0 + 18 + (w - 36) * frac, y0 + h - 18], 18, fill=col)
    label(d, (470, 560), f'{int(frac * 100)} %', 70, INK, FA)
    return im


def v_dispute(lt, b):
    im, d = X.new_card()
    title(d, 'FORSCHER STREITEN', 82)
    badge(d, 215, 320, 'DRUCK?', 58, PINK, lt, padx=35)
    badge(d, 665, 320, 'O₂-MANGEL?', 52, CYAN, lt + 1.5, padx=30)
    label(d, (455, 320), 'vs', 60, DGREY, FA)
    for k, x in enumerate((215, 665)):
        d.ellipse([x - 40, 430, x + 40, 510], fill=[PINK, CYAN][k], outline=INK, width=6)
        d.rounded_rectangle([x - 55, 515, x + 55, 620], 30, fill=[PINK, CYAN][k], outline=INK, width=6)
    
    return im


def v_release(lt, b):
    im, d = X.new_card()
    title(d, 'DRUCK WEG!', 100)
    (kx, ky), (ax, ay) = leg(d, 140, 280, 0.95)
    for j in range(5):
        p = (lt * 1.2 + j / 5) % 1
        x = 160 + (kx - 160) * min(1, p * 1.5); y = 280 + (ay - 280) * max(0, p * 1.5 - 1) * 2
        d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=BLOOD, outline=INK, width=4)
    arrow(d, (720, 470), (720, 270), GRN, 16, 40)
    label(d, (780, 560), 'AUFSTEHEN', 44, INK, FA)
    return im


def v_overfire(lt, b):
    im, d = X.new_card()
    title(d, 'FEUER FREI!', 100)
    pts = [(90, 360), (300, 330), (520, 390), (850, 350)]
    nerve_line(d, pts, 30)
    import random
    rr = random.Random(int(lt * 10))
    for k in range(10):
        x = rr.uniform(110, 830); y = 355 + rr.uniform(-40, 40)
        spark(d, x, y - 70 * rr.random(), rr.uniform(22, 40), [YEL, PINK, CYAN, WHITE][k % 4])
    sub(d, 'übererregt  •  feuert ohne Grund', 600, 44)
    return im


def v_thick(lt, b):
    im, d = X.new_card()
    title(d, 'AMEISENKRIBBELN', 86)
    foot(d, 270, 360, 1.9)
    ants(d, 200, 320, 600, 430, lt, 12)
    label(d, (470, 560), 'dicke Fasern für leichte Berührung', 40, PINK, FB)
    return im


def v_seconds(lt, b):
    im, d = X.new_card()
    title(d, 'PAAR SEKUNDEN', 94)
    X.stopwatch(d, 300, 380, 170, min(1, lt / 2.0))
    if lt > 1.0:
        check(d, 680, 380, 90, 22)
        label(d, (680, 520), 'ALLES OK', 52, GRN, FA)
    return im


def v_elbow(lt, b):
    im, d = X.new_card()
    title(d, 'MUSIKANTENKNOCHEN', 76)
    # arm bent at elbow
    ex, ey = 470, 430
    d.line([(150, 300), (ex, ey)], fill=INK, width=96); d.line([(150, 300), (ex, ey)], fill=SKIN, width=80)
    d.line([(ex, ey), (760, 260)], fill=INK, width=86); d.line([(ex, ey), (760, 260)], fill=SKIN, width=70)
    d.ellipse([ex - 50, ey - 50, ex + 50, ey + 50], fill=SKIN, outline=INK, width=8)
    nerve_line(d, [(170, 320), (ex - 10, ey + 20), (740, 280)], 10)
    k = 0.5 + 0.5 * math.sin(lt * 12)
    spark(d, ex, ey + 30, 40 + 15 * k, YEL)
    label(d, (470, 590), 'kein Knochen – ein NERV!', 50, PINK, FB)
    return im


def v_outro(lt, b):
    im, d = X.new_card()
    title(d, 'FUNKLOCH', 104)
    foot(d, 160, 420, 1.6)
    # phone with no bars
    px, py = 700, 360
    d.rounded_rectangle([px - 100, py - 190, px + 100, py + 190], 30, fill=INK)
    d.rounded_rectangle([px - 82, py - 160, px + 82, py + 160], 16, fill=WHITE)
    for j in range(4):
        h = 30 + j * 25
        on = j == 0 and (lt * 2) % 1 < 0.5
        d.rectangle([px - 60 + j * 34, py + 40 - h, px - 36 + j * 34, py + 40], fill=INK if on else (215, 215, 225))
    label(d, (px, py + 100), 'KEIN NETZ', 30, RED, FA)
    return im


VISUALS = {'teaser': v_teaser, 'sit': v_sit, 'myth': v_myth, 'cable': v_cable, 'sciatic': v_sciatic, 'squash': v_squash,
           'nosignal': v_nosignal, 'oxygen': v_oxygen, 'battery': v_battery, 'dispute': v_dispute, 'release': v_release,
           'overfire': v_overfire, 'thick': v_thick, 'seconds': v_seconds, 'elbow': v_elbow, 'outro': v_outro}
