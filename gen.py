#!/usr/bin/env python3
"""Fern Ledger Six - Friday 4 December 2026 front page, 1024x1024."""
from PIL import Image, ImageDraw, ImageFont
import textwrap, os

W = H = 1024
FERN = (24, 68, 48); FERN2 = (38, 102, 70); MOSS = (92, 140, 96)
CREAM = (248, 243, 226); PAPER = (255, 251, 238); INK = (22, 30, 28)
AMBER = (232, 164, 32); NAVY = (18, 38, 78); RUST = (176, 62, 34)
TEAL = (16, 96, 104); GREY = (86, 92, 88); LINE = (196, 188, 164)
WHITE = (255, 255, 255); DARK = (14, 34, 30); DARK2 = (20, 52, 44)

FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    try: return ImageFont.truetype(FD + name, int(round(size)))
    except Exception: return ImageFont.load_default()
def sans(s, bold=False, cond=False):
    if cond: return F("DejaVuSansCondensed-Bold.ttf" if bold else "DejaVuSansCondensed.ttf", s)
    return F("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf", s)
def serif(s, bold=False):
    return F("DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf", s)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def rect(x, y, x2, y2, fill, outline=None, width=1, r=0):
    if r: d.rounded_rectangle([x, y, x2, y2], radius=r, fill=fill, outline=outline, width=width)
    else: d.rectangle([x, y, x2, y2], fill=fill, outline=outline, width=width)

def tw(text, font):
    b = d.textbbox((0, 0), text, font=font); return b[2] - b[0]

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if tw(t, font) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def para(x, y, text, font, maxw, fill=INK, lh=None, maxlines=99):
    lh = lh or int(font.size * 1.18)
    lines = wrap(text, font, maxw)[:maxlines]
    for i, ln in enumerate(lines): d.text((x, y + i * lh), ln, font=font, fill=fill)
    return y + len(lines) * lh, len(lines)

def chip(x, y, text, bg, fg=WHITE, size=10):
    f = sans(size, True, True); w_ = tw(text, f) + 10
    rect(x, y, x + w_, y + size + 7, bg, r=3)
    d.text((x + 5, y + 3), text, font=f, fill=fg)
    return x + w_

# ---------- data: 13 lead stories (pool-verified, Fri 4 Dec 2026) ----------
# num, kicker, headline, body, source, status, accent, scene
CARDS = {
1: ("INDONESIA · PAPUA", "62 dead in Papua, 2 in Kendari; 64 in all",
    "Police announced Friday: 69 injured, 11,111 displaced; Wamena alone 39 dead. Main unrest was 1-2 Dec, not Friday.",
    "Reuters · AP", "OFFICIAL", RUST, "mount"),
2: ("RUSSIA · SAROV", "5 killed at Sarov arms centre",
    "Thu night 3 Dec, disclosed Friday. Gunpowder self-detonated in conventional ammo unit; radiation normal. Not nuclear.",
    "Reuters · AP", "OFFICIAL", NAVY, "burst"),
3: ("UKRAINE · WAR", "Kyiv says it hit Sverdlov explosives plant",
    "Strike overnight into Friday on Dzerzhinsk, Nizhny Novgorod; Arsenal No.53 GRAU also targeted. Governor: two industrial sites damaged by Ukrainian drones.",
    "Reuters · Ukraine GS", "REPORTED", TEAL, "burst"),
4: ("GAZA · AID", "Displacement sites are 'disaster zones'",
    "Winter Emergency Committee said Friday; urges move to higher ground. 22,500 tents flooded/damaged was announced Thu; 5-year-old drowned Wed in Khan Younis.",
    "Anadolu · ANTARA", "REPORTED", RUST, "tent"),
5: ("IRAN · HORMUZ", "IRGC: 3 tankers hit mines, burned",
    "Claimed Friday: two north of Khasab, one near Musandam. No names/casualties; unverified. Not the 1/3 Dec claims.",
    "AP · Arab News", "CLAIM", AMBER, "ship"),
6: ("RUSSIA · UK/FRANCE", "Burnham-Macron transcript row deepens",
    "UK envoy Nigel Casey told Russia's MFA Friday the transcript is fake; France summoned a senior Russian official in Paris. Alleged call was 16 Oct.",
    "Reuters · AP", "CONFIRMED", NAVY, "phone"),
7: ("UNITED STATES · JOBS", "Payrolls fall 6,000 in November",
    "Released Friday vs Reuters forecast +90,000. Jobless rate fell 4.1% to 4.0% as labour force shrank. October revised to +144,000.",
    "Reuters · BLS", "OFFICIAL", FERN2, "chart"),
8: ("INDIA · RATES", "RBI hikes repo rate 50bp to 6.00%",
    "Friday move from 5.50%, MPC vote 5-1. October retail inflation 6.09%, above 6% tolerance ceiling; stance stays 'calibrated tightening'.",
    "RBI · Reuters", "OFFICIAL", AMBER, "chart"),
9: ("MARKETS · CRYPTO", "Bitcoin tests $50,000, near $51,100",
    "Friday snapshot, lowest since Aug 2024 (CoinDesk) - not a close. US spot Bitcoin ETFs lost $715.6m on Thursday.",
    "CoinDesk · Reuters", "TODAY", NAVY, "coin"),
10: ("TECH · OPENAI", "OpenAI revenue ~$50bn, flat 2 months",
    "WSJ Friday: annualised to end-Nov, ~20% below Q4 target. AI/chip shares pressured; Nvidia -~4% early.",
    "WSJ · Investopedia", "REPORTED", TEAL, "chip"),
11: ("SOUTH KOREA · COURTS", "Yoon: 30 years cut to 23",
    "Seoul appeals court Friday, drone-to-North case tied to 2024 martial-law pretext. Kim Yong-hyun also 23 years; Yeo In-hyung 10 years.",
    "Reuters · Yonhap", "CONFIRMED", NAVY, "gavel"),
12: ("NORTH KOREA · SUB", "First nuclear sub exterior nearing done",
    "S. Korean intel disclosed Friday: 8,700-ton boat in final build stage. Reactor fit and sailing date unclear.",
    "Reuters · Yonhap", "REPORTED", TEAL, "sub"),
13: ("SAUDI ARABIA · HOUTHI", "Cruise missile to Riyadh intercepted",
    "Saudi air defence Friday, second straight night. Debris injuring four people was Thursday, not Friday.",
    "Al Jazeera · SPA", "REPORTED", RUST, "shield"),
}
ORDER = [7, 1, 12, 4, 9, 3, 13, 6, 2, 11, 5, 10, 8]  # deterministic ledger shuffle

