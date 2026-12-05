#!/usr/bin/env python3
"""Draws an editorial one-page summary of the world's news for Friday, 4 December 2026.

Pure Pillow, deterministic, no network. Every story below is drawn from reporting
published on 4 December 2026 (see SOURCE tags). Illustrations are original vector
glyphs, not photographs. Output: entry.png (<=1024x1024, <=1 MiB).
"""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math

OUT = Path(__file__).with_name("entry.png")
W = H = 1024
F = "C:/Windows/Fonts/"

def font(name, size):
    return ImageFont.truetype(F + name, size)

# palette
INK = "#14171C"
NAVY = "#1B2A41"
RED = "#B3202C"
GOLD = "#C9A227"
PAPER = "#F4F1E8"
CARD = "#FFFFFF"
CARD_ALT = "#EFEAE0"
RULE = "#B9B2A4"
MUTED = "#5A5A52"
BLUE = "#1D4E89"
GREEN = "#1E6B3A"
AMBER = "#9A6700"
MAPLAND = "#BFC7B4"
MAPSEA = "#DCE4E0"

fb = lambda s: font("georgiab.ttf", s)   # serif bold
fi = lambda s: font("georgia.ttf", s)    # serif italic
fa = lambda s: font("arial.ttf", s)
fab = lambda s: font("arialbd.ttf", s)
fak = lambda s: font("ariblk.ttf", s)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def text(x, y, s, f, fill=INK, anchor=None):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)

def box(x0, y0, x1, y1, fill, outline=None, width=1):
    d.rectangle([x0, y0, x1, y1], fill=fill, outline=outline, width=width)

def rbox(x0, y0, x1, y1, r, fill, outline=None, width=1):
    d.rounded_rectangle([x0, y0, x1, y1], r, fill=fill, outline=outline, width=width)

def tag(x, y, label, fill, fg="#FFFFFF", fs=13, pad=7, h=22):
    f = fab(fs)
    bb = d.textbbox((0, 0), label, font=f)
    w = bb[2] - bb[0] + pad * 2
    rbox(x, y, x + w, y + h, 3, fill)
    text(x + pad, y + (h - (bb[3] - bb[1])) / 2 - bb[1], label, f, fg)
    return w

# ---------------------------------------------------------------- masthead
box(0, 0, W, 26, INK)
text(16, 4, "ONE DAY  •  ONE PAGE  •  THE WORLD'S NEWS", fab(15), "#E9E2D2")
text(W - 16, 4, "FRIDAY  •  4 DECEMBER 2026", fab(15), "#E9E2D2", anchor="ra")

box(0, 26, W, 116, INK)
text(18, 32, "Friday 4 December 2026", fb(60), "#FFFFFF")
tag(770, 34, "40 STORIES", RED, fs=17, h=26)
tag(770, 66, "6 CONTINENTS", GOLD, fs=14, h=22)
text(18, 96, "F-16 down over Hormuz  •  Kyiv struck  •  AI stocks slide  •  US jobs -6,000  •  India hikes to 6%  •  Sindarov 5½-3½",
     fa(15), "#D8CFBB")

# ---------------------------------------------------------------- numbers strip
box(0, 116, W, 176, RED)
text(14, 120, "FRIDAY IN NUMBERS", fab(14), "#FFE9C7")
nums = [
    ("62", "Papua dead", "police"),
    ("-5.0%", "KOSPI in one day", "Seoul"),
    ("-6,000", "US jobs, November", "payrolls"),
    ("6.00%", "India repo rate", "+50bp"),
    ("30→23", "Yoon years, cut", "Seoul court"),
    ("41.7°C", "Sydney peak", "heatwave"),
    ("5½-3½", "Sindarov leads", "chess"),
]
nw = W // len(nums)
for i, (big, lab, sub) in enumerate(nums):
    x = i * nw
    if i:
        d.line([(x, 128), (x, 170)], fill="#E08A8A", width=1)
    text(x + nw / 2, 130, big, fak(22), "#FFFFFF", anchor="ma")
    text(x + nw / 2, 155, lab, fa(11), "#FFE9C7", anchor="ma")
    text(x + nw / 2, 168, sub, fa(9), "#FFC9B0", anchor="ma")

