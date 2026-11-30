"""Advent calendar cover for 25 Days of Jesus: three versions, one page each.
usage: calendar.py <art dir> <out.html> [versions e.g. 123]"""
import sys, random, os

ART = os.environ.get("ART") or (sys.argv[1] if len(sys.argv) > 1 else ""); OUT = sys.argv[2] if len(sys.argv) > 2 else ""; VERS = sys.argv[3] if len(sys.argv) > 3 else "123"
# One painting per day, matched to that day's name of Jesus (window 25 is the birth scene)
PICS = ["l1_dream",     # 1 Jesus: the angel tells Joseph to name Him Jesus
        "l1_angel",     # 2 Immanuel: God with us, the angel comes to Mary
        "l1_jesse",     # 3 Messiah: the promised shoot from Jesse's stump
        "l2_angels",    # 4 Savior: angels announce Him to the shepherds
        "l4_worship",   # 5 Lord: the wise men bow before Him
        "l5_egypt",     # 6 Son of God: "Out of Egypt I called My Son"
        "l1_census",    # 7 Son of Man: counted among ordinary people
        "l2_lamb",      # 8 Lamb of God
        "l1_open",      # 9 Word: the prophet writing God's Word
        "l3_simeon",    # 10 Light of the World: Simeon's "a light to the Gentiles"
        "l2_fall",      # 11 Bread of Life: Bethlehem, the "house of bread"
        "l2_tower",     # 12 Good Shepherd: the flock at the watchtower
        "l3_temple",    # 13 The Door: the temple gates
        "l4_home",      # 14 The Way: the road home
        "l3_magi",      # 15 Truth: the wise men searching the Scriptures and the stars
        "l1_nazareth",  # 16 Life: everyday life in Nazareth
        "l3_star",      # 17 Resurrection: sunrise on the road
        "l2_shepherds", # 18 Prince of Peace: "on earth peace"
        "l5_open",      # 19 Wonderful Counselor: the angel guides Joseph
        "l3_open",      # 20 Mighty God: the One who made the stars
        "front",        # 21 Everlasting Father: a father teaching his son
        "l4_gifts",     # 22 King: gifts fit for a king
        "l5_house",     # 23 Servant: serving at home
        "l2_open",      # 24 Christ has come: the journey to Bethlehem (Luke 2)
        "l2_birth"]     # 25 God gave His Son
assert len(PICS) == 25

class Geo: pass
def _starcol(a):
    return '#%02x%02x%02x' % tuple(round(f*a+b*(1-a)) for f, b in zip((239,226,191),(23,35,74)))
def page_geo():
    g = Geo(); PW, PH = 11.0, 8.5; MX, MY, G = 0.38, 0.38, 0.13; COLS, ROWS = 8, 4
    UW = (PW - 2*MX - (COLS-1)*G) / COLS; UH = (PH - 2*MY - (ROWS-1)*G) / ROWS
    rect = lambda c, r, cw=1, rh=1: (MX + c*(UW+G), MY + r*(UH+G), cw*UW + (cw-1)*G, rh*UH + (rh-1)*G)
    g.title = rect(2, 0, 4, 1); g.big = rect(3, 1, 2, 2); g.slots = []
    for r in range(ROWS):
        for c in range(COLS):
            if r == 0 and 2 <= c <= 5: continue
            if r in (1, 2) and c in (3, 4): continue
            g.slots.append(rect(c, r))
    g.mini = False; g.gap = G
    return g
CARD_WH = (2.405, 3.78)
def card_geo3():
    g = Geo(); PW, PH = CARD_WH; MX, TOP, BOT, G = 0.13, 0.8, 0.2, 0.05; COLS, ROWS = 5, 6
    UW = (PW - 2*MX - (COLS-1)*G) / COLS; UH = (PH - TOP - BOT - (ROWS-1)*G) / ROWS
    rect = lambda c, r, cw=1, rh=1: (MX + c*(UW+G), TOP + 0.06 + r*(UH+G), cw*UW + (cw-1)*G, rh*UH + (rh-1)*G)
    g.title = (MX, 0.14, PW - 2*MX, TOP - 0.22); g.big = rect(1, 2, 3, 2); g.slots = []
    for r in range(ROWS):
        for c in range(COLS):
            if r in (2, 3) and c in (1, 2, 3): continue
            g.slots.append(rect(c, r))
    g.mini = True; g.gap = G
    return g