ALSO = [
(14, "OECD lifts world growth to 3.2% in 2026, 3.3% in 2027-28, published Fri", "OECD·Reuters"),
(15, "EU anti-subsidy duties: China tyres 23.89-24.01%, thermal paper 28.8-70.5%, 5 yrs", "Reuters·MLex"),
(16, "Mercosur leaders meet Montevideo Fri amid Milei-Lula tension, trade row", "Reuters·CNA"),
(17, "Abby Choi ex-husband + 2 ex-in-laws guilty Fri in Hong Kong, life jail", "AP·BBC"),
(18, "Ethiopia parliament Fri: constitution effective 8 Dec; passed Thu", "Abay/Fana·EBC"),
(19, "France + UK lead Paris talks Fri, ~40 states, on Russia 'shadow fleet'", "Reuters·Le Monde"),
(20, "Estonia FM Tsahkna warns Fri: Baltic Sea closed to Russia if it attacks EU/NATO", "RND·DW"),
(21, "Kyiv mayor declares Fri day of mourning; city at times 700MW of 1,600MW need", "Reuters·SRN"),
(22, "Bodies of 4 Syrian officers reach Damascus Fri; died Thu in Saudi Arabia", "SANA·MEE"),
(23, "Trump Fri: Putin unlikely at G20 Florida 14-15 Dec; Russia sends senior official", "AP·NY Post"),
(24, "John Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs + $2.25m fine", "Reuters·AP"),
(25, "Japan weighs 5-yr defence budget ~JPY70tn ($439bn) vs JPY43tn plan", "Reuters·TU"),
(26, "France Fri backs EU authorisation of Tesla assisted driving; vote 15 Dec", "Reuters·CB"),
(27, "Six EU public banks plan EUR500m+ defence funds, possible 2027", "Reuters·Euronext"),
(28, "Tesla starts assisted-driving upgrade to some China models Fri; live in 2-6 wks", "Reuters·CNC"),
(29, "Kioxia files draft US listing Fri; buyback up to 25% of shares, JPY2.2tn", "Reuters·Morningstar"),
(30, "AirAsia Fri: mandatory carbon surcharge RM2-RM15, intl flights from 15 Jan", "Reuters·AFP"),
(31, "Sensex closes Fri +429.57 (+0.52%) at 83,796.94; Nifty +50.40 to 25,698.90", "HBL·TradeBrains"),
(32, "Europe opens weaker Fri: STOXX 600 -0.25% to 654.91 at 08:00 GMT", "Reuters·Sharecast"),
(33, "Brent ~$93, gold ~$3,735/oz in Fri snapshot amid US-Iran tension", "Moneycontrol·HBL"),
(34, "Verstappen fastest Abu Dhabi FP1 Fri 1:26.381; Leclerc +0.254, Hamilton +0.292", "BBC·F1i"),
(35, "Real Madrid Fri extend captain Fede Valverde contract to 30 June 2031", "Real Madrid·Reuters"),
(36, "Andhra chase 204/5, beat Punjab 203/8 by 5 wkts, first SMAT final Fri", "IANS·UniqueScores"),
(37, "BCCI Fri: KL Rahul India ODI vice-captain v Sri Lanka, replaces Iyer", "Reuters·ESPNcricinfo"),
(38, "Captain Amarinder Singh quits BJP, rejoins Congress Fri after five years", "HBL·Devdiscourse"),
(39, "Esther Muthoni back in Kenya Fri with baby; lashing verdict voided", "People Daily·PS office"),
(40, "M5.3 quake 12:47 UTC Fri, 113km NW of Lata, Solomon Islands, depth 10km", "USGS·EarthAlerts"),
(41, "Baroda beat Vidarbha by 7 wkts, 167/3 chasing 162 Fri; final v Andhra Sun", "Hollywoodbets·TWN"),
]

