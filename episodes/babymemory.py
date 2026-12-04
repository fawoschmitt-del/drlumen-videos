# Episode: Why can't you remember being a baby?   (fast format, see tickle.py)
import math
import explainer as X
from shapes import *

TITLE = "Why can't you remember being a baby?"
SLUG = 'babymemory'
CAPTION = ("Your baby memories might not be gone, just locked 🔒👶 Scientists brought one back with light. "
           "#science #didyouknow #learnontiktok #memory #brain #facts")
SOURCES = [
    'https://news.yale.edu/2025/03/20/why-dont-we-remember-being-baby-new-study-provides-clues',
    'https://www.scientificamerican.com/article/babies-do-make-memories-so-why-cant-we-remember-them-as-adults/',
    'https://www.citystgeorges.ac.uk/news-and-events/news/2018/07/forty-per-cent-of-people-have-a-fictional-first-memory-says-study',
    'https://www.sickkids.ca/en/news/archive/2018/our-earliest-memories-may-be-forgotten-but-not-lost-/',
]
BEATS = [
    ('BIG:WHAT IS|YOUR FIRST|MEMORY?', 'point', "What is your very first memory? Think about it. Got one?"),
    ('blank',     'shrug', "For most people, memories start around age *three*. Everything before? Blank."),
    ('teaser',    'point', "But scientists brought a lost baby memory back... with a *flash* of light. Stay till the end."),
    ('intro',     'up',    "I'm Doctor Lumen. Let's crack this."),
    ('sponge',    'point', "Here's the weird part. As a baby, you were learning like *crazy*."),
    ('sponge2',   'down',  "Faces, words, walking. Your brain was a learning *machine*."),
    ('yale',      'point', "So did babies even save memories? Scientists at Yale tested *twenty-six* babies."),
    ('scanner',   'down',  "The babies looked at pictures inside a brain *scanner*. Faces, toys, places."),
    ('looking',   'point', "Later, they stared longer at pictures they'd already seen. They *remembered*!"),
    ('hippo',     'up',    "The more their memory center, the *hippocampus*, lit up, the better they remembered."),
    ('age1',      'point', "Strongest in babies older than one *year*. Just like the memory area in adults."),
    ('locked',    'shrug', "So the memories get made. We may just lose the *key* to open them."),
    ('fake',      'point', "Think you remember being a baby? Careful. In a survey of over six *thousand* people..."),
    ('fake2',     'down',  "almost four in ten claimed memories from age *two* or younger."),
    ('photo',     'shrug', "Scientists think most of those are built from *photos* and family stories."),
    ('mice',      'point', "Now, the light. In Toronto, scientists gave baby *mice* a memory of a special place."),
    ('forgot',    'down',  "Weeks later? Forgotten. Totally *gone*."),
    ('light',     'up',    "Then they shined light on the exact brain cells that stored it... and the memory came *back*!"),
    ('outro',     'shrug', "So your baby memories might still be in there. Just *password* protected."),
    ('follow',    'up',    "Follow for a new everyday mystery, every single day!"),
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
    title(d, 'BEFORE AGE 3: BLANK', 82)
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
    label(d, (470, 560), 'AGE', 60, INK, FA)
    return im


def v_teaser(lt, b):
    im, d = X.new_card()
    title(d, 'A FLASH OF LIGHT', 90)
    on = (lt * 2) % 1 < 0.6
    if on:
        for k in range(12):
            a = k * math.pi / 6 + lt
            d.line([(470 + 120 * math.cos(a), 340 + 120 * math.sin(a)), (470 + 230 * math.cos(a), 340 + 230 * math.sin(a))],
                   fill=YEL, width=16)
    X.brain(d, 470, 350, 0.62, glow=[(-40, -20)] if on else None)
    baby(d, 150, 520, 0.45, lt)
    label(d, (790, 500), 'MEMORY', 54, PINK, FA)
    label(d, (790, 565), 'BACK?', 54, PINK, FA)
    return im


def v_sponge(lt, b):
    im, d = X.new_card()
    if b['vis'] == 'sponge':
        title(d, 'BABY = LEARNING', 92)
        baby(d, 470, 400, 1.1, lt)
        for k, w in enumerate(('MAMA', 'BALL', 'DOG', 'NO!')):
            ph = (lt * 0.5 + k / 4) % 1
            a = k * math.pi / 2 + 0.6
            r = 320 - 160 * ph
            x = 470 + r * math.cos(a) * 1.2; y = 400 + r * math.sin(a) * 0.8
            label(d, (x, y), w, 50, [PINK, BLUE, GRN, RED][k], FA)
    else:
        title(d, 'LEARNING MACHINE', 90)
        k = 0.5 + 0.5 * math.sin(lt * 6)
        X.brain(d, 470, 380, 0.95, glow=[(-90, -40), (40, -70), (120, 0), (-20, 40)][:1 + int(lt * 4) % 4])
        sub(d, 'faces  •  words  •  walking', 620, 46)
    return im


def v_yale(lt, b):
    im, d = X.new_card()
    title(d, '26 BABIES', 100)
    n = min(26, int(lt * 18) + 1)
    for i in range(n):
        x = 115 + (i % 9) * 89; y = 240 + (i // 9) * 140
        baby(d, x, y, 0.26, lt)
    sub(d, 'Yale University  •  4 months to 2 years', 625, 40)
    return im


def v_scanner(lt, b):
    im, d = X.new_card()
    title(d, 'BRAIN SCANNER', 96)
    d.ellipse([240, 170, 700, 630], fill=(225, 225, 235), outline=INK, width=8)
    d.ellipse([350, 280, 590, 520], fill=(60, 65, 90), outline=INK, width=8)
    baby(d, 470, 400, 0.55, lt)
    kinds = ['face', 'ball', 'house']
    picture(d, 740, 280, 160, 160, kinds[int(lt * 1.5) % 3], YEL)
    arrow(d, (735, 360), (610, 380), PINK, 10, 30)
    return im


def v_looking(lt, b):
    im, d = X.new_card()
    title(d, 'SEEN IT BEFORE!', 92)
    picture(d, 90, 200, 300, 300, 'ball', YEL)
    picture(d, 550, 200, 300, 300, 'house')
    label(d, (240, 550), 'OLD', 56, PINK, FA); label(d, (700, 550), 'NEW', 56, DGREY, FA)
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
    label(d, (470, 640), 'more glow = better memory', 42, PINK, FB)
    return im


def v_age1(lt, b):
    im, d = X.new_card()
    title(d, 'OLDER THAN 1 YEAR', 86)
    k = ease_out(min(1, lt / 0.8))
    bars(d, [('under 1', 0.4, CYAN, 'weaker'), ('over 1', 0.95, PINK, 'STRONG')], x0=320, y0=270, w=520, h=80, gap=170, k=k, lw=48)
    sub(d, 'same area as adult memories', 610, 44)
    return im


def v_locked(lt, b):
    im, d = X.new_card()
    title(d, 'LOST THE KEY?', 96)
    lock(d, 330, 360, 1.15)
    # key drifting away
    p = (lt * 0.35) % 1
    kx, ky = 600 + 100 * p, 340 + 60 * math.sin(lt * 3)
    d.ellipse([kx - 50, ky - 50, kx + 50, ky + 50], outline=YEL, width=22)
    d.ellipse([kx - 50, ky - 50, kx + 50, ky + 50], outline=INK, width=5)
    d.line([(kx + 45, ky), (kx + 180, ky)], fill=INK, width=24); d.line([(kx + 45, ky), (kx + 180, ky)], fill=YEL, width=14)
    d.line([(kx + 150, ky), (kx + 150, ky + 40)], fill=INK, width=14)
    sub(d, 'stored... but hard to find', 615, 46)
    return im


def v_fake(lt, b):
    im, d = X.new_card()
    if b['vis'] == 'fake':
        title(d, '6,641 PEOPLE', 100)
        n = min(48, int(lt * 50) + 1)
        for i in range(n):
            person(d, 105 + (i % 12) * 66, 270 + (i // 12) * 88, 0.42, [CYAN, PINK, GRN, YEL][i % 4])
        sub(d, 'survey  •  UK, 2018', 605, 40)
    else:
        title(d, '4 IN 10', 110, PINK, stroke=0)
        for i in range(10):
            x = 110 + i * 80
            col = PINK if i < 4 and lt > 0.15 * i else (205, 205, 215)
            person(d, x, 380, 0.85, col)
        sub(d, '"I remember being two or younger!"', 590, 40)
    return im


def v_photo(lt, b):
    im, d = X.new_card()
    title(d, 'PHOTOS + STORIES', 90)
    d.rounded_rectangle([110, 190, 470, 560], 10, fill=WHITE, outline=INK, width=8)
    d.rectangle([140, 220, 440, 470], fill=(170, 220, 255))
    baby(d, 290, 360, 0.55, lt)
    label(d, (290, 515), '1 YEAR OLD', 40, INK, FA)
    # speech bubbles = family stories
    for k, txt in enumerate(('"You loved', 'that toy!"')):
        pass
    d.rounded_rectangle([540, 220, 860, 400], 40, fill=YEL, outline=INK, width=7)
    d.polygon([(600, 395), (570, 470), (660, 398)], fill=YEL, outline=INK)
    label(d, (700, 280), 'YOU LOVED', 50, INK, FA); label(d, (700, 345), 'THAT TOY!', 50, INK, FA)
    if lt > 0.5:
        arrow(d, (700, 480), (700, 580), PINK, 12, 32)
        label(d, (700, 620), '"MEMORY"', 52, PINK, FA)
    return im


def v_mice(lt, b):
    im, d = X.new_card()
    vis = b['vis']
    if vis == 'mice':
        title(d, 'BABY MICE', 100)
        d.rounded_rectangle([520, 220, 860, 520], 24, fill=(200, 240, 210), outline=INK, width=7)
        label(d, (690, 270), 'SPECIAL PLACE', 40, INK, FA)
        for k in range(3):
            d.rectangle([560 + k * 100, 330, 620 + k * 100, 390], fill=[YEL, PINK, CYAN][k], outline=INK, width=5)
        mouse(d, 300, 400, 0.9, lt)
        label(d, (300, 580), 'Toronto, 2018', 46, DGREY, FB)
    elif vis == 'forgot':
        title(d, 'FORGOTTEN', 100)
        mouse(d, 330, 410, 0.9, lt)
        for j in range(3):
            label(d, (220 + j * 90, 240 - 10 * math.sin(lt * 3 + j)), '?', 80, DGREY, FA)
        d.rounded_rectangle([600, 250, 860, 470], 24, fill=(230, 230, 230), outline=GREY, width=6)
        label(d, (730, 360), 'GONE', 60, GREY, FA)
        label(d, (470, 610), 'weeks later', 50, INK, FB)
    else:
        title(d, 'LIGHT ON!', 104)
        on = lt > 0.4
        if on:
            for k in range(10):
                a = k * math.pi / 5 + lt
                d.line([(280 + 90 * math.cos(a), 330 + 90 * math.sin(a)), (280 + 160 * math.cos(a), 330 + 160 * math.sin(a))],
                       fill=YEL, width=12)
        mouse(d, 340, 430, 0.9, lt, glow=on)
        d.rounded_rectangle([600, 250, 860, 470], 24, fill=(200, 240, 210), outline=INK, width=7)
        if on:
            label(d, (730, 330), 'I KNOW', 52, INK, FA); label(d, (730, 395), 'THIS PLACE!', 46, INK, FA)
            check(d, 730, 560, 50, 14)
    return im


def v_outro(lt, b):
    im, d = X.new_card()
    title(d, 'PASSWORD PROTECTED', 80)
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


# ================================================================== 3D version (Blender, rendered by b3d.py)
# Each function builds one small 3D scene. S has every helper of b3d.py: S.headline, S.label, S.sphere, S.box,
# S.text, S.brain, S.baby, S.lock, S.key3d, S.frame_pic, S.mouse, S.star, S.check, S.rays, S.number, S.bounce,
# S.spin, S.wobble, S.key, S.plastic, S.glow, colours S.PINK ... Stage: x -4..4, z -2.7..1.7 under the headline.
import math as _m

def s_blank(S):
    S.headline('BEFORE AGE 3: BLANK')
    S.box((0, -0.2, -0.9), (7.4, 0.3, 0.14), S.plastic(S.INK), bevel=0.05)              # timeline
    for i in range(6):
        x = -3.4 + i * 1.36
        S.box((x, -0.2, -0.9), (0.08, 0.3, 0.45), S.plastic(S.INK), bevel=0.02)
        S.label(str(i), (x, -0.3, -1.7), 0.6)
    fog = S.box((-2.0, -0.5, 0.2), (3.6, 0.5, 1.4), S.plastic((205, 200, 210), 0.8), bevel=0.35)
    S.label('???', (-2.0, -0.85, 0.2), 0.9, (120, 115, 135))
    for k, x in enumerate((0.7, 1.9, 3.1)):
        b = S.sphere((x, -0.5, 0.2), 0.48, S.plastic(S.YEL, 0.3)); S.bounce(b, S.frames, 0.18, 1, k * 1.2)
        S.label('!', (x, -1.0, 0.2), 0.7)

def s_teaser(S):
    S.headline('A FLASH OF LIGHT')
    br = S.brain((0.2, 0, 0.1), 1.0, lit=[(-0.4, 0.2)])
    S.wobble(br, S.frames, 10, 2)
    r = S.rays((-0.2, -0.6, 0.3), 1.5, 2.4, 14); S.spin(r, S.frames, 30, 1)
    S.baby((-3.0, -0.6, -1.6), 0.7)
    S.label('MEMORY', (2.9, -0.8, -1.3), 0.6, S.PINK); S.label('BACK?', (2.9, -0.8, -2.0), 0.6, S.PINK)

def s_sponge(S):
    S.headline('BABY = LEARNING')
    b = S.baby((0, -0.3, -0.5), 1.2); S.wobble(b, S.frames, 8, 2)
    for k, (w, c) in enumerate((('MAMA', S.PINK), ('BALL', S.BLUE), ('DOG', S.GRN), ('NO!', S.RED))):
        x = (-3.0, 3.0, -3.0, 3.0)[k]; z = (0.9, 0.9, -1.8, -1.8)[k]
        t = S.label(w, (x, -0.7, z), 0.75, c); S.bounce(t, S.frames, 0.15, 1, k * 1.5)

def s_sponge2(S):
    S.headline('LEARNING MACHINE')
    br = S.brain((0, 0, -0.4), 1.4, lit=[(-0.6, 0.3), (0.5, 0.5), (0.9, -0.2), (-0.1, -0.3)])
    S.spin(br, S.frames, 25, 2, -0.2)
    gears = []
    for x, c in ((-3.2, S.CYAN), (3.2, S.GRN)):
        g = S.torus((x, -0.3, -1.6), 0.55, 0.18, S.plastic(c), rot=(_m.pi / 2, 0, 0)); S.spin(g, S.frames, 360, 1)
    S.label('faces  •  words  •  walking', (0, -0.8, -2.45), 0.5, S.INK, font=S.FONT_I)

def s_yale(S):
    S.headline('26 BABIES')
    for i in range(26):
        x = -3.4 + (i % 9) * 0.85; z = 0.9 - (i // 9) * 1.15
        b = S.baby((x, -0.3, z), 0.36); S.bounce(b, S.frames, 0.08, 1, i * 0.7)
    S.label('Yale University • 4 months to 2 years', (0, -0.8, -2.45), 0.45, S.INK, font=S.FONT_I)

def s_scanner(S):
    S.headline('BRAIN SCANNER')
    ring = S.torus((-0.6, 0.2, -0.4), 1.9, 0.55, S.plastic((225, 228, 238), 0.3), rot=(_m.pi / 2, 0, 0))
    S.cylinder((-0.6, -0.9, -2.3), 1.2, 1.0, S.plastic((180, 185, 200)), rot=(0, 0, 0))
    S.baby((-0.6, -0.4, -0.4), 0.75)
    p = S.frame_pic((3.0, -0.6, 0.0), 0.8, 'house'); S.wobble(p, S.frames, 12, 2)
    S.arrow((2.2, -0.8, -0.2), (1.2, -0.8, -0.4), S.plastic(S.PINK))

def s_looking(S):
    S.headline('SEEN IT BEFORE!')
    a = S.frame_pic((-2.0, -0.2, 0.0), 1.2, 'ball', S.YEL); S.wobble(a, S.frames, 6, 2)
    S.frame_pic((2.0, -0.2, 0.0), 1.2, 'house')
    S.label('OLD', (-2.0, -0.6, -1.75), 0.7, S.PINK); S.label('NEW', (2.0, -0.6, -1.75), 0.7, S.GREY)
    c = S.check((-1.0, -1.0, 1.0), 0.8); S.bounce(c, S.frames, 0.12)

def s_hippo(S):
    S.headline('HIPPOCAMPUS')
    S.brain((0, 0, -0.3), 1.35)
    hp = S.torus((-0.2, -0.75, -0.5), 0.45, 0.15, S.glow(S.YEL, 6), rot=(_m.pi / 2, 0, 0))
    for f in range(S.frames + 1):
        k = 0.85 + 0.3 * abs(_m.sin(_m.pi * f / S.frames * 2))
        S.key(hp, f + 1, scale=(k, k, k))
    S.arrow((2.6, -0.8, 0.9), (0.5, -0.9, -0.3), S.plastic(S.PINK))
    S.label('memory center', (2.6, -0.8, 1.3), 0.45, S.INK, font=S.FONT_I)

def s_age1(S):
    S.headline('OLDER THAN 1 YEAR')
    S.label('under 1', (-2.6, -0.3, 0.5), 0.65)
    S.label('over 1', (-2.6, -0.3, -1.3), 0.65)
    b1 = S.box((-0.1, -0.2, 0.5), (1.6, 0.7, 0.9), S.plastic(S.CYAN), bevel=0.2)
    b2 = S.box((1.1, -0.2, -1.3), (4.0, 0.7, 0.9), S.plastic(S.PINK), bevel=0.2)
    S.label('STRONG', (1.1, -0.7, -1.3), 0.55, S.WHITE)
    st = S.star((3.6, -0.9, 0.7), 0.5, glow_=True); S.spin(st, S.frames, 360, 1)

def s_locked(S):
    S.headline('LOST THE KEY?')
    l = S.lock((-1.2, -0.2, -0.3), 1.5); S.wobble(l, S.frames, 8, 2)
    k = S.key3d((2.4, -0.6, -0.6), 1.0); S.spin(k, S.frames, 360, 1)
    S.qmark((2.4, -0.6, 0.9), 0.5)

def s_fake(S):
    S.headline('6,641 PEOPLE')
    for i in range(30):
        x = -3.5 + (i % 10) * 0.78; z = 0.7 - (i // 10) * 1.2
        p = S.person((x, -0.2, z), 0.42, [S.CYAN, S.PINK, S.GRN, S.YEL][i % 4]); S.bounce(p, S.frames, 0.07, 1, i)

def s_fake2(S):
    S.headline('4 IN 10', S.PINK, 1.4)
    for i in range(10):
        x = -3.4 + i * 0.76
        p = S.person((x, -0.2, -0.6), 0.5, S.PINK if i < 4 else S.GREY)
        if i < 4: S.bounce(p, S.frames, 0.2, 1, i * 0.8)
    S.label('"I remember being 2!"', (0, -0.8, -2.2), 0.55, S.INK, font=S.FONT_I)

def s_photo(S):
    S.headline('PHOTOS + STORIES')
    a = S.frame_pic((-2.3, -0.2, -0.2), 1.3, 'face'); S.wobble(a, S.frames, 8, 2)
    S.label('+', (0, -0.6, -0.2), 1.2, S.PINK)
    b1 = S.box((2.3, -0.2, -0.2), (2.2, 0.5, 1.6), S.plastic(S.WHITE), bevel=0.4)
    S.cone((1.6, -0.2, -1.2), 0.35, 0.6, S.plastic(S.WHITE), rot=(0, 0.6, 0))
    for k in range(3):
        S.box((2.3, -0.5, 0.25 - k * 0.4), (1.5 - k * 0.3, 0.05, 0.12), S.plastic(S.GREY), bevel=0.03)
    S.label('= fake memory', (0, -0.8, -2.3), 0.6, S.RED, font=S.FONT_I)

def s_mice(S):
    S.headline('BABY MICE')
    m = S.mouse((-0.5, -0.3, -0.6), 1.3); S.bounce(m, S.frames, 0.12, 2)
    h = S.box((2.6, 0.1, -0.6), (1.6, 1.0, 1.6), S.plastic(S.ORANGE), bevel=0.1)
    S.cone((2.6, 0.1, 0.55), 1.3, 0.8, S.plastic(S.RED), rot=(0, 0, _m.pi / 4))
    S.label('special place', (2.6, -0.8, -1.95), 0.45, S.INK, font=S.FONT_I)

def s_forgot(S):
    S.headline('FORGOTTEN')
    m = S.mouse((-0.3, -0.3, -0.6), 1.3)
    q = S.qmark((1.4, -0.6, 0.6), 0.6); S.wobble(q, S.frames, 20, 1, 0, 1)
    S.cross((-2.8, -0.6, 0.6), 0.7)

def s_light(S):
    S.headline('LIGHT ON!', S.INK)
    m = S.mouse((-0.4, -0.3, -0.9), 1.3, glow_spot=True)
    r = S.rays((-1.4, -0.6, -0.3), 0.6, 1.4, 12); S.spin(r, S.frames, 30, 1)
    S.cylinder((-1.4, -0.4, 1.3), 0.06, 2.4, S.glow(S.CYAN, 6))
    c = S.check((2.6, -0.6, -0.4), 1.0); S.bounce(c, S.frames, 0.15)
    S.label('memory back!', (2.6, -0.8, -1.7), 0.5, S.GRN, font=S.FONT_I)

def s_outro(S):
    S.headline('PASSWORD PROTECTED', S.INK, 1.0)
    br = S.brain((-1.3, 0, -0.5), 1.15); S.wobble(br, S.frames, 8, 2)
    l = S.lock((2.2, -0.5, -0.6), 0.9)
    pw = S.box((0, -0.6, -2.1), (4.6, 0.3, 0.7), S.plastic(S.WHITE), bevel=0.15)
    S.label('• • • • • •', (0, -0.8, -2.1), 0.6, S.INK)

SCENES3D = {'blank': s_blank, 'teaser': s_teaser, 'sponge': s_sponge, 'sponge2': s_sponge2, 'yale': s_yale,
            'scanner': s_scanner, 'looking': s_looking, 'hippo': s_hippo, 'age1': s_age1, 'locked': s_locked,
            'fake': s_fake, 'fake2': s_fake2, 'photo': s_photo, 'mice': s_mice, 'forgot': s_forgot, 'light': s_light,
            'outro': s_outro}
