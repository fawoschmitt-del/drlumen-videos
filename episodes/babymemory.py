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