def card_geo():
    """fills one 2.625 x 4 in card cell, inset 0.11 in from the cut lines"""
    g = Geo(); PW, PH = 2.405, 3.78; MX, TOP, BOT, G = 0.15, 0.8, 0.22, 0.055; COLS, ROWS = 4, 7
    UW = (PW - 2*MX - (COLS-1)*G) / COLS; UH = (PH - TOP - BOT - (ROWS-1)*G) / ROWS
    rect = lambda c, r, cw=1, rh=1: (MX + c*(UW+G), TOP + r*(UH+G), cw*UW + (cw-1)*G, rh*UH + (rh-1)*G)
    g.title = (MX, 0.14, PW - 2*MX, TOP - 0.22); g.big = rect(1, 3, 2, 2); g.slots = []
    for r in range(ROWS):
        for c in range(COLS):
            if r in (3, 4) and c in (1, 2): continue
            g.slots.append(rect(c, r))
    g.mini = True; g.gap = G
    return g
GEO = page_geo()
rng = random.Random(7)
order = list(range(1, 25)); rng.shuffle(order)   # numbers scattered like a real calendar

def img(n):
    return f"file://{ART}/{PICS[n-1]}.jpg"

def torn(seed, depth=3.2, step=2.6):
    """jagged polygon (percent coords) for a torn-open hole"""
    r = random.Random(seed); pts = []
    def j(): return r.uniform(0.4, depth)
    x = 0.0
    while x < 100: pts.append((x, j())); x += r.uniform(step*0.6, step*1.4)
    y = 0.0
    while y < 100: pts.append((100-j()*0.8, y)); y += r.uniform(step*0.6, step*1.4)
    x = 100.0
    while x > 0: pts.append((x, 100-j())); x -= r.uniform(step*0.6, step*1.4)
    y = 100.0
    while y > 0: pts.append((j()*0.8, y)); y -= r.uniform(step*0.6, step*1.4)
    return "polygon(" + ",".join(f"{a:.2f}% {b:.2f}%" for a, b in pts) + ")"

def box(x, y, w, h, inner, cls="", extra=""):
    return f'<div class="win {cls}" style="left:{x:.3f}in;top:{y:.3f}in;width:{w:.3f}in;height:{h:.3f}in;{extra}">{inner}</div>'

STAR = '<svg viewBox="0 0 40 40" class="st"><path d="M20 0 L23.2 16.8 L40 20 L23.2 23.2 L20 40 L16.8 23.2 L0 20 L16.8 16.8 Z"/></svg>'

def title_html(kind):
    return f'''<div class="ttl {kind}" style="left:{GEO.title[0]:.3f}in;top:{GEO.title[1]:.3f}in;width:{GEO.title[2]:.3f}in;height:{GEO.title[3]:.3f}in">
<div class="t-kick">A family Advent</div><div class="t-main">25 Days of Jesus</div>
<div class="t-sub">Knowing the One We Celebrate</div><div class="t-from">A free companion to <b>Beyond the Manger</b></div></div>'''

# ---------- Version 1: night sky, doors swung open ----------
def v1():
    h = f'<div class="{WRAP} v1"><img class="bg" src="file://{ART}/cover.jpg"><div class="bgshade"></div>'
    def win(x, y, w, hh, n, big=False):
        side = "L" if (n % 2) else "R"
        fw = w*0.24
        sp = 0.012 if GEO.mini else 0.03
        w = w - fw - sp
        if side == "L": x = x + fw + sp
        # open door flap: parallelogram hinged on one side, showing the back of the door
        if side == "L":
            flap = f'<div class="flap" style="left:{-fw:.3f}in;width:{fw:.3f}in;clip-path:polygon(0 9%,100% 0,100% 100%,0 91%)"><span>{n}</span></div>'
        else:
            flap = f'<div class="flap" style="left:{w:.3f}in;width:{fw:.3f}in;clip-path:polygon(0 0,100% 9%,100% 91%,0 100%)"><span>{n}</span></div>'
        inner = f'<div class="perf"></div><img src="{img(n)}">{flap}'
        return box(x, y, w, hh, inner, "big" if big else "")
    for (x, y, w, hh), n in zip(GEO.slots, order): h += win(x, y, w, hh, n)
    h += win(*GEO.big, 25, True) + title_html("dark")
    return h + '<div class="foot">© 2026 Beyond the Manger</div></div>'

