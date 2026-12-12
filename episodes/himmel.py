# Folge: Warum ist der Himmel blau – und der Sonnenuntergang rot?
import math
import explainer as X
from shapes import *

TITLE = "Warum ist der Himmel blau und der Sonnenuntergang rot?"
SLUG = 'himmel'
CAPTION = ("Eigentlich müsste der Himmel violett sein 💜 Und auf dem Mars sind Sonnenuntergänge blau. "
           "#wissen #wusstestdu #lernenmittiktok #himmel #physik #fakten")
SOURCES = [
    'https://spaceplace.nasa.gov/blue-sky/',
    'https://www.weather.gov/fgz/SkyBlue',
    'https://wtamu.edu/~cbaird/sq/2013/03/28/why-is-the-sky-blue/',
    'https://www.rmg.co.uk/stories/topics/why-sky-blue',
    'https://svs.gsfc.nasa.gov/11875',
]
BEATS = [
    ('BIG:DEIN HIMMEL|MÜSSTE EIGENTLICH|VIOLETT SEIN', 'point', "Dein Himmel müsste eigentlich *violett* sein."),
    ('teaser',   'point', "Und auf dem Mars sind Sonnenuntergänge *blau*."),
    ('intro',    'up',    "Ich bin Doktor Lumen. Folg mir, und du kriegst jeden Tag ein neues *Alltagsrätsel*."),
    ('white',    'shrug', "Fang beim Sonnenlicht an. Es sieht weiß aus, steckt aber voller *Farben*."),
    ('waves',    'point', "Jede Farbe ist eine Lichtwelle. Rot hat lange Wellen, Blau und Violett ganz *kurze*."),
    ('air',      'down',  "Dann trifft das Licht auf winzige *Luftteilchen*. Rund fünftausendmal kleiner als eine Lichtwelle."),
    ('scatter',  'point', "Diese Teilchen schubsen kurze Wellen viel stärker herum. Das nennt man *Streuung*."),
    ('sixteen',  'up',    "Jetzt wird's verrückt: Doppelte Frequenz heißt *sechzehnmal* so viel Streulicht."),
    ('skyblue',  'point', "Das gestreute Blau fliegt kreuz und quer. Darum leuchtet der ganze Himmel *blau*."),
    ('violet',   'shrug', "Aber Violett wird sogar noch stärker gestreut. Warum ist der Himmel dann nicht *lila*?"),
    ('sunviolet', 'point', "Erstens: Die Sonne schickt uns mehr Blau als *Violett*."),
    ('eyes',     'down',  "Zweitens: Deine Augen sehen Blau viel besser als Violett. Sie sind darauf *geeicht*."),
    ('high',     'up',    "Ganz weit oben wird der Himmel übrigens dunkelblau. Manchmal fast *violett*."),
    ('sunset',   'point', "Und abends? Da kommt das Licht ganz schräg und muss durch viel mehr *Luft*."),
    ('sunset2',  'down',  "Unterwegs wird fast das ganze Blau weggestreut. Übrig bleiben Gelb, Orange und *Rot*."),
    ('volcano',  'point', "Nach großen Vulkanausbrüchen gibt's sogar die *spektakulärsten* Sonnenuntergänge. Staub streut mit."),
    ('mars',     'shrug', "Und der Mars? Dort ist der Himmel tagsüber eher *karamellfarben*."),
    ('mars2',    'point', "Der feine Marsstaub lässt blaues Licht aber besser durch. Darum glüht die Sonne abends *blau*."),
    ('rover',    'up',    "Ein Marsroboter der NASA hat genau das im April zweitausendfünfzehn *fotografiert*."),
    ('outro',    'shrug', "Dein Himmel ist also nur blau, weil deine Augen beim Violett ein bisschen *schummeln*."),
]

SKY = (110, 180, 255); SKY_D = (40, 70, 160); VIOL = (150, 90, 220); SUN = (255, 215, 60)
SPEC = [(220, 50, 60), (255, 140, 40), (255, 220, 50), (70, 190, 90), (60, 120, 230), (150, 90, 220)]
MARS = (215, 120, 70); MARS_D = (170, 85, 50); CARAMEL = (225, 175, 120); GROUND = (110, 170, 90)


def sun(d, cx, cy, r, lt=0.0, col=SUN, rays=True):
    if rays:
        for k in range(12):
            a = k * math.pi / 6 + lt * 0.6
            d.line([(cx + (r + 14) * math.cos(a), cy + (r + 14) * math.sin(a)),
                    (cx + (r + 48) * math.cos(a), cy + (r + 48) * math.sin(a))], fill=col, width=12)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col, outline=INK, width=7)


