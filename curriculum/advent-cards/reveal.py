"""Reveal-style cover options for 25 Days of Jesus. Card box 2.447 x 3.28 in; full page uses zoom."""
import os, sys, random, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ART = os.environ.get("ART", os.path.join(os.path.dirname(os.path.abspath(__file__)), "art"))
import advent_calendar as AC
W, H = 2.447, 3.28
BIRTH = f"file://{ART}/l2_birth.jpg"

def sky(seed=3, n=110):
    r = random.Random(seed)
    return '<div class="rv-sky">' + "".join(
        f'<i style="left:{r.uniform(0,100):.1f}%;top:{r.uniform(0,100):.1f}%;background:{AC._starcol(r.uniform(.25,.8))};transform:scale({r.uniform(.4,1.1):.2f})"></i>' for _ in range(n)) + '</div>'

def title(top=0.13):
    return f'''<div class="rv-ttl" style="top:{top}in"><div class="k">A family Advent</div><div class="m">25 Days of Jesus</div>
<div class="s">Knowing the One We Celebrate</div><div class="f">A free companion to <b>Beyond the Manger</b></div></div>'''

FOOT = '<div class="rv-foot">© 2026 Beyond the Manger</div>'
STAR = '<svg viewBox="0 0 40 40"><path d="M20 0 L23.2 16.8 L40 20 L23.2 23.2 L20 40 L16.8 23.2 L0 20 L16.8 16.8 Z"/></svg>'

# 1 ---- every door sealed; Day 25 cracked open a sliver
def r1():
    AC.CARD_WH = (W, H)
    AC.GEO, AC.WRAP = AC.card_geo3(), "rvcal mini"
    h = AC.v3(closed_after=0)
    AC.GEO, AC.WRAP = AC.page_geo(), "page"
    # replace the big sealed door with a cracked one
    i = h.index('class="win big closed"'); j = h.index('<div class="perf3"></div></div>', i)
    k = h.index('>', i) + 1
    crack = (f'<div class="arch crackbg"><img src="{BIRTH}"></div>'
             f'<div class="crack-l"><div class="cnum">2</div></div><div class="crack-r"><div class="cnum">5</div></div>'
             f'<div class="glow"></div>')
    h = h[:k] + crack + h[j:]
    return h

# 2 ---- one big door standing ajar, light spilling out
def r2():
    return f'''<div class="rv r2">{sky(5)}{title()}
<div class="d2 clean">
  <div class="c-leaf l"></div><div class="c-leaf r"></div>
  <div class="d2-arch"><img src="{BIRTH}"></div>
  <div class="d2-frame"></div>
</div>{FOOT}</div>'''

# 3 ---- 25 numbered stars on a path to Bethlehem
def r3():
    # winding path, 24 stars, then the big star 25 near the bottom-center
    pts = []
    X = [0.3, 0.66, 1.02, 1.38, 1.74, 2.1]
    rows = [(0.9, X), (1.34, X[::-1]), (1.78, X), (2.22, X[::-1])]
    r = random.Random(11)
    for y, xs in rows:
        for x in xs: pts.append((x, y + r.uniform(-0.06, 0.06)))
    big = (1.22, 2.66)
    poly = " ".join(f"{x*100:.1f},{y*100:.1f}" for x, y in pts + [big])
    stars = ""
    for n, (x, y) in enumerate(pts, 1):
        stars += f'<div class="s3" style="left:{x-0.1:.3f}in;top:{y-0.1:.3f}in"><b>{n}</b></div>'
    town = '''<svg class="town" viewBox="0 0 245 40" preserveAspectRatio="none"><path fill="#0d1530" d="M0 40 L0 26 L14 26 L14 18 L30 18 L30 24 L44 24 L44 12 L50 6 L56 12 L56 24 L72 24 L72 16 L92 16 L92 26 L104 26 L104 14 L112 8 L120 14 L120 22 L138 22 L138 10 L156 10 L156 24 L170 24 L170 17 L186 17 L186 27 L198 27 L198 13 L204 8 L210 13 L210 25 L226 25 L226 19 L245 19 L245 40 Z"/>
<rect x="20" y="22" width="3" height="3" fill="#e9c46a"/><rect x="80" y="20" width="3" height="3" fill="#e9c46a"/><rect x="145" y="15" width="3" height="3" fill="#e9c46a"/><rect x="176" y="21" width="3" height="3" fill="#e9c46a"/><rect x="216" y="29" width="3" height="3" fill="#e9c46a"/></svg>'''
    return f'''<div class="rv r3">{sky(8, 140)}{title()}
<svg class="path3" viewBox="0 0 {W*100:.1f} {H*100:.1f}"><polyline points="{poly}" fill="none" stroke="#8a7642" stroke-width="1.2" stroke-dasharray="3 3"/></svg>
{stars}<div class="big3" style="left:{big[0]-0.27:.3f}in;top:{big[1]-0.27:.3f}in">{STAR}<b>25</b></div>
<div class="ray3" style="left:{big[0]-0.005:.3f}in;top:{big[1]+0.2:.3f}in"></div>
{town}{FOOT}</div>'''

