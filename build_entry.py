#!/usr/bin/env python3
"""Draw the news-image-20261128 front page: 100 real stories from
Saturday 28 November 2026, as a dense 1024x1024 newspaper front page.

Deterministic: fixed fonts, fixed layout, no timestamps, no randomness.
Run:  python3 build_entry.py   -> writes entry.png next to this file.
"""
import hashlib
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
MARGIN = 26

PAPER = (247, 244, 236)
INK = (17, 17, 17)
GREY = (74, 74, 74)
RED = (176, 30, 36)
RULE = (17, 17, 17)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/noto/NotoSerif-Italic.ttf"

TAG_COLORS = {
    "AFGHANISTAN": (176, 30, 36),
    "DRONES": (176, 30, 36),
    "GULF": (176, 30, 36),
    "GAZA": (176, 30, 36),
    "AUSTRALIA": (31, 90, 140),
    "TAIWAN": (31, 90, 140),
}

# The six biggest stories: (tag, headline, deck)
BIG = [
    ("AFGHANISTAN",
     "Blast beside Afghan school kills 10",
     "A mining-explosives depot blows up by a school in Asadabad, "
     "Kunar; 110 hurt, mostly children."),
    ("DRONES",
     "Russia claims record 1,246 drones downed",
     "Moscow says 400+ were aimed at the capital; Kyiv offers a "
     "Black Sea ceasefire."),
    ("GULF",
     "Houthi missile shot down over Riyadh",
     "Third weapon type fired at the kingdom in 72 hours; US "
     "disables the Pacific Archer."),
    ("GAZA",
     "Israeli strike kills two MSF staff",
     "Two guards die outside a Gaza City clinic; the charity's "
     "staff killed in Gaza now number 17."),
    ("AUSTRALIA",
     "Conservatives sweep Victoria in landslide",
     "Twelve years of Labor rule end; Jess Wilson set to be first "
     "woman to win the premiership."),
    ("TAIWAN",
     "Taiwan votes as China sends warplanes",
     "Local elections in 22 cities and counties, plus a nuclear "
     "vote, as 33 warplanes circle."),
]