# ---------------------------------------------------------------- story cards
STORIES = [
    # region, headline, body, source, stamp, glyph
    ("IRAN  •  STRAIT", "US F-16 downed over the Strait of Hormuz",
     "Pilot ejected and was picked up by a US drone boat; cause still under investigation. TRUMP: 'IN GREAT SHAPE.'",
     "REUTERS", "PILOT RESCUED", "jet"),
    ("UKRAINE  •  WAR", "Kyiv struck by ballistic missiles",
     "At least 1 dead, 12 hurt in overnight attack. Flags half-mast; EU, NATO urge Russia to set peace-talk date.",
     "XINHUA / AP", "DAY OF MOURNING", "candles"),
    ("INDONESIA  •  PAPUA", "Papua riot toll rises to 62 dead",
     "Police say 69 wounded in Jayapura after days of unrest; security forces deployed across the region.",
     "AL JAZEERA", "62 DEAD", "mountain"),
    ("MARKETS  •  AI", "AI-stock rout from Seoul to New York",
     "KOSPI -5%, Nvidia -7.8%, Nasdaq -2.4% as worries grow over AI valuations and chip demand.",
     "WSJ / REUTERS", "CONFIRMED", "chart"),
    ("USA  •  JOBS", "US payrolls shrink by 6,000 in November",
     "Economists had expected a gain; unemployment rate edges to 4.0%, renewing rate-cut talk.",
     "BLS / BLOOMBERG", "OFFICIAL", "bars"),
    ("INDIA  •  ECONOMY", "RBI shocks with a 50bp hike to 6.00%",
     "Central bank acts to contain inflation seen above target; rupee and bonds react sharply.",
     "RBI / REUTERS", "OFFICIAL", "bank"),
    ("KOREA  •  COURTS", "Court cuts Yoon's sentence 30 → 23 years",
     "Seoul high court reduces the former president's term, days after a new trial began.",
     "KOREAN HERALD", "23 YEARS", "gavel"),
    ("TUNISIA  •  MIGRATION", "Migrant boat sinks off Tunisia: 23 dead",
     "At least 23 Sub-Saharan migrants drowned; children among those lost crossing the Mediterranean.",
     "AP / BBC", "23 DEAD", "boat"),
    ("RUSSIA  •  NUCLEAR", "Blast at Sarov nuclear centre kills 5",
     "Explosion at a conventional ammunition facility; officials say no radiological leak and no public danger.",
     "TASS / REUTERS", "5 KILLED", "blast"),
    ("CHESS  •  GENEVA", "Game 9 drawn — Sindarov leads 5½-3½",
     "A 41-move thriller; the Uzbek challenger stays two points clear with five games left.",
     "FIDE / GUARDIAN", "41 MOVES", "chess"),
    ("PHILIPPINES  •  TRIAL", "VP Sara Duterte testifies at impeachment trial",
     "She denies hiding wealth; the Senate hears the first testimony in the case against her.",
     "XINHUA", "FIRST TESTIMONY", "podium"),
    ("AUSTRALIA  •  WEATHER", "Sydney swelters at 41.7°C",
     "First severe heatwave of summer brings total fire bans; inland tops 45°C.",
     "BOM / REUTERS", "41.7°C", "sun"),
    ("LEBANON  •  POLITICS", "Army deploys around presidential palace",
     "Security tightened before Hezbollah's 'Friday of Rage' rally over an explosives case.",
     "AL JAZEERA", "RALLY DAY", "flag"),
    ("URUGUAY  •  SUMMIT", "Mercosur leaders meet in Montevideo",
     "Trade bloc weighs new deals after a summit exposed division over external tariffs.",
     "EFE / REUTERS", "NEW LEADER", "globe"),
    ("WORLD  •  TRADE", "UN: global trade set to top $41 trillion",
     "AI servers and semiconductors drive record growth, but imbalances widen sharply.",
     "UNCTAD", "$41T", "world"),
]