RAIL_X = 950  # timeline rail starts here
# ---------- ALSO block on top, two dark columns ----------
rect(0, 0, RAIL_X, 226, DARK)
rect(0, 0, RAIL_X, 4, AMBER)
d.text((10, 7), "ALSO FRIDAY  ·  14-41  ·  28 MORE STORIES, TWO SOURCES EACH", font=sans(15, True, True), fill=AMBER)
d.text((700, 8), "FERN LEDGER SIX", font=sans(13, True, True), fill=(170, 210, 180))
colw = (RAIL_X - 30) // 2
for idx, (num, text, src) in enumerate(ALSO):
    col = 0 if idx < 14 else 1
    row = idx % 14
    x = 10 + col * (colw + 10); y = 30 + row * 14
    if row % 2 == 0: rect(x - 3, y - 1, x + colw + 3, y + 13, DARK2)
    rect(x, y + 1, x + 17, y + 12, AMBER, r=3)
    nf = sans(8, True, True); d.text((x + 8.5 - tw(str(num), nf) / 2, y + 2), str(num), font=nf, fill=DARK)
    sf = sans(8.5, True, True)
    src = src.replace("·", " / ")
    tf = sans(10.5, False, True)
    # shrink to fit one line beside its source, never truncate or overlap
    size = 10.5
    while tw(text, tf) > colw - 28 - tw(src, sf) and size > 6.5:
        size -= 0.5; tf = sans(size, False, True)
    d.text((x + 20, y + 1), text, font=tf, fill=CREAM)
    d.text((x + colw - tw(src, sf), y + 2), src, font=sf, fill=(150, 200, 165))