# The rest of the day: (tag, one-line headline). 94 briefs.
BRIEFS = [
    ("GERMANY", "Bundestag passes record €556bn budget"),
    ("MARKETS", "S&P 500 +1.6% to 7,297; Nasdaq +2.3%"),
    ("TRUMP", "Trump calls US GDP figures 'fake'"),
    ("KENYA", "Cult leader guilty of 123 deaths"),
    ("PERU", "Helicopter crash kills eight in VRAEM"),
    ("SPAIN", "Spain votes Sunday; polls put PP ahead"),
    ("ARGENTINA", "Congress bans central bank printing"),
    ("UKRAINE", "Drones sank Russian warship off Libya"),
    ("UN", "Hunger to deepen in 16 countries, UN warns"),
    ("UGANDA", "Africa's first mRNA Ebola vaccine trial"),
    ("SOUTH SUDAN", "Voter registration closes"),
    ("TÜRKIYE", "Erdoğan ratifies Makkah defence treaty"),
    ("EU", "Leaders fail to agree Ukraine funding"),
    ("ZELENSKYY", "Trump-Putin 'friendship' like Hitler's"),
    ("USA", "Two American jets clip wingtips in DC"),
    ("INDIA", "Cyber-scam ring broken up; 164 rescued"),
    ("RUSSIA", "Buckwheat exports banned for six months"),
    ("ITALY", "Niqabs banned in schools"),
    ("N. KOREA", "Kim vows to build more nuclear weapons"),
    ("NATO", "Five allies order 400+ fighting vehicles"),
    ("BLACK FRIDAY", "Shoppers face higher prices"),
    ("MYANMAR", "Airstrike on wedding kills about 20"),
    ("FALKLANDS", "Tribunal rejects bid to halt oil drilling"),
    ("ISRAEL", "Netanyahu offers rotating premiership"),
    ("KUWAIT", "Iranian drone killed two Italians"),
    ("UK", "Energy bills to rise 26% in January"),
    ("OIL", "Brent near $91 as Houthi attacks bite"),
    ("IRAQ", "Baghdad moves to control Kurdish oil"),
    ("WHO", "Measles deaths at historic low — but rising"),
    ("ALBANIA", "Student protests turn violent in Tirana"),
    ("CANADA", "Top court upholds Quebec symbols ban"),
    ("SCIENCE", "Denisovan remains found in south China"),
    ("USA", "Storms cut power; Macy's parade held"),
    ("UK", "Pensions department confirms cyber-attack"),
    ("N. KOREA", "Hackers blamed for $6.3bn crypto haul"),
    ("BRAZIL", "Lula names banker Trabuco finance chief"),
    ("FLOODS", "El Niño floods hit Peru and Ecuador"),
    ("USAF", "Air Force cloud 'hacked', Pentagon denies"),
    ("CANADA", "25 years sought for poison seller Law"),
    ("DR CONGO", "Uganda to pull troops from Lubero"),
    ("ESTONIA", "Estonia to shut Russia border on 1 Dec"),
    ("TÜRKIYE", "Nine detained in Halk TV probe"),
    ("INDIA", "Modi revives seats and women's quota bill"),
    ("SOUTH ASIA", "Millions of wives lack rape protection"),
    ("VENEZUELA", "Ban on opposition holding office to go"),
    ("ROHINGYA", "Hope ICC follows ICJ genocide ruling"),
    ("GERMANY", "Biggest defence spending since Cold War"),
    ("SHANGHAI", "Stocks jump 3.7%; Hang Seng +2.1%"),
    ("SPACE", "Black hole jet imaged in fine detail"),
    ("NASA", "Escapade probes photograph Earth to Mars"),
    ("SKATING", "Malinin sets short-program world record"),
    ("COSTA RICA", "UN rapporteur Albanese barred"),
    ("AUSTRALIA", "Storms flood the east coast"),
    ("CANARIES", "Eight dead found on migrant boat"),
    ("IBIZA", "Tanker with 7,000t diesel capsizes"),
    ("RUSSIA", "Putin unveils nuclear-powered submarine"),
    ("OPENAI", "OpenAI countersues Apple on trade secrets"),
    ("S. KOREA", "Ground broken on major AI data centre"),
    ("MEXICO", "Mexico complains over DEA tip lines"),
    ("SERBIA", "Students nominate chemist for president"),
    ("GUINEA-BISSAU", "Junta delays elections to 2028"),
    ("UK", "Net migration falls to 77,000, 30-year low"),
    ("FRANCE", "S&P cuts France outlook to negative"),
    ("ECB", "Hernández de Cos set to lead ECB"),
    ("TIKTOK", "Berlin, Vienna want EU-owned TikTok"),
    ("N. KOREA", "Pyongyang, Moscow agree joint projects"),
    ("CHINA", "Blockade pushes refiners off Iranian oil"),
    ("IAEA", "Grossi names Russian to key IAEA post"),
    ("CAMBODIA", "Chinese radar seen at Ream naval base"),
    ("PUERTO RICO", "Thousands protest over power rates"),
    ("DENMARK", "PM's Christian-identity remarks spark row"),
    ("PARA HOCKEY", "Canada reach final, 12–0 over GB"),
    ("FOOTBALL", "Matildas win 3–1 in Catley's 150th game"),
    ("RUGBY", "Wales beat Japan 40–10 in London"),
    ("RACING", "Wendigo wins Coral Gold Cup at Newbury"),
    ("MOTOGP", "Bezzecchi wins Valencia sprint"),
    ("FREESKI", "Oldham takes silver at World Cup opener"),
    ("SHORT TRACK", "Canada win relay gold in Shanghai"),
    ("USWNT", "USA qualify for World Cup with 8–0 win"),
    ("MUSIC", "Take That score tenth UK No. 1 album"),
    ("MUSIC", "Soul Train Awards honour Tyla, Chaka Khan"),
    ("OBITUARY", "Irish actor PJ Gallagher dies at 51"),
    ("GAZA", "Chess returns after three years of war"),
    ("JAPAN", "Births rise for first time in 11 years"),
    ("ARGENTINA", "Senate bans gambling advertising"),
    ("MLS", "Columbus knock Inter Miami out of playoffs"),
    ("RUGBY", "Italy edge Fiji 23–21 in London"),
    ("FOOTBALL", "Thiago Silva, 42, extends deal"),
    ("BASEBALL", "Blue Jays sign Taira for $80m"),
    ("FILM", "Saudi action film 7 Dogs opens in China"),
    ("FOOTBALL", "Brentford thrash Man United 4–0"),
    ("FOOTBALL", "Leeds beat Coventry 3–0"),
    ("LEBANON", "UN peacekeepers prepare to leave south"),
    ("POLAND", "Poland signs $300m Palantir AI deal"),
    ("MOTOGP", "Márquez to retire after 2026 season"),
]

MARKETS = ("MARKETS  ·  S&P 500 7,297.49 +1.60%  ·  Nasdaq 24,129.50 +2.31%  ·  "
           "Nikkei 58,711.11 +2.11%  ·  Brent $90.84  ·  Gold $3,668.50  ·  VIX 23.81")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Wrap text to fit width, returning a list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_line(draw, tag, headline, bold, regular, width):
    """Return (tag, headline) shortened with an ellipsis so the whole
    one-line brief fits inside width."""
    sep = " — "
    while headline and (
        draw.textlength(tag, font=bold)
        + draw.textlength(sep, font=regular)
        + draw.textlength(headline, font=regular)
        > width
    ):
        headline = headline[:-1].rstrip()
    if headline and headline != BRIEFS_HEADLINE_ORIG:
        headline = headline.rstrip(" ,;:") + "…"
    return tag, headline


BRIEFS_HEADLINE_ORIG = ""