def wave(d, x0, x1, y, lam, amp, col, ph=0.0, w=9):
    pts = []
    n = int((x1 - x0) / 4)
    for i in range(n + 1):
        x = x0 + i * (x1 - x0) / n
        pts.append((x, y + amp * math.sin(2 * math.pi * (x - x0) / lam - ph)))
    d.line(pts, fill=col, width=w, joint='curve')


def eye(d, cx, cy, s=1.0, iris=BLUE, lt=0.0):
    d.ellipse([cx - 120 * s, cy - 70 * s, cx + 120 * s, cy + 70 * s], fill=WHITE, outline=INK, width=int(7 * s))
    d.ellipse([cx - 55 * s, cy - 55 * s, cx + 55 * s, cy + 55 * s], fill=iris, outline=INK, width=int(5 * s))
    d.ellipse([cx - 24 * s, cy - 24 * s, cx + 24 * s, cy + 24 * s], fill=INK)
    d.ellipse([cx + 6 * s, cy - 26 * s, cx + 22 * s, cy - 10 * s], fill=WHITE)


def molecule(d, cx, cy, r=18, col=(235, 235, 245)):
    d.ellipse([cx - r - 10, cy - r, cx - 10 + r, cy + r], fill=col, outline=INK, width=4)
    d.ellipse([cx + 10 - r, cy - r, cx + 10 + r, cy + r], fill=col, outline=INK, width=4)


def ground_scene(d, sky, ground=GROUND, horizon=520):
    d.rounded_rectangle([30, 170, CW - 40, CH - 44], 28, fill=sky, outline=INK, width=6)
    d.rectangle([33, horizon, CW - 43, CH - 47], fill=ground)
    d.line([(33, horizon), (CW - 43, horizon)], fill=INK, width=6)


# ------------------------------------------------------------------ cards
def v_teaser(lt, b):
    im, d = X.new_card()
    title(d, 'BLAUER SONNENUNTERGANG', 66)
    ground_scene(d, CARAMEL, MARS, 500)
    y = 420 + 40 * min(1, lt / 2)
    for r, a in ((120, (150, 200, 255)), (80, (120, 175, 250))):
        d.ellipse([470 - r, y - r, 470 + r, y + r], fill=a)
    d.ellipse([470 - 42, y - 42, 470 + 42, y + 42], fill=(235, 245, 255), outline=INK, width=5)
    d.rectangle([33, 500, CW - 43, CH - 47], fill=MARS)
    d.line([(33, 500), (CW - 43, 500)], fill=INK, width=6)
    for (x, h) in ((120, 40), (260, 25), (700, 50), (820, 30)):
        d.polygon([(x - 60, 503), (x, 503 - h), (x + 60, 503)], fill=MARS_D)
    label(d, (470, 585), 'AUF DEM MARS', 52, WHITE, FA, stroke=4)
    return im


def v_white(lt, b):
    im, d = X.new_card()
    title(d, 'WEISS = ALLE FARBEN', 80)
    sun(d, 170, 370, 85, lt)
    k = ease_out(min(1, lt / 0.7))
    # prism
    d.polygon([(450, 250), (360, 480), (540, 480)], fill=(225, 240, 255), outline=INK)
    d.line([(450, 250), (360, 480), (540, 480), (450, 250)], fill=INK, width=7)
    d.line([(270, 370), (405, 370)], fill=WHITE, width=16)
    d.line([(270, 370), (405, 370)], fill=INK, width=3)
    for i, c in enumerate(SPEC):
        y1 = 260 + i * 50
        d.line([(495, 370), (495 + (370 * k), 370 + (y1 - 370) * k)], fill=c, width=22)
    sub(d, 'Rot  Orange  Gelb  Grün  Blau  Violett', 610, 40)
    return im


def v_waves(lt, b):
    im, d = X.new_card()
    title(d, 'LANG UND KURZ', 92)
    label(d, (150, 270), 'ROT', 54, SPEC[0], FA)
    wave(d, 250, 880, 270, 260, 55, SPEC[0], lt * 4)
    label(d, (150, 420), 'BLAU', 54, SPEC[4], FA)
    wave(d, 250, 880, 420, 120, 45, SPEC[4], lt * 8)
    label(d, (150, 560), 'VIOLETT', 46, VIOL, FA)
    wave(d, 280, 880, 560, 95, 40, VIOL, lt * 9)
    return im