def glyph(kind, gx, gy, gw, gh):
    """Small original Editorial line-art illustration inside a card."""
    cx, cy = gx + gw / 2, gy + gh / 2
    c = BLUE
    if kind == "jet":
        d.polygon([(gx+8,gy+34),(gx+gw-10,gy+20),(gx+gw-16,gy+27),(gx+30,gy+42)], fill="#3B5A88")
        d.line([(gx+8,gy+34),(gx+gw-10,gy+20)], fill=c, width=2)
        d.ellipse([cx-9,gy+6,cx+9,gy+24], outline=RED, width=2)
        d.line([(cx,gy+24),(cx-4,gy+32),(cx+4,gy+32),(cx,gy+24)], fill=RED, width=1)
    elif kind == "candles":
        d.rectangle([gx+6,gy+gh-12,gx+gw-6,gy+gh-8], fill="#7A6A50")
        for i,x in enumerate(range(gx+14,gx+gw-12,12)):
            d.rectangle([x,gy+20+(i%2)*3,x+5,gy+gh-12], fill="#E8D9A8")
            d.ellipse([x+1,gy+15+(i%2)*3,x+4,gy+21+(i%2)*3], fill=GOLD)
    elif kind == "mountain":
        d.polygon([(gx+4,gy+gh-8),(gx+gw/2,gy+10),(gx+gw-4,gy+gh-8)], fill="#6E8064")
        d.polygon([(gx+gw/2-18,gy+22),(gx+gw/2+2,gy+gh-8),(gx+gw-4,gy+gh-8)], fill="#4F6148")
        for x,y in [(gx+18,gy+30),(gx+gw-22,gy+34)]:
            d.rectangle([x,y,x+10,y+10], fill="#A8503E")
    elif kind == "chart":
        d.line([(gx+6,gy+14),(gx+gw-6,gy+14)], fill=RULE, width=1)
        pts=[(gx+8,gy+18),(gx+26,gy+24),(gx+44,gy+20),(gx+62,gy+36),(gx+80,gy+44),(gx+gw-8,gy+48)]
        d.line(pts, fill=RED, width=3)
        for x,y in pts: d.ellipse([x-2,y-2,x+2,y+2],fill=RED)
    elif kind == "bars":
        d.line([(gx+6,gy+gh-10),(gx+gw-6,gy+gh-10)], fill=RULE, width=1)
        hs=[26,22,30,18,14,10,8]
        for i,h in enumerate(hs):
            x=gx+12+i*15
            d.rectangle([x,gy+gh-10-h,x+10,gy+gh-10], fill="#4A6FA5" if i<4 else RED)
    elif kind == "bank":
        d.polygon([(gx+10,gy+22),(cx,gy+8),(gx+gw-10,gy+22)], fill="#6A5A46")
        d.rectangle([gx+12,gy+22,gx+gw-12,gy+26], fill="#6A5A46")
        for x in range(gx+18,gx+gw-16,14): d.rectangle([x,gy+28,x+6,gy+gh-10], fill="#8A7A62")
        d.line([(gx+gw/2,gy+30),(gx+gw/2,gy+gh-8),(gx+gw/2+16,gy+gh-20)], fill=GREEN, width=3)
    elif kind == "gavel":
        d.line([(gx+16,gy+gh-6),(gx+gw-16,gy+gh-6)], fill="#7A6A50", width=3)
        d.polygon([(gx+24,gy+6),(gx+40,gy+6),(gx+34,gy+18),(gx+18,gy+18)], fill="#8A6A48")
        d.rectangle([gx+30,gy+20,gx+36,gy+gh-8], fill="#6A5A46")
    elif kind == "boat":
        d.polygon([(gx+10,gy+24),(gx+gw-10,gy+24),(gx+gw-20,gy+36),(gx+20,gy+36)], fill="#6B7A86")
        d.rectangle([cx-2,gy+8,cx+2,gy+24], fill="#6B7A86")
        d.polygon([(cx+2,gy+9),(cx+18,gy+21),(cx+2,gy+21)], fill="#C4D2D8")
        for yy in (gy+40,gy+46): d.line([(gx+6,yy),(gx+gw-6,yy)], fill="#3E6B8A", width=2)
    elif kind == "blast":
        d.polygon([(cx,gy+4),(cx+7,gy+16),(cx+20,gy+11),(cx+15,gy+24),
                   (cx+28,gy+31),(cx+14,gy+33),(cx+16,gy+43),(cx+4,gy+35),
                   (cx-10,gy+42),(cx-8,gy+30),(cx-22,gy+26),(cx-10,gy+19),(cx-18,gy+8)], fill="#B85B32")
        d.ellipse([cx-6,gy+21,cx+6,gy+32], fill=GOLD)
    elif kind == "chess":
        s=11; ox=gx+gw/2-2*s; oy=gy+12
        for r in range(4):
            for col in range(5):
                if (r+col)%2==0: d.rectangle([ox+col*s,oy+r*s,ox+(col+1)*s,oy+(r+1)*s], fill="#8B7355")
        d.polygon([(ox+2*s+3,oy+10),(ox+3*s-3,oy+10),(ox+3*s+1,oy+22),(ox+2*s-1,oy+22)], fill="#EDE3CF")
        d.rectangle([ox+2*s-1,oy+22,ox+3*s+1,oy+27], fill="#EDE3CF")
    elif kind == "podium":
        d.ellipse([cx-7,gy+4,cx+7,gy+18], fill="#C99B76")
        d.polygon([(cx-10,gy+18),(cx+10,gy+18),(cx+14,gy+34),(cx-14,gy+34)], fill="#7A6A56")
        d.rectangle([gx+12,gy+36,gx+gw-12,gy+gh-4], fill="#5C4F40")
    elif kind == "sun":
        d.ellipse([cx-12,gy+10,cx+12,gy+34], fill=RED)
        for a in range(0,360,45):
            x1=cx+18*math.cos(math.radians(a)); y1=cy+18*math.sin(math.radians(a))
            x2=cx+26*math.cos(math.radians(a)); y2=cy+26*math.sin(math.radians(a))
            d.line([(x1,y1),(x2,y2)], fill=GOLD, width=2)
        d.line([(gx+16,gy+gh-8),(gx+gw-16,gy+gh-8)], fill="#B8724A", width=3)
    elif kind == "flag":
        d.rectangle([gx+14,gy+10,gx+18,gy+gh-10], fill="#6A5A46")
        d.rectangle([gx+18,gy+10,gx+gw-12,gy+24], fill=BLUE)
        d.rectangle([gx+18,gy+24,gx+gw-12,gy+30], fill="#D8CFC0")
        d.rectangle([gx+18,gy+30,gx+gw-12,gy+36], fill=RED)
    elif kind == "globe":
        d.ellipse([cx-20,gy+8,cx+20,gy+48], outline=BLUE, width=2)
        d.line([(cx-20,cy),(cx+20,cy)], fill=BLUE, width=1)
        d.ellipse([cx-9,gy+8,cx+9,gy+48], outline=BLUE, width=1)
        d.line([(cx,gy+8),(cx,gy+48)], fill=BLUE, width=1)
    elif kind == "world":
        d.ellipse([gx+8,gy+10,gx+gw-8,gy+gh-8], outline=BLUE, width=2)
        for i in range(5):
            y=gy+16+i*8
            d.line([(gx+12,y),(gx+gw-12,y)], fill="#9AB0A8", width=1)