# ---------- Version 2: cream paper, torn open with peeled corner ----------
def v2():
    h = f'<div class="{WRAP} v2"><div class="frame"></div>'
    def win(x, y, w, hh, n, big=False):
        poly = torn(n*31 + 5)
        curl = (0.55 if big else 0.36) * (0.38 if GEO.mini else 1)
        inner = (f'<div class="perf2"></div><div class="fiber" style="clip-path:{torn(n*31+5, 4.6, 2.6)}"></div>'
                 f'<div class="hole" style="clip-path:{poly}"><img src="{img(n)}"></div>'
                 f'<div class="curl" style="width:{curl}in;height:{curl}in"></div>'
                 f'<div class="num">{n}</div>')
        return box(x, y, w, hh, inner, "big" if big else "")
    for (x, y, w, hh), n in zip(GEO.slots, order): h += win(x, y, w, hh, n)
    h += win(*GEO.big, 25, True) + title_html("light")
    return h + '<div class="foot dk">© 2026 Beyond the Manger</div></div>'

# ---------- Version 3: navy with arched double doors, perforated pull lines ----------
OPEN_UPTO = 30
def v3(closed_after=None):
    r = random.Random(3)
    stars = "".join(f'<i style="left:{r.uniform(0,100):.1f}%;top:{r.uniform(0,100):.1f}%;background:{_starcol(r.uniform(.25,.8))};transform:scale({r.uniform(.4,1.1):.2f})"></i>' for _ in range(160))
    h = f'<div class="{WRAP} v3"><div class="sky">{stars}</div>'
    def win(x, y, w, hh, n, big=False):
        dw = w*0.15
        sp = 0.01 if GEO.mini else 0.02
        w = w - 2*dw - 2*sp; x = x + dw + sp
        if closed_after is not None and n > closed_after:
            # closed door: two leaves meeting in the middle, perforated outline, thumb notch
            inner = (f'<div class="shut"><div class="seam"></div><div class="notch"></div>'
                     f'<div class="shutnum">{n}</div></div><div class="perf3"></div>')
            return box(x, y, w, hh, inner, ("big " if big else "") + "closed")
        inner = (f'<div class="arch"><img src="{img(n)}"></div><div class="perf3"></div>'
                 f'<div class="leaf l" style="left:{-dw:.3f}in;width:{dw:.3f}in"><div class="lperf"></div><div class="pull"></div></div>'
                 f'<div class="leaf r" style="left:{w:.3f}in;width:{dw:.3f}in"><div class="lperf"></div><div class="pull"></div></div>'
                 f'<div class="tag">{n}</div>')
        return box(x, y, w, hh, inner, "big" if big else "")
    for (x, y, w, hh), n in zip(GEO.slots, order): h += win(x, y, w, hh, n)
    h += win(*GEO.big, 25, True) + title_html("dark")
    return h + '<div class="foot">© 2026 Beyond the Manger</div></div>'

def v4():
    """version 3 with only Days 1 to 5 opened, the rest still sealed"""
    return v3(closed_after=5)

CSS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "calendar.css")).read()
base = os.path.dirname(os.path.abspath(__file__))
FUN = {"1": v1, "2": v2, "3": v3, "4": v4}
def card_front(v):
    """calendar version v as a card front (HTML fragment for a 2.625 x 4 in cell)"""
    global GEO, WRAP
    GEO, WRAP = (card_geo3() if v in "34" else card_geo()), "calcard mini"
    out = FUN[v](); GEO, WRAP = page_geo(), "page"
    return out
WRAP = "page"
if __name__ == "__main__":
    if VERS.startswith("c"):   # card-size preview sheet: c123
        cells = "".join(f'<div class="pv"><div class="pvcell">{card_front(v)}</div><div class="pvlab">Option {v}</div></div>' for v in VERS[1:])
        pages = f'<div class="page pvpage"><div class="pvhead">Front card, actual size (print at 100%)</div><div class="pvrow">{cells}</div></div>'
    else:
        pages = "".join(FUN[v]() for v in VERS)
    open(OUT, "w").write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>25 Days of Jesus</title><base href="file://{base}/"><style>{CSS}</style></head><body>{pages}</body></html>')