def v_air(lt, b):
    im, d = X.new_card()
    title(d, 'WINZIGE LUFTTEILCHEN', 76)
    wave(d, 60, 880, 380, 600, 150, SPEC[4], lt * 3, w=14)
    label(d, (730, 600), 'eine Lichtwelle', 40, SPEC[4], FB)
    x = 470 + 6 * math.sin(lt * 9)
    d.ellipse([x - 9, 371, x + 9, 389], fill=INK)
    arrow(d, (620, 230), (x + 14, 368), PINK, 9, 26)
    label(d, (700, 205), 'LUFTTEILCHEN', 40, PINK, FA)
    label(d, (300, 560), '5000 x kleiner', 54, INK, FA)
    return im


def v_scatter(lt, b):
    im, d = X.new_card()
    title(d, 'STREUUNG', 104)
    # incoming red passes, blue bounces off a molecule
    wave(d, 50, 880, 260, 200, 30, SPEC[0], lt * 4, w=8)
    arrow(d, (860, 260), (900, 260), SPEC[0], 8, 26)
    wave(d, 50, 400, 450, 80, 22, SPEC[4], lt * 8, w=8)
    molecule(d, 470, 450, 34)
    for j, ang in enumerate((-1.2, -0.6, 0.0, 0.6, 1.2, 2.2, -2.2)):
        r0, r1 = 70, 70 + 170 * ease_out(min(1, lt / 0.8))
        d.line([(470 + r0 * math.cos(ang), 450 + r0 * math.sin(ang)), (470 + r1 * math.cos(ang), 450 + r1 * math.sin(ang) * 0.6)],
               fill=SPEC[4], width=10)
    label(d, (470, 628), 'Rot fliegt fast ungestört weiter', 38, SPEC[0], FB)
    return im