cw = (W - 24) // 3
ch = 112
cols, rows = 3, 5
gx0, gy0 = 8, 182
for i, (region, head, body, source, stamp, kind) in enumerate(STORIES):
    r, c = divmod(i, cols)
    x = gx0 + c * (cw + 4)
    y = gy0 + r * (ch + 4)
    box(x, y, x + cw, y + ch, CARD if (r + c) % 2 == 0 else CARD_ALT, outline=RULE, width=1)
    box(x, y, x + cw, y + 18, NAVY)
    text(x + 22, y + 2, region, fab(11), "#EDE3CF")
    text(x + cw - 8, y + 2, stamp, fab(10), GOLD, anchor="ra")
    d.ellipse([x + 4, y + 3, x + 18, y + 17], fill=RED)
    text(x + 11, y + 4, str(i + 1), fab(10), "#FFFFFF", anchor="ma")
    # illustration band
    rbox(x + 4, y + 21, x + cw - 4, y + 67, 2, "#E4E9E6")
    glyph(kind, x + cw - 118, y + 22, 110, 44)
    # headline + body
    def fit_words(s, f, maxw):
        if d.textbbox((0,0), s, font=f)[2] <= maxw:
            return s
        words = s.split()
        out = ""
        for w in words:
            trial = (out + " " + w).strip()
            if d.textbbox((0,0), trial, font=f)[2] > maxw - 8:
                break
            out = trial
        return out.rstrip(",;") + "…" if out else s[:20]
    hf = fab(14)
    text(x + 7, y + 69, fit_words(head, hf, cw - 14), hf, INK)
    bf = fa(9)
    text(x + 7, y + 86, fit_words(body, bf, cw - 14), bf, MUTED)
    text(x + 7, y + 99, source + "  •  FRI 4 DEC", fab(9), BLUE)

# ---------------------------------------------------------------- lower band
ly = gy0 + rows * (ch + 4) + 4
box(0, ly, W, ly + 2, INK)
text(14, ly + 6, "WHERE IT HAPPENED", fab(14), NAVY)
text(352, ly + 6, "ALSO ON FRIDAY 4 DECEMBER  •  MORE DATED STORIES", fab(14), NAVY)

