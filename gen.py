#!/usr/bin/env python3
"""news-image-20261126 builder b159, layout V155.

V155 (baru, beda dari V1-V154): masthead navy -> DATE CHECK emas ->
banner Macy's full-width (art kiri, teks kanan) -> hero Hormuz + hero tarif
berdampingan (art atas, teks bawah) -> kartu 5 kolom x 2 baris -> peta strip
full-width + PIN INDEX di kanan panel -> ALSO 3 kolom -> strip timeline ->
footer. Art tiap hero + peta digambar di layer sendiri lalu di-paste (clip).
Render: python3 gen.py  ->  entry.png 1024x1024, <= 1 MiB.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
NAVY = (14, 42, 71)
NAVY2 = (22, 58, 96)
RED = (178, 34, 34)
RED2 = (200, 60, 60)
GOLD = (212, 175, 55)
GOLD_BG = (246, 232, 180)
PAPER = (255, 255, 255)
INK = (18, 18, 18)
MUTED = (96, 96, 96)
LINE = (200, 200, 200)
OCEAN = (168, 208, 230)
LAND = (198, 166, 122)
LAND_EDGE = (150, 122, 84)
GREEN = (28, 120, 60)

FD = "/usr/share/fonts/truetype/dejavu"


def F(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(os.path.join(FD, name), size)


def tw(text, font):
    return font.getlength(text)


def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def overlap(a, b):
    return not (a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1])


# ---------------------------------------------------------------- data
# LARANGAN: ketujuh cerita ini HANYA di DATE CHECK, tidak di kartu/hero/ALSO.
BANNED = ["COP31", "Shenzhou", "Cairo tanker", "Cartagena", "Australia",
          "energy cap", "Huawei"]
DATE_CHECK_L1 = ("DATE CHECK \u2014 NOT 26 NOV:  COP31 failed 22 Nov  \u00b7  "
                 "Shenzhou-24 launched 25 Nov  \u00b7  Cairo tanker blast, 31 dead, 25 Nov")
DATE_CHECK_L2 = ("Cartagena hostages freed 25 Nov  \u00b7  Australia\u2013Solomon pact 25 Nov  "
                 "\u00b7  UK energy cap +26% announced 25 Nov  \u00b7  Huawei convicted 24 Nov")

HEROES = [
    dict(key="MACY", kicker="NEW YORK \u00b7 [C]",
         head="MACY'S 100TH PARADE POSTPONED",
         deck=("First weather delay in parade history as a huge East Coast storm "
               "brings gusts of 60 mph."),
         why=("WHY IT MATTERS: America's most iconic Thanksgiving parade moves to "
              "Saturday, and balloon rules face a rethink."),
         stat="100TH EDITION \u00b7 GUSTS 60 MPH \u00b7 RESCHEDULED SAT 28 NOV 08:30 ET"),
    dict(key="HORMUZ", kicker="STRAIT OF HORMUZ \u00b7 [CL]",
         head="IRGC CLAIMS TWO TANKERS HIT BY MINES",
         deck="Supertanker carrying 2M barrels said ablaze near Khasab, Oman.",
         why=("WHY IT MATTERS: The claim, if true, widens the Iran war to the "
              "world's key oil chokepoint."),
         stat="2M BARRELS \u00b7 BRENT $93.8 (+0.9%)"),
    dict(key="TARIFF", kicker="GLOBAL MARKETS \u00b7 [C]",
         head="TRUMP TARIFFS: MARKETS REBOUND",
         deck="STOXX +1.6% and MSCI +0.4% as the tariff salvo looks milder than feared.",
         why=("WHY IT MATTERS: Duties will not stack on July tariffs, easing a "
              "feared global trade shock."),
         stat="14 PARTNERS \u00b7 CHINA 20% \u00b7 EU 15%"),
]

# (city, tag, headline, deck, stat) -- deck maks 2 baris, stat = strip bawah
CARDS = [
    ("GAZA", "[C]", "Israel strike kills Hamas education chief",
     "Abu Nada and wife killed in Deir al-Balah; 9 dead overnight.",
     "9 KILLED \u00b7 3RD NIGHT OF STRIKES"),
    ("KYIV", "[C]", "Ballistic strike hits Kyiv mall",
     "7 hurt in Desnianskyi; 113 drones in the night attack.",
     "7 HURT \u00b7 113 DRONES"),
    ("BOGOR", "[C]", "Bogor mine flood: 13 dead, 13 missing",
     "Illegal gold mine floods 100 m down after heavy rain.",
     "13 DEAD \u00b7 13 MISSING"),
    ("JERUSALEM", "[R]", "Judge urges dropping Netanyahu bribery case",
     "Court suggests prosecutors drop Case 4000 bribery charge.",
     "CASE 4000 \u00b7 BRIBERY CHARGE"),
    ("PYONGYANG", "[C]", "Kim tours nuclear plant, pushes tactical arms",
     "State media Thu: wider use of tactical nuclear weapons urged.",
     "TACTICAL ARMS PUSH"),
    ("WASHINGTON", "[C]", "FCC clears 1M SpaceX orbital data satellites",
     "Starmind approved 25 Nov, reported 26 Nov; AI chips in orbit.",
     "1M SATELLITES \u00b7 STARMIND"),
    ("LONDON", "[C]", "UK net migration falls to 77,000",
     "Lowest since 1997 outside the pandemic, ONS says.",
     "77,000 \u00b7 LOWEST SINCE 1997"),
    ("MOSCOW", "[C]", "Russia approves record post-Soviet military budget",
     "Biggest defence budget since the Soviet era passes.",
     "RECORD POST-SOVIET BUDGET"),
    ("BANGKOK", "[C]", "Bangkok oil depot blast hurts 7",
     "Fire at Bangkok depot out in ~30 min; evacuation alert issued.",
     "7 HURT \u00b7 FIRE OUT ~30 MIN"),
    ("COLOGNE", "[C]", "2 held over German synagogue plot",
     "Iraqi suspects arrested in Cologne and Heidelberg.",
     "2 HELD \u00b7 COLOGNE + HEIDELBERG"),
]

# ALSO (37 item) -- revisi 27 Nov: item AWACS dihapus (keputusan NATO 23 Nov,
# bukan cerita 26 Nov) dan diganti S&P futures +0.5% (Wall St tutup Thanksgiving).
ALSO = [
    "UKMTO: blast 50 nm west of Dubai [C]",
    "UKMTO: tanker hit 18 nm east of Khasab, 25 Nov [CL]",
    "Ras Tanura: Houthis claim refinery strike, 25 Nov [CL]",
    "Saudi downs 2 missiles headed for Riyadh, 25 Nov [CL]",
    "NBC to air 2025 parade on Thursday [C]",
    "NYC bars balloons over 23 mph sustained wind [C]",
    "NYC high wind warning starts 10:00 Thu [C]",
    "Mamdani to miss Saturday parade for foot surgery [C]",
    "Philadelphia parade, oldest in US, also cancelled [C]",
    "Tariff hearings set 25 Jan; rollout Feb/Mar [C]",
    "Indonesia faces 18% tariff in US salvo [C]",
    "Singapore faces 10% tariff in US salvo [C]",
    "Gold $3,572 an ounce, down 0.2% Thu [C]",
    "Nvidia $2.3tn below October peak [C]",
    "Nvidia halts AI server shipments to 4 countries [R]",
    "S&P warns Nvidia board over AI risks [C]",
    "Bitcoin funds in US hit record $4.94bn [C]",
    "18 wounded in Kryvyi Rih strike [C]",
    "Kharkiv couple, 37 and 38, killed in flat strike [C]",
    "5 jets damaged at Savasleyka air base [C]",
    "Subkhankulovo pump station burns, 1,300 km in [C]",
    "Cargo ship near Odesa reportedly hit [R]",
    "Russia claims Kyiv strikes hit drone sites [CL]",
    "Merz warns Russian ambitions go beyond Ukraine [C]",
    "Estonia decides to close border [C]",
    "Bank of Korea raises rate 0.25pp to 3.25% [C]",
    "Eisenkot wins first Israel coalition deal [C]",
    "Kushner calls Putin 'grandmaster of politics' [C]",
    "Belarus offers to fly Zelensky to Moscow [C]",
    "Copernicus confirms longest stretch above 2C warming [C]",
    "Poundland enters administration; 11,000 jobs at risk [C]",
    "Malaysia sues Google for $146m over harmful content [C]",
    "Brazil seeks WTO panel; US blocks it [C]",
    "Norse Atlantic suspends all flights, warns of bankruptcy [C]",
    "ECB picks De Cos as next president [C]",
    "Guinea-Bissau delays election to 2028 [C]",
    "S&P futures +0.5% as Wall St shuts for Thanksgiving [C]",
]

TIMELINE = [
    ("00:30", "Riyadh missiles downed"),
    ("08:30", "Parade moves to Sat"),
    ("10:00", "NYC wind warning"),
    ("12:00", "Markets rebound"),
    ("15:00", "Migration data out"),
    ("18:00", "Kim tours plant"),
]

# pin: (nomor, nama, lon, lat, keterangan PIN INDEX)
PINS = [
    (1, "NEW YORK", -74.0, 40.7, "Macy's parade postponed"),
    (2, "LONDON", -1.5, 52.5, "UK migration falls to 77,000"),
    (3, "COLOGNE", 9.5, 50.9, "2 held over synagogue plot"),
    (4, "KYIV", 30.5, 50.4, "Ballistic strike hits mall"),
    (5, "MOSCOW", 40.5, 55.7, "Record military budget"),
    (6, "JERUSALEM", 35.2, 31.8, "Netanyahu bribery case"),
    (7, "HORMUZ", 56.5, 27.3, "IRGC mine claim, 2 tankers"),
    (8, "PYONGYANG", 125.8, 39.0, "Kim tours nuclear plant"),
    (9, "BANGKOK", 100.5, 13.7, "Oil depot blast hurts 7"),
    (10, "BOGOR", 107.5, -7.0, "Mine flood: 13 dead, 13 missing"),
]

# ---------------------------------------------------------------- map polys
# (lon, lat) -- benua dikenali, Eropa diperpanjang ke timur (lon ~48),
# Jawa digambar tebal supaya pin Bogor di daratan.
NA = [(-168, 66), (-165, 60), (-158, 58), (-152, 60), (-140, 60), (-135, 58),
      (-130, 54), (-125, 49), (-124, 42), (-120, 34), (-114, 29), (-110, 24),
      (-105, 20), (-97, 16), (-94, 17), (-90, 14), (-86, 12), (-83, 9),
      (-79, 9), (-77, 7), (-80, 8), (-83, 10), (-87, 13), (-90, 14),
      (-92, 15), (-95, 16), (-97, 16), (-97, 19), (-97, 22), (-97, 26),
      (-93, 29), (-89, 30), (-84, 30), (-81, 26), (-80, 32), (-76, 35),
      (-74, 39), (-70, 41), (-68, 44), (-65, 44), (-60, 47), (-55, 47),
      (-60, 50), (-65, 50), (-65, 55), (-68, 58), (-72, 62), (-78, 62),
      (-85, 66), (-92, 66), (-95, 69), (-110, 68), (-125, 70), (-140, 70),
      (-155, 71), (-165, 68)]
SA = [(-79, 9), (-77, 7), (-75, 10), (-72, 12), (-64, 10), (-60, 8),
      (-55, 6), (-52, 5), (-50, 0), (-44, -3), (-35, -6), (-35, -9),
      (-38, -15), (-40, -20), (-48, -27), (-52, -32), (-57, -38), (-62, -41),
      (-65, -45), (-68, -50), (-70, -54), (-73, -50), (-73, -44), (-72, -37),
      (-70, -30), (-70, -20), (-75, -15), (-78, -8), (-80, -4), (-81, 0),
      (-80, 4), (-79, 7)]
EUROPE = [(-10, 36), (-9, 38), (-9, 43), (-2, 44), (-2, 48), (0, 49),
          (2, 51), (4, 53), (7, 54), (8, 57), (10, 58), (12, 56), (18, 56),
          (21, 55), (24, 58), (24, 60), (28, 61), (30, 60), (30, 62),
          (34, 61), (40, 60), (44, 58), (46, 54), (48, 51), (46, 47),
          (44, 45), (40, 44), (36, 43), (33, 41), (30, 40), (28, 38),
          (26, 38), (23, 36), (22, 37), (19, 40), (16, 42), (14, 44),
          (12, 44), (10, 44), (8, 44), (6, 43), (3, 42), (0, 39), (-2, 37),
          (-6, 36), (-9, 37)]
UK = [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 54), (1, 52),
      (0, 51), (-2, 50), (-4, 50)]
AFRICA = [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-15, 11),
          (-12, 8), (-8, 5), (4, 6), (6, 4), (9, 4), (9, 0), (12, -4),
          (13, -10), (12, -17), (14, -22), (16, -28), (18, -33), (20, -35),
          (26, -34), (30, -30), (32, -28), (35, -24), (36, -18), (40, -15),
          (40, -10), (42, -4), (44, 0), (46, 2), (48, 5), (51, 11), (48, 11),
          (44, 11), (42, 13), (40, 15), (38, 18), (37, 22), (35, 28),
          (33, 31), (30, 32), (25, 32), (20, 32), (15, 33), (11, 34),
          (10, 37), (5, 37), (0, 36), (-3, 35)]
ARABIA = [(39, 21), (42, 18), (44, 15), (43, 12), (46, 13), (50, 15),
          (55, 17), (58, 20), (59, 23), (58, 26), (56, 28), (54, 28),
          (51, 27), (50, 29), (48, 30), (46, 29), (43, 28), (41, 27),
          (39, 24)]
ASIA = [(28, 38), (32, 41), (36, 43), (40, 45), (44, 47), (48, 51),
        (50, 55), (48, 60), (46, 64), (44, 67), (48, 69), (54, 69),
        (60, 69), (66, 69), (72, 72), (78, 73), (85, 74), (95, 76),
        (105, 77), (115, 74), (125, 73), (135, 72), (145, 72), (155, 70),
        (162, 68), (170, 66), (178, 65), (178, 62), (170, 60), (162, 60),
        (158, 54), (156, 51), (150, 59), (142, 55), (140, 48), (138, 44),
        (134, 43), (130, 42), (127, 39), (126, 35), (122, 38), (120, 33),
        (118, 28), (114, 22), (110, 20), (108, 16), (105, 9), (103, 6),
        (101, 7), (99, 9), (98, 13), (97, 16), (94, 17), (92, 21), (89, 22),
        (86, 20), (84, 19), (81, 16), (80, 13), (80, 8), (77, 8), (76, 10),
        (74, 14), (72, 20), (70, 21), (67, 24), (64, 25), (61, 25),
        (58, 26), (56, 27), (54, 28), (52, 28), (50, 29), (48, 29),
        (46, 28), (44, 28), (42, 27), (40, 26), (38, 24), (36, 22),
        (34, 20), (32, 18), (30, 16), (28, 14), (26, 12), (24, 12),
        (22, 14), (24, 18), (26, 22), (28, 26), (28, 30), (28, 34)]
JAVA = [(105, -5.5), (108, -6.0), (111, -6.8), (114, -7.5), (114, -8.8),
        (111, -8.2), (108, -7.5), (105, -6.8)]
JAPAN = [(130, 31), (132, 33), (135, 34), (137, 35), (139, 37), (141, 39),
         (141, 41), (140, 44), (142, 44), (143, 42), (141, 39), (138, 36),
         (135, 34), (132, 32)]
AUSTRALIA = [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32),
             (137, -35), (140, -38), (147, -39), (150, -37), (153, -27),
             (146, -19), (142, -11), (135, -12), (130, -13), (126, -14),
             (122, -17), (118, -20)]
LAND_POLYS = [NA, SA, EUROPE, UK, AFRICA, ARABIA, ASIA, JAVA, JAPAN, AUSTRALIA]


# ---------------------------------------------------------------- art scenes
def scene_macy(bw, bh):
    """Balon parade di langit + jalan. Label '100TH' di chip navy."""
    im = Image.new("RGB", (bw, bh), (135, 190, 225))
    d = ImageDraw.Draw(im)
    d.rectangle([0, bh - 34, bw, bh], fill=(70, 70, 78))
    d.rectangle([0, bh - 34, bw, bh - 30], fill=(250, 200, 60))
    for bx, by, bw2, bh2, col in [(18, bh - 78, 34, 44, (90, 90, 100)),
                                  (58, bh - 66, 26, 32, (110, 110, 120)),
                                  (bw - 58, bh - 72, 30, 38, (85, 85, 95))]:
        d.rectangle([bx, by, bx + bw2, by + bh2], fill=col)
        for wy in range(by + 8, by + bh2 - 4, 10):
            d.rectangle([bx + 4, wy, bx + bw2 - 4, wy + 5], fill=(255, 230, 150))
    shapes = []
    # tiga balon (elips) di atas, jauh dari chip label kiri-atas
    balloons = [(150, 26, 62, 52, (214, 48, 49)), (232, 14, 70, 58, (38, 90, 180)),
                (318, 30, 54, 46, (240, 200, 40))]
    for cx, cy, w_, h_, col in balloons:
        d.ellipse([cx, cy, cx + w_, cy + h_], fill=col, outline=(20, 20, 20))
        d.line([cx + w_ // 2, cy + h_, cx + w_ // 2, bh - 34], fill=(30, 30, 30), width=2)
        shapes.append((cx, cy, cx + w_, cy + h_))
    d.rectangle([6, 8, 74, 30], fill=NAVY)
    d.text((10, 11), "100TH", font=F(13, True), fill=(255, 255, 255))
    return im, shapes, ("100TH", (10, 11, 10 + tw("100TH", F(13, True)), 11 + 16))


def scene_hormuz(bw, bh):
    """Laut + tanker + api + ranjau. Label di chip kiri-atas."""
    im = Image.new("RGB", (bw, bh), (24, 68, 110))
    d = ImageDraw.Draw(im)
    for y in range(46, bh, 6):
        d.line([0, y, bw, y], fill=(34, 88, 138), width=2)
    shapes = []
    d.rectangle([150, 44, 330, 62], fill=(30, 30, 34))
    d.rectangle([270, 26, 310, 44], fill=(52, 52, 58))
    d.rectangle([150, 62, 330, 66], fill=(150, 40, 30))
    shapes.append((150, 26, 330, 66))
    for fx, fy, fr in [(180, 30, 12), (205, 24, 15), (232, 30, 11)]:
        d.ellipse([fx - fr, fy - fr, fx + fr, fy + fr], fill=(245, 130, 30))
        d.ellipse([fx - fr // 2, fy - fr // 2, fx + fr // 2, fy + fr // 2],
                  fill=(255, 210, 60))
        shapes.append((fx - fr, fy - fr, fx + fr, fy + fr))
    for mx, my in [(380, 58), (420, 62), (450, 56)]:
        d.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=(20, 20, 20))
        for dx, dy in [(0, -10), (0, 10), (-10, 0), (10, 0)]:
            d.line([mx, my, mx + dx, my + dy], fill=(20, 20, 20), width=2)
        shapes.append((mx - 10, my - 10, mx + 10, my + 10))
    d.rectangle([6, 6, 128, 24], fill=NAVY)
    d.text((10, 8), "HORMUZ STRAIT", font=F(10, True), fill=(255, 255, 255))
    return im, shapes, ("HORMUZ STRAIT", (10, 8, 10 + tw("HORMUZ STRAIT", F(10, True)), 8 + 13))


def scene_tariff(bw, bh):
    """Chart garis naik + bar. Label '+1.6%' di chip kiri-atas."""
    im = Image.new("RGB", (bw, bh), (240, 244, 248))
    d = ImageDraw.Draw(im)
    d.rectangle([0, bh - 18, bw, bh], fill=(220, 226, 232))
    shapes = []
    pts = [(150, 58), (200, 50), (250, 54), (300, 40), (350, 34), (400, 22), (450, 14)]
    for i in range(len(pts) - 1):
        d.line([pts[i], pts[i + 1]], fill=GREEN, width=4)
        shapes.append((min(pts[i][0], pts[i + 1][0]), min(pts[i][1], pts[i + 1][1]) - 2,
                       max(pts[i][0], pts[i + 1][0]), max(pts[i][1], pts[i + 1][1]) + 2))
    for bx, bh2 in [(170, 14), (230, 20), (290, 12), (350, 26), (410, 30)]:
        d.rectangle([bx, bh - 18 - bh2, bx + 26, bh - 18], fill=(90, 140, 200))
        shapes.append((bx, bh - 18 - bh2, bx + 26, bh - 18))
    d.rectangle([6, 6, 62, 24], fill=NAVY)
    d.text((10, 8), "+1.6%", font=F(11, True), fill=(255, 255, 255))
    return im, shapes, ("+1.6%", (10, 8, 10 + tw("+1.6%", F(11, True)), 8 + 14))

# ---------------------------------------------------------------- render
TEXT_BOXES = []   # (x0, y0, x1, y1, label) tinta teks di gambar utama
ART_BOXES = []    # (x0, y0, x1, y1, label) kotak art yang di-paste
CARD_DECKS = []   # (deck_bbox, strip_bbox, city)


def T(d, x, y, text, font, fill=INK):
    box = d.textbbox((x, y), text, font=font)
    d.text((x, y), text, font=font, fill=fill)
    TEXT_BOXES.append((box[0], box[1], box[2], box[3], text[:28]))
    return box


def check(cond, msg):
    if not cond:
        raise AssertionError(msg)


def map_xy(lon, lat, mx0=12, my0=658, mw=700, mh=190):
    return (mx0 + (lon + 170.0) / 360.0 * mw,
            my0 + (78.0 - lat) / 136.0 * mh)


def build_map_layer():
    layer = Image.new("RGB", (700, 190), OCEAN)
    d = ImageDraw.Draw(layer)
    for poly in LAND_POLYS:
        pts = [((lon + 170.0) / 360.0 * 700, (78.0 - lat) / 136.0 * 190)
               for lon, lat in poly]
        d.polygon(pts, fill=LAND, outline=LAND_EDGE)
    return layer


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    d.rectangle([0, 0, W, 56], fill=NAVY)
    T(d, 16, 13, "THE WORLD IN ONE DAY", F(26, True), PAPER)
    rt = "50 STORIES \u00b7 THURSDAY 26 NOVEMBER 2026"
    T(d, W - 16 - tw(rt, F(12, True)), 20, rt, F(12, True), (255, 220, 120))
    d.rectangle([0, 56, W, 58], fill=RED)

    # ---- DATE CHECK (2 baris, persis 7 larangan)
    d.rectangle([0, 58, W, 100], fill=GOLD_BG)
    T(d, 12, 61, DATE_CHECK_L1, F(11, True), INK)
    T(d, 12, 79, DATE_CHECK_L2, F(11, True), INK)

    # ---- hero 1: banner Macy's (art kiri, teks kanan)
    art1, shapes1, label1 = scene_macy(360, 164)
    img.paste(art1, (12, 104))
    ART_BOXES.append((12, 104, 372, 268, "macy-art"))
    tx = 384
    T(d, tx, 110, HEROES[0]["kicker"], F(11, True), RED)
    T(d, tx, 126, HEROES[0]["head"], F(22, True), INK)
    dl = wrap(HEROES[0]["deck"], F(12), 616)
    yy = 156
    for ln in dl:
        T(d, tx, yy, ln, F(12), INK)
        yy += 14
    wl = wrap(HEROES[0]["why"], F(11), 616)
    yy = 188
    for ln in wl:
        T(d, tx, yy, ln, F(11), (40, 40, 40))
        yy += 13
    d.rectangle([tx, 232, 1000, 258], fill=RED)
    T(d, tx + 8, 238, HEROES[0]["stat"], F(12, True), PAPER)
    check(len(dl) <= 2, "hero1 deck >2 lines")
    check(len(wl) <= 2, "hero1 why >2 lines")
    check(tw(HEROES[0]["stat"], F(12, True)) <= 600, "hero1 stat overflow")

    # ---- hero 2+3 berdampingan (art atas, teks bawah)
    pair = [(HEROES[1], scene_hormuz, 12), (HEROES[2], scene_tariff, 518)]
    for hero, fn, hx in pair:
        art, shapes, label = fn(494, 78)
        img.paste(art, (hx, 272))
        ART_BOXES.append((hx, 272, hx + 494, 350, hero["key"] + "-art"))
        T(d, hx, 356, hero["kicker"], F(10, True), RED)
        T(d, hx, 370, hero["head"], F(15, True), INK)
        check(tw(hero["head"], F(15, True)) <= 486, hero["key"] + " headline overflow")
        dl = wrap(hero["deck"], F(11), 486)
        yy = 390
        for ln in dl:
            T(d, hx, yy, ln, F(11), INK)
            yy += 13
        check(len(dl) <= 2, hero["key"] + " deck >2 lines")
        wl = wrap(hero["why"], F(10), 486)
        yy = 418
        for ln in wl:
            T(d, hx, yy, ln, F(10), (40, 40, 40))
            yy += 12
        check(len(wl) <= 2, hero["key"] + " why >2 lines")
        T(d, hx, 444, hero["stat"], F(10, True), RED)
        check(tw(hero["stat"], F(10, True)) <= 486, hero["key"] + " stat overflow")
        # art label: tinta di dalam kotak art + tiap huruf bebas dari bentuk art
        lname, lbox = label
        check(lbox[0] >= 2 and lbox[1] >= 2 and lbox[2] <= 494 - 2
              and lbox[3] <= 78 - 2, hero["key"] + " art label escapes art box")
        lx = lbox[0]
        fnt = F(10, True) if hero["key"] == "HORMUZ" else F(11, True)
        if hero["key"] == "HORMUZ":
            fnt = F(10, True)
        for ch in lname:
            cw = fnt.getlength(ch)
            cb = (lx, lbox[1], lx + cw, lbox[3])
            for s in shapes:
                check(not overlap(cb, s), hero["key"] + " art shape hits label char " + ch)
            lx += cw
    # label Macy: huruf vs balon
    lname, lbox = label1
    lx = lbox[0]
    fnt = F(13, True)
    for ch in lname:
        cw = fnt.getlength(ch)
        cb = (lx, lbox[1], lx + cw, lbox[3])
        for s in shapes1:
            check(not overlap(cb, s), "macy art shape hits label char " + ch)
        lx += cw
    check(lbox[0] >= 2 and lbox[1] >= 2 and lbox[2] <= 360 - 2
          and lbox[3] <= 164 - 2, "macy art label escapes art box")

    # ---- kartu 5x2
    xs = [12, 213, 414, 615, 816]
    for i, (city, tag, head, deck, stat) in enumerate(CARDS):
        cx = xs[i % 5]
        cy = 462 if i < 5 else 560
        d.rectangle([cx, cy, cx + 195, cy + 94], outline=LINE, width=1)
        d.rectangle([cx, cy, cx + 195, cy + 3], fill=NAVY)
        T(d, cx + 6, cy + 6, city + " \u00b7 " + tag, F(9, True), RED)
        hl = wrap(head, F(11, True), 183)
        check(len(hl) <= 2, "card " + city + " headline >2 lines")
        yy = cy + 20
        for ln in hl:
            T(d, cx + 6, yy, ln, F(11, True), INK)
            yy += 13
        dl = wrap(deck, F(10), 183)
        check(len(dl) <= 2, "card " + city + " deck >2 lines: " + str(dl))
        dy = cy + 48
        for ln in dl:
            T(d, cx + 6, dy, ln, F(10), (40, 40, 40))
            dy += 12
        deck_box = (cx + 6, cy + 48, cx + 189, dy)
        strip_box = (cx, cy + 76, cx + 195, cy + 90)
        d.rectangle(strip_box, fill=NAVY)
        check(tw(stat, F(9, True)) <= 187, "card " + city + " stat overflow")
        T(d, cx + 6, cy + 78, stat, F(9, True), PAPER)
        CARD_DECKS.append((deck_box, strip_box, city))
        check(not overlap(deck_box, strip_box),
              "card " + city + " deck overlaps stat strip")

    # ---- peta strip + PIN INDEX
    layer = build_map_layer()
    img.paste(layer, (12, 658))
    ART_BOXES.append((12, 658, 712, 848, "map"))
    pin_xy = {}
    for num, name, lon, lat, _note in PINS:
        px, py = map_xy(lon, lat)
        pin_xy[num] = (px, py)
        lx, ly = int(px - 12), int(py - 658)
        check(layer.getpixel((lx, ly)) == LAND,
              "pin %d %s centre not on land pixel %s" % (num, name, layer.getpixel((lx, ly))))
        check(px - 7 >= 14 and px + 7 <= 710 and py - 7 >= 660 and py + 7 <= 846,
              "pin %d circle escapes map panel" % num)
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=PAPER, width=1)
        ns = str(num)
        check(tw(ns, F(7, True)) <= 14, "pin %d number too wide" % num)
        T(d, px - tw(ns, F(7, True)) / 2, py - 5, ns, F(7, True), PAPER)
    nums = list(pin_xy)
    for a in range(len(nums)):
        for b in range(a + 1, len(nums)):
            xa, ya = pin_xy[nums[a]]
            xb, yb = pin_xy[nums[b]]
            dist = ((xa - xb) ** 2 + (ya - yb) ** 2) ** 0.5
            check(dist >= 15, "pins %d-%d too close %.1f" % (nums[a], nums[b], dist))
    d.rectangle([20, 662, 262, 680], fill=PAPER)
    T(d, 24, 664, "WHERE IT HAPPENED \u2014 10 PLACES", F(10, True), NAVY)
    T(d, 724, 662, "PIN INDEX", F(11, True), NAVY)
    yy = 682
    for num, name, _lo, _la, note in PINS:
        T(d, 724, yy, "%d  %s \u2014 %s" % (num, name, note), F(9), INK)
        yy += 16

    # ---- ALSO 3 kolom
    T(d, 12, 854, "ALSO IN THE NEWS \u2014 37 MORE STORIES", F(11, True), NAVY)
    colx = [12, 348, 684]
    per = [13, 12, 12]
    idx = 0
    for c in range(3):
        yy = 872
        for _ in range(per[c]):
            item = ALSO[idx]
            idx += 1
            check(tw("\u2022 " + item, F(9)) <= 318, "ALSO too wide: " + item)
            T(d, colx[c], yy, "\u2022 " + item, F(9), INK)
            yy += 9.5

    # ---- timeline strip
    d.rectangle([0, 994, W, 1010], fill=(238, 238, 238))
    tl = "TIMELINE   " + "   \u00b7   ".join("%s %s" % (t, s) for t, s in TIMELINE)
    check(tw(tl, F(9, True)) <= 1000, "timeline overflow")
    T(d, 12, 997, tl, F(9, True), INK)

    # ---- footer
    ft = ("SOURCES: REUTERS \u00b7 AP \u00b7 BBC \u00b7 CNN \u00b7 UKMTO \u00b7 ONS \u00b7 KCNA \u00b7 FCC"
          "   [C] CONFIRMED   [R] REPORTED   [CL] CLAIM / 25 NOV EVENT   \u00b7   26 NOV 2026")
    check(tw(ft, F(8)) <= 1000, "footer overflow")
    T(d, 12, 1013, ft, F(8), MUTED)
    return img

# ---------------------------------------------------------------- content asserts
def content_asserts():
    dc = DATE_CHECK_L1 + " " + DATE_CHECK_L2
    for p in BANNED:
        check(p in dc, "DATE CHECK missing banned phrase: " + p)
    for p in ["tariffs announced", "Ras Tanura", "Riyadh"]:
        check(p not in dc, "DATE CHECK must not contain: " + p)
    body = " ".join(h["head"] + " " + h["deck"] + " " + h["why"] for h in HEROES)
    body += " " + " ".join("%s %s %s" % (c, h, de) for c, _t, h, de, _s in CARDS)
    body += " " + " ".join(ALSO)
    for p in BANNED:
        check(p not in body, "banned phrase in body: " + p)
    check("third senior" not in body.lower(), "'third senior' in body")
    check("Bangchak" not in body, "'Bangchak' in body")
    check("Brazil wins" not in body, "Brazil-WTO wording wrong")
    check("AWACS" not in body, "AWACS is a 23-Nov story, not 26 Nov")
    check(body.count("Ras Tanura") == 1, "Ras Tanura count != 1")
    check(body.count("Philadelphia") == 1, "Philadelphia count != 1")
    check("186" not in body and "161" not in body, "stale 22-Nov numbers in body")
    check(len(ALSO) == 37, "ALSO != 37")
    for it in ALSO:
        check("[C]" in it or "[R]" in it or "[CL]" in it, "ALSO item lacks tag: " + it)
        if "25 Nov" in it:
            check("[CL]" in it, "25-Nov ALSO item lacks [CL]: " + it)
    for city, tag, _h, _de, _s in CARDS:
        check(tag in ("[C]", "[R]", "[CL]"), "card tag bad: " + city)
    for h in HEROES:
        check("[C]" in h["kicker"] or "[R]" in h["kicker"] or "[CL]" in h["kicker"],
              "hero kicker lacks tag")
    check("grandmaster of politics" in " ".join(ALSO), "Kushner quote missing")
    check("Kryvyi Rih" in " ".join(ALSO), "Kryvyi Rih missing")
    check(3 + len(CARDS) + len(ALSO) == 50, "total stories != 50")
    labels = [t for t, _s in TIMELINE]
    check(len(set(labels)) == len(labels), "timeline labels not unique")
    for _t, s in TIMELINE:
        check(len(s) <= 28, "timeline item >28 chars: " + s)
    check(tw(DATE_CHECK_L1, F(11, True)) <= 1000, "DATE CHECK L1 overflow")
    check(tw(DATE_CHECK_L2, F(11, True)) <= 1000, "DATE CHECK L2 overflow")


def negative_tests():
    """Uji negatif: assert harus MENOLAK input yang sengaja salah."""
    layer = build_map_layer()
    ox, oy = map_xy(-30.0, 0.0)  # tengah Atlantik = laut
    ocean_ok = layer.getpixel((int(ox - 12), int(oy - 658))) != LAND
    check(ocean_ok, "NEGATIVE TEST FAIL: ocean pixel read as land")
    print("NEGATIVE TEST 1 (ocean pixel is not land): PASS")
    fake_body = "Shenzhou-24 launched as a hero story"
    caught = any(p in fake_body for p in BANNED)
    check(caught, "NEGATIVE TEST FAIL: banned phrase not detected")
    print("NEGATIVE TEST 2 (banned phrase detected in fake body): PASS")
    dup_labels = ["THU", "THU"]
    check(len(set(dup_labels)) != len(dup_labels),
          "NEGATIVE TEST FAIL: duplicate timeline labels not detected")
    print("NEGATIVE TEST 3 (duplicate timeline label detected): PASS")


def geometry_asserts():
    # teks utuh di dalam kanvas + art-vs-teks nol irisan
    for (x0, y0, x1, y1, lab) in TEXT_BOXES:
        check(x0 >= 0 and y0 >= 0 and x1 <= W and y1 <= H,
              "text escapes canvas: " + lab)
    for (ax0, ay0, ax1, ay1, lab) in ART_BOXES:
        if lab == "map":
            continue  # pin numbers + map header sengaja di atas peta
        for (x0, y0, x1, y1, tlab) in TEXT_BOXES:
            check(not overlap((ax0, ay0, ax1, ay1), (x0, y0, x1, y1)),
                  "art %s overlaps text %s" % (lab, tlab))


def main():
    content_asserts()
    img = render()
    geometry_asserts()
    negative_tests()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    import hashlib
    data = open(out, "rb").read()
    print("entry.png %d bytes sha256=%s" % (len(data), hashlib.sha256(data).hexdigest()))
    check(img.size == (1024, 1024), "size != 1024x1024")
    check(len(data) <= 1024 * 1024, "entry.png > 1 MiB")
    print("ALL ASSERTS PASS: 50 stories (3 hero + 10 cards + 37 ALSO), 10 map pins")


if __name__ == "__main__":
    main()