def v_sixteen(lt, b):
    im, d = X.new_card()
    title(d, '2 x FREQUENZ = 16 x', 82)
    n = min(16, int(lt * 14) + 1)
    d.rounded_rectangle([80, 200, 300, 560], 24, fill=WHITE, outline=INK, width=6)
    molecule(d, 190, 330, 30)
    d.line([(190, 400), (190, 470)], fill=SPEC[0], width=14)
    label(d, (190, 520), '1 x', 56, SPEC[0], FA)
    d.rounded_rectangle([340, 200, 870, 560], 24, fill=WHITE, outline=INK, width=6)
    for i in range(n):
        x = 390 + (i % 8) * 62; y = 270 + (i // 8) * 110
        d.line([(x, y - 35), (x, y + 35)], fill=SPEC[4], width=14)
    label(d, (605, 520), '16 x', 56, SPEC[4], FA)
    sub(d, 'gestreutes Licht', 620, 42)
    return im


def v_skyblue(lt, b):
    im, d = X.new_card()
    title(d, 'BLAU ÜBERALL', 96)
    k = ease_out(min(1, lt / 0.8))
    sky = tuple(int(235 + (SKY[i] - 235) * k) for i in range(3))
    ground_scene(d, sky)
    sun(d, 760, 270, 50, lt)
    import random
    rnd = random.Random(3)
    for i in range(14):
        x, y = rnd.randint(80, 860), rnd.randint(210, 480)
        a = rnd.uniform(0, 6.28) + lt
        d.line([(x, y), (x + 34 * math.cos(a), y + 34 * math.sin(a))], fill=SPEC[4], width=8)
    head(d, 300, 520, 0.42, 'o', lt)
    return im


def v_violet(lt, b):
    im, d = X.new_card()
    title(d, 'WARUM NICHT LILA?', 88)
    d.rounded_rectangle([90, 200, 430, 540], 30, fill=VIOL, outline=INK, width=7)
    label(d, (260, 590), 'müsste so sein', 40, DGREY, FB)
    d.rounded_rectangle([510, 200, 850, 540], 30, fill=SKY, outline=INK, width=7)
    label(d, (680, 590), 'ist aber so', 40, DGREY, FB)
    label(d, (470, 370), '?', 130, PINK, FA, stroke=6, sfill=INK)
    return im


def v_sunviolet(lt, b):
    im, d = X.new_card()
    title(d, '1. SONNENLICHT', 92)
    sun(d, 150, 380, 75, lt)
    k = ease_out(min(1, lt / 0.7))
    bars(d, [('Blau', 0.95, SPEC[4], 'mehr'), ('Violett', 0.55, VIOL, 'weniger')], x0=420, y0=270, w=420, h=80, gap=170, k=k, lw=46)
    return im


def v_eyes(lt, b):
    im, d = X.new_card()
    title(d, '2. DEINE AUGEN', 92)
    eye(d, 470, 330, 1.3, BLUE, lt)
    k = ease_out(min(1, lt / 0.7))
    d.rounded_rectangle([120, 470, 120 + 330 * k + 20, 530], 16, fill=SPEC[4], outline=INK, width=5)
    label(d, (120, 450), 'Blau', 38, SPEC[4], FB, anchor='ls')
    d.rounded_rectangle([520, 470, 520 + 110 * k + 20, 530], 16, fill=VIOL, outline=INK, width=5)
    label(d, (520, 450), 'Violett', 38, VIOL, FB, anchor='ls')
    sub(d, 'wie gut du es siehst', 610, 40)
    return im


def v_high(lt, b):
    im, d = X.new_card()
    title(d, 'GANZ WEIT OBEN', 92)
    # gradient sky dark top -> light bottom
    for i in range(0, 330, 6):
        f = i / 330
        c = tuple(int(SKY_D[j] * (1 - f) + SKY[j] * f) for j in range(3))
        d.rectangle([33, 175 + i, CW - 43, 181 + i], fill=c)
    d.rounded_rectangle([30, 170, CW - 40, CH - 44], 28, outline=INK, width=6)
    d.polygon([(33, CH - 47), (250, 380), (380, 470), (520, 340), (CW - 43, CH - 47)], fill=(235, 240, 250), outline=INK)
    d.line([(33, CH - 47), (250, 380), (380, 470), (520, 340), (CW - 43, CH - 47)], fill=INK, width=6)
    # plane
    px = 80 + (lt * 90) % 320
    d.polygon([(px, 250), (px + 110, 240), (px + 130, 250), (px + 110, 260)], fill=WHITE, outline=INK)
    d.polygon([(px + 50, 248), (px + 80, 210), (px + 90, 248)], fill=WHITE, outline=INK)
    label(d, (720, 225), 'fast violett', 42, (230, 220, 255), FB)
    return im


def v_sunset(lt, b):
    im, d = X.new_card()
    vis = b['vis']
    if vis == 'sunset':
        title(d, 'MITTAGS vs. ABENDS', 82)
        from PIL import Image, ImageDraw
        bw, bh = CW - 70, CH - 214
        box = Image.new('RGBA', (bw, bh), (40, 50, 110, 255))
        e = ImageDraw.Draw(box)
        cx, cy, R = bw / 2, 1150, 900
        e.ellipse([cx - R - 110, cy - R - 110, cx + R + 110, cy + R + 110], fill=(150, 200, 255), outline=INK, width=5)
        e.ellipse([cx - R, cy - R, cx + R, cy + R], fill=GROUND, outline=INK, width=6)
        ox, oy = cx, cy - R
        e.ellipse([ox - 16, oy - 34, ox + 16, oy - 2], fill=PINK, outline=INK, width=4)
        k = ease_out(min(1, lt / 0.7))
        e.line([(ox, oy - 110 - 60), (ox, oy - 40)], fill=SUN, width=14)
        sun(e, ox, 40, 26, lt, SUN, rays=False)
        label(e, (ox + 100, oy - 150), 'kurz', 44, WHITE, FA)
        x0 = ox - (ox - 30) * k
        e.line([(x0, oy - 75), (ox - 20, oy - 20)], fill=ORANGE, width=14)
        sun(e, 30, oy - 78, 26, lt, ORANGE, rays=False)
        label(e, (200, oy - 150), 'LANG!', 54, RED, FA)
        m = Image.new('L', (bw, bh), 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, bw - 1, bh - 1], 28, fill=255)
        im.paste(box, (30, 170), m)
        d.rounded_rectangle([30, 170, 30 + bw, 170 + bh], 28, outline=INK, width=6)
    else:
        title(d, 'BLAU WEGGESTREUT', 86)
        k = ease_out(min(1, lt / 0.8))
        sky = (int(110 + 145 * k), int(180 - 40 * k), int(255 - 175 * k))
        ground_scene(d, sky, (60, 70, 90), 500)
        sun(d, 470, 500, 85, 0, (255, 120 + int(60 * (1 - k)), 50), rays=False)
        d.rectangle([33, 503, CW - 43, CH - 47], fill=(60, 70, 90))
        d.line([(33, 503), (CW - 43, 503)], fill=INK, width=6)
        for i, c in enumerate((SPEC[2], SPEC[1], SPEC[0])):
            label(d, (220 + i * 250, 590), ['GELB', 'ORANGE', 'ROT'][i], 50, c, FA)
    return im