# 4 ---- lift-the-flap: a sealed paper flap with its corner peeled back
def r4():
    return f'''<div class="rv r4">{sky(9)}{title()}
<div class="f4">
  <div class="f4-under"><img src="{BIRTH}"></div>
  <div class="f4-flap"><div class="f4-fold"></div>{STAR}<div class="f4-t">Open on</div><div class="f4-n">Day 25</div><div class="f4-s">Lift here when the<br>last day comes</div></div>
  <div class="f4-curl"></div>
  <div class="f4-tab">Lift</div>
</div>{FOOT}</div>'''

CSS = r'''
.rv, .rvcal { position:absolute; inset:0.11in; overflow:hidden; background:#17234a; color:#fff; }
.rv-sky { position:absolute; inset:0; } .rv-sky i { position:absolute; width:1.5px; height:1.5px; border-radius:50%; }
.rv-ttl { position:absolute; left:0.13in; right:0.13in; height:0.6in; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; background:#1f2f5c; border:0.8px solid #c9a24a; z-index:4; }
.rv-ttl .k { font-family:Inter; font-weight:700; font-size:4.6pt; letter-spacing:.24em; text-transform:uppercase; color:#efe2bf; }
.rv-ttl .m { font-family:Inter; font-weight:900; font-size:13.5pt; line-height:1; text-transform:uppercase; margin:2px 0; }
.rv-ttl .s { font-family:Caladea; font-style:italic; font-size:7pt; }
.rv-ttl .f { font-family:Inter; font-size:4.4pt; letter-spacing:.06em; margin-top:3px; text-transform:uppercase; color:#efe2bf; } .rv-ttl .f b { font-weight:800; }
.rv-foot { position:absolute; bottom:0.06in; left:0; right:0; text-align:center; font-family:Inter; font-weight:700; font-size:4.2pt; letter-spacing:.18em; text-transform:uppercase; color:#efe2bf; z-index:4; }
/* r1 */
.v3 .crackbg { border-color:#c9a24a; }
.v3 .crackbg img { object-position:45% 55%; }
.crack-l, .crack-r { position:absolute; top:0; bottom:0; width:41%; background:#1f2f5c; border:1px solid #c9a24a; z-index:2; }
.crack-l { left:0; border-radius:50% 0 3px 3px / 26% 0 3px 3px; background:linear-gradient(90deg,#1f2f5c,#2b3f78); }
.crack-r { right:0; border-radius:0 50% 3px 3px / 0 26% 3px 3px; background:linear-gradient(90deg,#2b3f78,#1f2f5c); }
.cnum { position:absolute; top:22%; font-family:Inter; font-weight:900; font-size:16pt; color:#c9a24a; }
.crack-l .cnum { right:3px; } .crack-r .cnum { left:3px; }
.glow { position:absolute; left:46%; right:46%; top:4%; bottom:0; background:linear-gradient(180deg,#fff3c8,#f2d27a); z-index:1; display:none; }
.rvcal .win:not(.big) .notch { display:none; }
.rvcal .win:not(.big) .shutnum { top:28%; }
/* r2 */
.d2 { position:absolute; left:0.6in; width:1.25in; top:0.98in; height:1.78in; }
.d2-arch { position:absolute; inset:0; overflow:hidden; border-radius:50% 50% 0 0 / 30% 30% 0 0; background:#000; }
.d2-arch img { width:100%; height:100%; object-fit:cover; object-position:44% 58%; }
.d2-frame { position:absolute; inset:-0.05in -0.05in 0 -0.05in; border:0.05in solid #c9a24a; border-bottom:0; border-radius:50% 50% 0 0 / 30% 30% 0 0; }
.d2-shade { display:none; }
.d2-leaf { position:absolute; left:0; top:0; bottom:0; width:100%; transform-origin:left center; transform:perspective(2.4in) rotateY(58deg); background:linear-gradient(90deg,#24366b,#1f2f5c); border:1px solid #c9a24a; border-radius:50% 50% 0 0 / 30% 30% 0 0; z-index:2; }
.pan { position:absolute; left:16%; right:16%; border:0.8px solid #c9a24a; border-radius:2px; }
.pan.p1 { top:22%; height:30%; border-radius:40% 40% 2px 2px / 25% 25% 2px 2px; } .pan.p2 { top:58%; height:32%; }
.d2-knob { position:absolute; right:10%; top:55%; width:0.07in; height:0.07in; border-radius:50%; background:#c9a24a; }
.d2-sill { position:absolute; left:-0.08in; right:-0.08in; top:100%; height:0.035in; background:#c9a24a; z-index:3; }
.d2.clean { left:0.62in; width:1.2in; top:1.0in; height:1.95in; }
.d2.clean .d2-frame { border-bottom:0.05in solid #c9a24a; bottom:-0.05in; border-radius:50% 50% 2px 2px / 30% 30% 2px 2px; }
.d2.clean .d2-arch { border-radius:50% 50% 0 0 / 30% 30% 0 0; }
.c-leaf { position:absolute; top:0.4in; bottom:0; width:0.32in; background:linear-gradient(90deg,#2b3f78,#1f2f5c); border:0.8px solid #c9a24a; border-radius:2px; }
.c-leaf.l { left:-0.36in; transform:perspective(1.8in) rotateY(38deg); transform-origin:right center; }
.c-leaf.r { right:-0.36in; transform:perspective(1.8in) rotateY(-38deg); transform-origin:left center; }
/* r3 */
.path3 { position:absolute; left:0; top:0; width:2.447in; height:3.28in; }
.s3 { position:absolute; width:0.2in; height:0.2in; border-radius:50%; background:#c9a24a; border:1px solid #f2d27a; box-shadow:0 0 0 1.5px #17234a; }
.s3 svg, .big3 svg { position:absolute; inset:0; width:100%; height:100%; fill:#c9a24a; }
.s3 b { position:absolute; inset:0; display:flex; align-items:center; justify-content:center; font-family:Inter; font-weight:900; font-size:6pt; color:#17234a; padding-top:0.5px; }
.big3 { position:absolute; width:0.62in; height:0.62in; z-index:2; margin:-0.04in 0 0 -0.04in; }
.big3 svg { fill:#f2d27a; }
.big3 b { position:absolute; left:50%; top:50%; width:0.24in; height:0.24in; margin:-0.12in 0 0 -0.12in; border-radius:50%; background:#f2d27a; display:flex; align-items:center; justify-content:center; font-family:Inter; font-weight:900; font-size:8pt; color:#17234a; }
.ray3 { position:absolute; width:0.012in; height:0.24in; background:linear-gradient(180deg,#f2d27a,#17234a); }
.town { position:absolute; left:0; right:0; bottom:0; width:100%; height:0.4in; }
/* r4 */
.f4 { position:absolute; left:0.3in; right:0.3in; top:0.92in; bottom:0.3in; }
.f4-under { position:absolute; inset:0; overflow:hidden; border:1.5px solid #c9a24a; border-radius:46% 46% 4px 4px / 22% 22% 4px 4px; }
.f4-under img { width:100%; height:100%; object-fit:cover; object-position:40% 72%; }
.f4-flap { position:absolute; inset:0; background:#f6efdc; border:1.5px solid #c9a24a; border-radius:46% 46% 4px 4px / 22% 22% 4px 4px; clip-path:polygon(0 0,100% 0,100% 74%,74% 100%,0 100%); display:flex; flex-direction:column; align-items:center; justify-content:center; color:#1f2f5c; text-align:center; }
.f4-flap svg { width:0.26in; height:0.26in; fill:#c9a24a; margin-bottom:6px; }
.f4-fold { position:absolute; left:10%; right:10%; top:22%; border-top:0.8px dashed #b5a67e; }
.f4-t { font-family:Inter; font-weight:700; font-size:5.5pt; letter-spacing:.28em; text-transform:uppercase; color:#7d6118; }
.f4-n { font-family:Inter; font-weight:900; font-size:19pt; text-transform:uppercase; line-height:1.05; }
.f4-s { font-family:Caladea; font-style:italic; font-size:7pt; margin-top:4px; color:#2b3f78; }
.f4-curl { position:absolute; right:0; bottom:0; width:26%; height:26%; }
.f4-curl::before { content:""; position:absolute; inset:0; background:linear-gradient(135deg,#d9cba5,#efe5c9 55%,#fbf6e8); clip-path:polygon(0 100%,0 0,100% 0); border:0; }
.f4-tab { position:absolute; left:50%; bottom:-0.08in; transform:translateX(-50%); padding:1.5px 8px; background:#c9a24a; color:#17234a; font-family:Inter; font-weight:900; font-size:5pt; letter-spacing:.2em; text-transform:uppercase; border-radius:999px; border:1px solid #17234a; }
/* layouts */
.pvcell2 { position:relative; width:2.667in; height:3.5in; outline:0.5pt solid #b9b9b9; }
.full { position:absolute; left:0.55in; top:0.5in; width:2.667in; height:3.5in; zoom:2.15; }
.full .rv, .full .rvcal { inset:0; }
'''
NAMES = ["Sealed doors, 25 cracked open", "One door standing ajar", "Star path to Bethlehem", "Lift the flap"]
FUNS = [r1, r2, r3, r4]