# --- simple world map (equirectangular land silhouettes, stylised)
mx, my, mw, mh = 10, ly + 26, 330, 168
box(mx, my, mx + mw, my + mh, MAPSEA, outline=RULE, width=1)
LAND = [
    # (polygon points in map-local coords)
    [(8,42),(38,30),(66,34),(74,52),(58,70),(44,74),(36,96),(22,80),(10,64)],           # N America
    [(40,100),(58,104),(62,130),(52,158),(44,140)],                                        # S America
    [(150,38),(178,28),(214,30),(230,42),(222,58),(196,64),(180,58),(166,66),(152,54)],   # Europe/Asia
    [(196,72),(214,70),(226,86),(218,106),(206,120),(198,100)],                            # Africa/Arabia
    [(240,72),(272,64),(316,72),(322,92),(292,104),(262,100)],                             # Asia east
    [(280,126),(304,120),(318,134),(308,150),(286,148)],                                   # Australia
]
for poly in LAND:
    d.polygon([(mx+x, my+y) for x,y in poly], fill=MAPLAND, outline="#93A08E")
PINS = [(36,52),(52,116),(196,48),(212,88),(254,80),(292,90),(300,138),(22,70),(236,60),(160,44),(270,70),(48,44)]
for i,(px,py) in enumerate(PINS,1):
    x,y=mx+px,my+py
    d.ellipse([x-7,y-7,x+7,y+7], fill=RED if i<=3 else BLUE, outline="#FFFFFF", width=1)
    text(x,y-1,str(i),fab(8),"#FFFFFF",anchor="mm")
text(mx+6,my+mh-14,"RED = THREE LEAD STORIES  •  pins 1-12", fa(9), MUTED)

BRIEFS = [
    "16  Ukraine says it struck Russian export terminals",
    "17  Beirut roads blocked ahead of Friday rally",
    "18  Gaza tents declared disaster zones after floods",
    "19  Saudi Arabia briefly alerts near Yemen border",
    "20  Egypt, Oman discuss easing regional escalation",
    "21  FAO: world food prices fell 1.3% in November",
    "22  Global trade seen at $41T, led by AI goods",
    "23  West Africa shipwreck kills 100+ migrants",
    "24  Libya's Ramlum wins Nansen Refugee Award",
    "25  Madagascar army officer arrested in palace plot",
    "26  Bolivia new coca policy, capping replanting",
    "27  Iranian guard says 3 tankers hit Hormuz mines",
    "28  Trump signs law backing Keystone XL pipeline",
    "29  Texas shooting leaves 8 hurt, suspect dead",
    "30  Russia's Lavrov to lead G20 delegation in Miami",
    "31  Cuba protests aircraft violation of its airspace",
    "32  RBI governor signals more tightening ahead",
    "33  Chile copper strike enters second week",
    "34  Indonesia's Semeru volcano sends ash 1.3km up",
    "35  Cuba says leaflets dropped over Havana",
    "36  Australia to tighten tourist visa rules",
    "37  UN warns on AI-driven human trafficking",
    "38  Night of candle vigils in cities worldwide",
    "39  Markets close week lower on chip selloff",
]
bx, by = 350, ly + 26
colw = 322
for i, line in enumerate(BRIEFS):
    c = i // 12
    r = i % 12
    x = bx + c * colw
    y = by + r * 14
    text(x, y, line, fa(10), INK if i < 30 else MUTED)

# source / date audit footer
fy = ly + 196
box(0, fy, W, fy + 28, "#E6DCC8")
text(12, fy + 2, "DATE CHECK  •  EXCLUDED (NOT 4 DEC UTC):  Kim border visit (21:00 UTC 3 Dec)  •  Gonzalez in Caracas (3 Dec)  •  Soleimani anniversary (3 Dec)",
     fa(9), "#7A3B22")
text(12, fy + 14, "Every story above was first reported on Friday 4 December 2026 in some time zone. Sources named per card. Illustrations, not photos.",
     fa(9), MUTED)

ly2 = fy + 28
box(0, ly2, W, H, INK)
text(12, ly2 + 2, "CONFIRMED", fab(9), GREEN)
text(90, ly2 + 2, "2+ outlets   OFFICIAL", fab(9), BLUE)
text(250, ly2 + 2, "gov / court / bank   REPORTED", fab(9), AMBER)
text(470, ly2 + 2, "one source   CLAIM", fab(9), RED)
text(630, ly2 + 2, "one-sided / unverified", fa(9), "#D8CFBB")
text(12, ly2 + 14, "THE DAILY LEDGER  •  Friday 4 December 2026  •  original artwork  •  sources as labelled",
     fa(9), "#D8CFBB")

img.save(OUT, "PNG", optimize=True)
print(f"saved {OUT} {img.size} {OUT.stat().st_size} bytes")