def v_volcano(lt, b):
    im, d = X.new_card()
    title(d, 'VULKANSTAUB', 96)
    ground_scene(d, (255, 150, 90), (90, 80, 80), 520)
    sun(d, 720, 470, 60, 0, (255, 90, 60), rays=False)
    d.rectangle([33, 523, CW - 43, CH - 47], fill=(90, 80, 80))
    d.polygon([(120, 523), (280, 300), (330, 300), (480, 523)], fill=(110, 90, 80), outline=INK)
    d.line([(120, 523), (280, 300), (330, 300), (480, 523)], fill=INK, width=6)
    for i in range(8):
        ph = (lt * 0.5 + i / 8) % 1
        x = 305 + 220 * ph * math.cos(i * 0.9); y = 290 - 100 * ph
        r = 18 + 30 * ph
        d.ellipse([x - r, y - r, x + r, y + r], fill=(120, 110, 110))
    return im


def v_mars(lt, b):
    im, d = X.new_card()
    vis = b['vis']
    if vis == 'mars':
        title(d, 'MARS: KARAMELL', 92)
        ground_scene(d, CARAMEL, MARS, 500)
        sun(d, 680, 290, 45, lt, (255, 245, 220))
        for (x, h) in ((140, 60), (330, 30), (760, 45)):
            d.polygon([(x - 80, 503), (x, 503 - h), (x + 80, 503)], fill=MARS_D)
        sub(d, 'tagsüber', 610, 44, WHITE)
    elif vis == 'mars2':
        title(d, 'STAUB LÄSST BLAU DURCH', 70)
        ground_scene(d, (150, 110, 95), MARS, 500)
        for r, c in ((130, (140, 175, 220)), (90, (160, 200, 245))):
            d.ellipse([470 - r, 470 - r, 470 + r, 470 + r], fill=c)
        d.ellipse([430, 430, 510, 510], fill=(235, 245, 255), outline=INK, width=5)
        d.rectangle([33, 503, CW - 43, CH - 47], fill=MARS)
        d.line([(33, 503), (CW - 43, 503)], fill=INK, width=6)
        import random
        rnd = random.Random(5)
        for i in range(30):
            x = (rnd.randint(40, 890) + lt * 40) % 860 + 40; y = rnd.randint(190, 490)
            d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=MARS_D)
    else:
        title(d, 'FOTO: APRIL 2015', 86)
        ground_scene(d, (150, 110, 95), MARS, 470)
        d.ellipse([620, 380, 680, 440], fill=(200, 225, 255))
        # rover
        x = 300
        d.rectangle([x - 140, 400, x + 140, 470], fill=(235, 235, 240), outline=INK, width=6)
        for wx in (-110, -10, 90):
            d.ellipse([x + wx - 30, 470, x + wx + 30, 530], fill=DGREY, outline=INK, width=5)
        d.line([(x + 80, 400), (x + 80, 300)], fill=INK, width=12)
        d.rectangle([x + 50, 270, x + 130, 310], fill=WHITE, outline=INK, width=6)
        d.ellipse([x + 105, 280, x + 125, 300], fill=INK)
        if (lt * 2) % 1 < 0.25:
            d.polygon([(x + 128, 290), (600, 380), (600, 440)], fill=(255, 255, 200))
        label(d, (470, 600), 'NASA-Marsroboter', 42, WHITE, FB)
    return im


def v_outro(lt, b):
    im, d = X.new_card()
    title(d, 'AUGEN SCHUMMELN', 90)
    eye(d, 330, 380, 1.1, BLUE, lt)
    # wink: second eye closed
    d.arc([530, 330, 770, 430], 0, 180, fill=INK, width=12)
    d.rounded_rectangle([200, 530, 740, 610], 20, fill=VIOL, outline=INK, width=5)
    label(d, (470, 570), 'VIOLETT → BLAU', 50, WHITE, FA)
    return im


VISUALS = {'teaser': v_teaser, 'white': v_white, 'waves': v_waves, 'air': v_air, 'scatter': v_scatter,
           'sixteen': v_sixteen, 'skyblue': v_skyblue, 'violet': v_violet, 'sunviolet': v_sunviolet, 'eyes': v_eyes,
           'high': v_high, 'sunset': v_sunset, 'sunset2': v_sunset, 'volcano': v_volcano,
           'mars': v_mars, 'mars2': v_mars, 'rover': v_mars, 'outro': v_outro}