d.line([RAIL_X // 2, 28, RAIL_X // 2, 222], fill=(60, 100, 80), width=1)

# ---------- ticker under ALSO ----------
rect(0, 226, RAIL_X, 250, NAVY)
tick = "PAPUA 62+2=64 DEAD · 69 HURT · 11,111 DISPLACED   |   US PAYROLLS -6,000   |   RBI 6.00%   |   BTC ~$51,100   |   BRENT ~$93   |   GOLD ~$3,735   |   HORMUZ: IRGC CLAIM, UNVERIFIED"
tf = sans(13, True, True)
while tw(tick, tf) > RAIL_X - 16: tf = sans(tf.size - 1, True, True)
d.text(((RAIL_X - tw(tick, tf)) / 2, 231), tick, font=tf, fill=AMBER)

# ---------- mini scenes ----------
def scene(kind, x, y, w_, h_, acc):
    rect(x, y, x + w_, y + h_, (233, 238, 220))
    cx, cy = x + w_ // 2, y + h_ // 2
    if kind == "mount":
        d.polygon([(x+6,y+h_-4),(cx-14,y+5),(cx+8,y+h_-4)], fill=FERN2)
        d.polygon([(cx-8,y+h_-4),(cx+20,y+9),(x+w_-6,y+h_-4)], fill=MOSS)
        d.ellipse([x+w_-30,y+4,x+w_-16,y+18], fill=AMBER)
    elif kind == "burst":
        for a in range(0, 360, 30):
            import math; r1, r2 = 6, min(w_, h_)//2 - 3
            d.line([cx+r1*math.cos(math.radians(a)), cy+r1*math.sin(math.radians(a)),
                    cx+r2*math.cos(math.radians(a)), cy+r2*math.sin(math.radians(a))], fill=acc, width=3)
        d.ellipse([cx-8, cy-8, cx+8, cy+8], fill=AMBER, outline=acc, width=2)
    elif kind == "tent":
        d.polygon([(cx-30,y+h_-5),(cx,y+6),(cx+30,y+h_-5)], fill=acc)
        d.polygon([(cx-10,y+h_-5),(cx,y+16),(cx+10,y+h_-5)], fill=CREAM)
        d.line([x+4,y+h_-5,x+w_-4,y+h_-5], fill=TEAL, width=3)
    elif kind == "ship":
        d.polygon([(cx-34,cy+6),(cx+34,cy+6),(cx+24,cy+18),(cx-24,cy+18)], fill=NAVY)
        rect(cx-20, cy-10, cx+14, cy+6, RUST); rect(cx+16, cy-16, cx+24, cy+6, GREY)
        for i in range(3): d.arc([x+8+i*30, y+h_-14, x+36+i*30, y+h_-2], 180, 360, fill=TEAL, width=2)
    elif kind == "phone":
        rect(cx-26, cy-6, cx-4, cy+12, acc, r=5); rect(cx+4, cy-14, cx+26, cy+4, NAVY, r=5)
        d.line([cx-4,cy+10,cx+4,cy-2], fill=AMBER, width=3)
    elif kind == "chart":
        d.line([x+10,y+h_-6,x+10,y+5], fill=GREY, width=2); d.line([x+10,y+h_-6,x+w_-8,y+h_-6], fill=GREY, width=2)
        pts = [(x+14,y+h_-12),(x+w_//3,y+14),(x+w_//2,y+h_-16),(x+w_-16,y+8)]
        d.line(pts, fill=acc, width=4)
        for px, py in pts: d.ellipse([px-4,py-4,px+4,py+4], fill=AMBER, outline=acc)
    elif kind == "coin":
        d.ellipse([cx-17,cy-17,cx+17,cy+17], fill=AMBER, outline=acc, width=3)
        bf = sans(20, True); d.text((cx-tw("B",bf)/2, cy-13), "B", font=bf, fill=DARK)
        d.line([cx+24,cy-14,cx+38,cy+8], fill=RUST, width=4)
        d.polygon([(cx+38,cy+14),(cx+30,cy+4),(cx+42,cy+2)], fill=RUST)
    elif kind == "chip":
        rect(cx-16, cy-14, cx+16, cy+14, NAVY, r=3); rect(cx-8, cy-7, cx+8, cy+7, AMBER)
        for i in range(-2, 3):
            d.line([cx+i*7,cy-14,cx+i*7,cy-20], fill=NAVY, width=2); d.line([cx+i*7,cy+14,cx+i*7,cy+20], fill=NAVY, width=2)
    elif kind == "gavel":
        d.line([cx-26,cy+14,cx+14,cy-12], fill=(120,80,40), width=6)
        rect(cx+6, cy-20, cx+30, cy-6, acc, r=3); rect(cx-34, cy+14, cx+6, cy+20, NAVY)
    elif kind == "sub":
        d.ellipse([cx-38,cy-9,cx+38,cy+11], fill=NAVY)
        rect(cx-6, cy-20, cx+12, cy-8, NAVY); d.line([cx+34,cy-12,cx+42,cy+14], fill=NAVY, width=4)
        for i in range(4): d.ellipse([cx-26+i*15,cy-3,cx-18+i*15,cy+5], fill=AMBER)
    elif kind == "shield":
        d.polygon([(cx,cy-19),(cx+20,cy-12),(cx+20,cy+6),(cx,cy+20),(cx-20,cy+6),(cx-20,cy-12)], fill=acc)
        d.line([cx-9,cy,cx-2,cy+8], fill=WHITE, width=4); d.line([cx-2,cy+8,cx+11,cy-9], fill=WHITE, width=4)
    else:
        d.ellipse([cx-15,cy-15,cx+15,cy+15], outline=acc, width=4)

# ---------- 13 ledger cards, rows 4-4-5 ----------
rows = [ORDER[0:4], ORDER[4:8], ORDER[8:13]]
y0, card_h, gap = 254, 164, 6
for ri, row in enumerate(rows):
    n = len(row); cw = (RAIL_X - 12 - gap * (n - 1)) // n
    y = y0 + ri * (card_h + gap)
    for ci, num in enumerate(row):
        x = 6 + ci * (cw + gap)
        kick, head, body, src, status, acc, kind = CARDS[num]
        dark_card = (ri == 1)
        rect(x, y, x + cw, y + card_h, DARK2 if dark_card else PAPER, outline=LINE, width=1)
        rect(x, y, x + cw, y + 5, acc)
        # number badge + kicker
        d.ellipse([x+6, y+9, x+30, y+33], fill=acc)
        nf = sans(14, True); d.text((x+18-tw(str(num),nf)/2, y+13), str(num), font=nf, fill=WHITE)
        para(x+36, y+10, kick, sans(11, True, True), cw-42, fill=AMBER if dark_card else acc, lh=13)
        scene(kind, x+6, y+36, cw-12, 30, acc)
        hy, _ = para(x+7, y+70, head, sans(14.5, True, True), cw-14, fill=CREAM if dark_card else INK, lh=16, maxlines=3)
        by, bl = para(x+7, hy+1, body, sans(10.8, False, True), cw-14, fill=(215,228,215) if dark_card else (52,58,54), lh=12)
        # footer: status chip + source
        chip(x+7, y+card_h-21, status, acc if status != "CLAIM" else RUST, size=9)
        sf = sans(9, True, True)
        d.text((x+cw-7-tw(src,sf), y+card_h-17), src, font=sf, fill=(170,200,175) if dark_card else GREY)
        assert by < y + card_h - 22, f"card {num} overflow {by} vs {y+card_h-22}"

# ---------- KPI strip above masthead / map ----------
ky = y0 + 3 * card_h + 2 * gap + 6  # 764
rect(0, ky, RAIL_X, ky + 34, AMBER)
kpis = [("PAPUA", "64 dead"), ("US JOBS", "-6,000"), ("RBI", "6.00%"),
        ("BITCOIN", "~$51,100"), ("BRENT", "~$93"), ("GOLD", "~$3,735"),
        ("STOXX 600", "654.91"), ("SENSEX", "83,796.94")]
kw = RAIL_X // len(kpis)
for i, (k, v) in enumerate(kpis):
    x = i * kw
    if i: d.line([x, ky+5, x, ky+29], fill=(70, 95, 140), width=1)
    kf = sans(9, True, True); vf = sans(15, True, True)
    d.text((x + (kw-tw(k,kf))/2, ky+3), k, font=kf, fill=(90, 60, 10))
    d.text((x + (kw-tw(v,vf))/2, ky+14), v, font=vf, fill=DARK)

by0 = ky + 34  # bottom zone top = 798
# ---------- masthead fern, bottom-left ----------
rect(0, by0, 352, H, (214, 158, 44))
for i in range(9):  # fern fronds, low band only so text stays clear
    bx = 18 + i * 40
    d.line([bx, H-4, bx+18, H-72], fill=(52,110,72), width=3)
    for j in range(4):
        px, py = bx + 3 + j*4, H - 18 - j*16
        d.line([px, py, px-11, py-7], fill=(70,130,85), width=2)
        d.line([px, py, px+13, py-5], fill=(70,130,85), width=2)
d.text((16, by0+10), "THE FERN LEDGER", font=serif(27, True), fill=DARK)
rect(16, by0+52, 336, by0+56, FERN)
d.text((16, by0+62), "Friday 4 December 2026", font=serif(22, True), fill=FERN)
para(16, by0+98, "41 stories · 13 lead cards · 28 also · every story two sources · dates checked",
     sans(12.5, True, True), 322, fill=(52, 44, 18), lh=15)
para(16, by0+132, "Papua toll announced Friday, unrest 1-2 Dec. Hormuz tankers: IRGC claim only. Sarov blast Thu night, disclosed Friday - not nuclear.",
     sans(11.5, False, True), 322, fill=DARK, lh=14)
d.text((16, H-24), "Edition: Fern Ledger Six", font=sans(11, True, True), fill=FERN)

# ---------- DATE CHECK, bottom-centre ----------
dx = 352; rect(dx, by0, 648, H, (238, 205, 128))
rect(dx, by0, 648, by0+30, AMBER)
d.text((dx+10, by0+6), "DATE CHECK - NOT FRIDAY NEWS", font=sans(15, True, True), fill=DARK)
checks = [
    "<=3 Dec: Gonzalez back in Venezuela (Thu)",
    "<=3 Dec: Carney 2030 emissions miss (Thu)",
    "<=3 Dec: Kyiv mall strike, 4 dead (Thu)",
    "<=3 Dec: Nepal 3,915 missing declared dead",
    "<=3 Dec: WMO strongest El Nino warning",
    "<=3 Dec: Kim Jong Un ends China visit",
    "<=3 Dec: 1-tanker Hormuz claim (Thu); 3-tanker 1 Dec",
    "<=3 Dec: Houthi debris hurt 4 in Riyadh (Thu)",
    "<=3 Dec: Gaza 22,500 tents figure (Thu)",
]
for i, c in enumerate(checks):
    yy = by0 + 36 + i * 18
    d.text((dx+10, yy), "✕", font=sans(12, True), fill=RUST)
    cf = sans(12, True, True)
    while tw(c, cf) > 258: cf = sans(cf.size-0.5, True, True)
    d.text((dx+28, yy+1), c, font=cf, fill=INK)
d.text((dx+10, H-22), "Quarantined: earlier dates, never shown as Friday.", font=sans(10.5, True, True), fill=GREY)

# ---------- map with pins 1-13, bottom-right ----------
mx = 648; rect(mx, by0, RAIL_X, H, (120, 165, 155))
d.text((mx+10, by0+6), "MAP · PINS 1-13", font=sans(14, True, True), fill=FERN)
# schematic continents
land = (62, 110, 78)
d.polygon([(mx+18,by0+70),(mx+78,by0+48),(mx+96,by0+82),(mx+70,by0+118),(mx+34,by0+112)], fill=land)   # Americas N
d.polygon([(mx+62,by0+122),(mx+92,by0+126),(mx+84,by0+178),(mx+62,by0+168)], fill=land)                  # S America
d.polygon([(mx+128,by0+58),(mx+168,by0+50),(mx+176,by0+86),(mx+150,by0+132),(mx+128,by0+104)], fill=land) # Europe/Africa
d.polygon([(mx+176,by0+52),(mx+268,by0+44),(mx+288,by0+92),(mx+240,by0+128),(mx+196,by0+104)], fill=land) # Asia
d.polygon([(mx+238,by0+150),(mx+286,by0+146),(mx+290,by0+182),(mx+246,by0+186)], fill=land)               # Oceania
pins = {1:(262,168),2:(205,62),3:(188,72),4:(172,96),5:(196,104),6:(158,66),7:(52,84),
        8:(222,108),9:(40,66),10:(30,100),11:(252,88),12:(262,76),13:(184,116)}
for num, (px, py) in pins.items():
    x, y = mx+px, by0+py
    d.polygon([(x-6,y-4),(x+6,y-4),(x,y+10)], fill=RUST)
    d.ellipse([x-9,y-19,x+9,y-1], fill=RUST, outline=WHITE, width=2)
    pf = sans(10, True); d.text((x-tw(str(num),pf)/2, y-16), str(num), font=pf, fill=WHITE)
d.text((mx+10, H-22), "Schematic map - pin = lead card number.", font=sans(10.5, True, True), fill=FERN)

# ---------- timeline UTC rail, right vertical ----------
rect(RAIL_X, 0, W, H, (238, 205, 128))
d.text((RAIL_X+8, 8), "UTC", font=sans(16, True, True), fill=NAVY)
d.text((RAIL_X+8, 30), "FRI", font=sans(12, True, True), fill=DARK)
d.line([RAIL_X+16, 58, RAIL_X+16, H-16], fill=NAVY, width=3)
events = [("08:00","STOXX\n654.91"), ("12:47","M5.3\nSolomons"),
          ("14:30","Bolton\n09:30 EST"), ("DAY","RBI +50bp\n6.00%"),
          ("DAY","Payrolls\n-6,000"), ("DAY","BTC test\n$50,000"),
          ("NIGHT","Houthi\nmissile hit"), ("NIGHT","Sverdlov\nstrike")]
for i, (t, label) in enumerate(events):
    y = 74 + i * 116
    d.ellipse([RAIL_X+9, y, RAIL_X+23, y+14], fill=NAVY, outline=WHITE, width=2)
    d.text((RAIL_X+27, y-2), t, font=sans(11, True, True), fill=NAVY)
    for j, ln in enumerate(label.split("\n")):
        d.text((RAIL_X+27, y+13+j*12), ln, font=sans(10, True, True), fill=DARK)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out)
print("wrote", out, img.size)