def page_full(i):
    return f'''<div class="page cover arch-cover"><div class="full">{FUNS[i]()}</div>
<div class="ac-panel" style="left:6.6in"><div class="cv-kick">Option {i+1}</div><div class="cv-sub" style="margin:6px 0 4px">{NAMES[i]}</div><div class="cv-rule"></div>
<div class="cv-line">25 printable cards: one for each day, December 1 to 25</div>
<div class="cv-line">A free companion to <b>Beyond the Manger</b></div></div></div>'''

if __name__ == "__main__":
    out = sys.argv[1]
    base = os.path.dirname(os.path.abspath(__file__))
    css = open(os.path.join(base, "cards.css")).read() + open(os.path.join(base, "calendar.css")).read() + CSS
    cells = "".join(f'<div><div class="pvcell2">{f()}</div><div class="pvlab">{n+1}. {NAMES[n]}</div></div>' for n, f in enumerate(FUNS))
    sheet = f'<div class="page pvpage"><div class="pvhead">Front card options, actual size</div><div class="pvrow" style="gap:0.12in;top:1.3in;zoom:0.96">{cells}</div></div>'
    pages = sheet + "".join(page_full(i) for i in range(4))
    open(out, "w").write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><base href="file://{base}/"><style>{css}</style></head><body>{pages}</body></html>')