def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Outer frame.
    d.rectangle([8, 8, W - 9, H - 9], outline=INK, width=2)
    d.rectangle([13, 13, W - 14, H - 14], outline=INK, width=1)

    y = 26
    # Masthead.
    title = "THE WORLD IN ONE DAY"
    tf = font(SERIF_B, 54)
    d.text(((W - d.textlength(title, font=tf)) / 2, y), title,
           font=tf, fill=INK)
    y += 66
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RED, width=3)
    y += 10
    date = "SATURDAY 28 NOVEMBER 2026"
    df = font(SERIF_B, 30)
    d.text(((W - d.textlength(date, font=df)) / 2, y), date,
           font=df, fill=RED)
    y += 42
    total = 6 + len(BRIEFS)
    sub = ("%d stories from a single day around the world — politics · war · "
           "markets · sport · science · culture" % total)
    sf = font(SERIF_I, 14)
    d.text(((W - d.textlength(sub, font=sf)) / 2, y), sub,
           font=sf, fill=GREY)
    y += 26
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=INK, width=2)
    y += 12

    # Big six: 3 columns x 2 rows.
    cols, rows = 3, 2
    gap = 10
    cw = (W - 2 * MARGIN - (cols - 1) * gap) // cols
    ch = 118
    for i, (tag, head, deck) in enumerate(BIG):
        cx = MARGIN + (i % cols) * (cw + gap)
        cy = y + (i // cols) * (ch + gap)
        color = TAG_COLORS.get(tag, RED)
        d.rectangle([cx, cy, cx + cw, cy + 4], fill=color)
        kf = font(SANS_B, 12)
        d.text((cx, cy + 10), tag, font=kf, fill=color)
        hf = font(SERIF_B, 17)
        lines = wrap(d, head, hf, cw)
        if len(lines) > 2:
            hf = font(SERIF_B, 16)
            lines = wrap(d, head, hf, cw)
        lines = lines[:2]
        hy = cy + 30
        for ln in lines:
            d.text((cx, hy), ln, font=hf, fill=INK)
            hy += 21
        df2 = font(SANS, 12)
        dlines = wrap(d, deck, df2, cw)
        if len(dlines) > 2:
            df2 = font(SANS, 11)
            dlines = wrap(d, deck, df2, cw)
        dlines = dlines[:2]
        dy = hy + 2
        for ln in dlines:
            d.text((cx, dy), ln, font=df2, fill=GREY)
            dy += 15
    y += rows * ch + (rows - 1) * gap + 12

    # Markets strip.
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=INK, width=1)
    y += 6
    mf = font(SANS_B, 12)
    d.text((MARGIN, y), MARKETS, font=mf, fill=INK)
    y += 20
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=INK, width=1)
    y += 10

    # Briefs header.
    bh = font(SANS_B, 14)
    header = "THE REST OF THE DAY — %d MORE STORIES" % len(BRIEFS)
    d.text((MARGIN, y), header, font=bh, fill=INK)
    count_note = "%d STORIES IN ALL" % (6 + len(BRIEFS))
    d.text((W - MARGIN - d.textlength(count_note, font=bh), y),
           count_note, font=bh, fill=RED)
    y += 24
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=INK, width=1)
    y += 8

    # Briefs: 3 columns, one line each.
    bcols = 3
    bgap = 16
    bw = (W - 2 * MARGIN - (bcols - 1) * bgap) // bcols
    per_col = (len(BRIEFS) + bcols - 1) // bcols
    line_h = 14
    bf_b = font(SANS_B, 11)
    bf_r = font(SANS, 11)
    for ci in range(bcols):
        chunk = BRIEFS[ci * per_col:(ci + 1) * per_col]
        bx = MARGIN + ci * (bw + bgap)
        by = y
        for tag, head in chunk:
            global BRIEFS_HEADLINE_ORIG
            BRIEFS_HEADLINE_ORIG = head
            tag2, head2 = fit_line(d, tag, head, bf_b, bf_r, bw)
            color = TAG_COLORS.get(tag, (31, 90, 140))
            d.text((bx, by), tag2, font=bf_b, fill=color)
            tx = bx + d.textlength(tag2, font=bf_b)
            d.text((tx, by), " — " + head2, font=bf_r, fill=INK)
            by += line_h
    y += per_col * line_h + 6

    # Footer.
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=INK, width=1)
    y += 6
    ff = font(SANS, 10)
    foot = ("Sources: AP · Reuters · BBC · AFP · The Guardian · Al Jazeera · "
            "SCMP · UPI — every event reported on Saturday 28 November 2026.")
    d.text((MARGIN, y), foot, font=ff, fill=GREY)
    assert y + 14 <= H - MARGIN, "layout overflow: y=%d" % y

    img.save(OUT, format="PNG", optimize=True, compress_level=9)
    data = open(OUT, "rb").read()
    print("stories: %d (6 big + %d briefs)" % (6 + len(BRIEFS), len(BRIEFS)))
    print("size: %dx%d  bytes: %d  sha256: %s"
          % (W, H, len(data), hashlib.sha256(data).hexdigest()))


if __name__ == "__main__":
    draw()
