"""Daily-reveal mockups: (1) fold, punch & flip-up card, (2) punch-and-hang garland."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cards import DAYS
try:
    import build_parts as BP
except Exception:
    BP = None
CW, CH = 8.0/3, 3.5
PH = CH/2
STAR = '<svg class="pstar" viewBox="0 0 40 40"><path d="M20 0 L23.2 16.8 L40 20 L23.2 23.2 L20 40 L16.8 23.2 L0 20 L16.8 16.8 Z"/></svg>'

def d(n): return DAYS[n-1]
HOLES = '<i class="hole l"></i><i class="hole r"></i>'

def p_cover(n):      # outside front of the folded card
    k, title, ref, head, guess, *_ = d(n)
    return f'''<div class="pn cover">{HOLES}<div class="pc-day">{k}</div>{STAR}
<div class="pc-lab">Guess first</div><div class="pc-clue">{guess}</div><div class="pc-lift">Lift to reveal</div></div>'''

def p_backout(n):    # outside back of the folded card
    *_, act, pray = d(n)
    return f'''<div class="pn txtp"><div class="lab">Today’s action</div><div class="txt">{act}</div>
<div class="lab">Today’s prayer</div><div class="txt">{pray}</div><div class="pf">© 2026 Beyond the Manger</div></div>'''

def p_reveal(n):     # inside, upper panel
    k, title, ref, *_ = d(n)
    return f'''<div class="pn reveal"><div class="pr-top">{k}</div><div class="pr-t">{title}</div><div class="pr-rule"></div><div class="pr-ref">{ref}</div></div>'''

def p_talk(n):       # inside, lower panel
    _, _, _, _, _, thought, dig, *_ = d(n)
    return f'''<div class="pn txtp"><div class="lab">Today’s thought</div><div class="txt">{thought}</div>
<div class="lab">Dig deeper</div><div class="txt">{dig}</div></div>'''

def flat_B(n):   # printed side with the cover (bottom half upright, top half upside down)
    return f'<div class="flat"><div class="half top rot">{p_backout(n)}</div><div class="half bot">{p_cover(n)}</div><div class="foldline"></div></div>'
def flat_A(n):   # printed inside, whole side turned 180 degrees
    return f'<div class="flat rot"><div class="half top">{p_reveal(n)}</div><div class="half bot">{p_talk(n)}</div><div class="foldline"></div></div>'
def closed(n):
    return f'<div class="closed">{p_cover(n)}</div>'
def opened(n):
    return f'<div class="flat"><div class="half top">{p_reveal(n)}</div><div class="half bot">{p_talk(n)}</div><div class="foldline"></div></div>'

CSS = r'''
.mock { background:#fff; }
.mh { position:absolute; top:0.35in; left:0; right:0; text-align:center; font-family:Inter; font-weight:800; font-size:13pt; color:#1f2f5c; text-transform:uppercase; letter-spacing:.05em; }
.ms { position:absolute; top:0.7in; left:0.6in; right:0.6in; text-align:center; font-size:10.5pt; color:#333; }
.row { position:absolute; top:1.25in; left:0; right:0; display:flex; justify-content:center; gap:0.3in; align-items:flex-start; }
.cap { text-align:center; font-family:Inter; font-weight:800; font-size:8.5pt; color:#1f2f5c; margin-top:8px; width:2.667in; }
.cap span { display:block; font-family:Caladea; font-weight:400; font-style:italic; font-size:8.5pt; color:#555; margin-top:2px; }
.flat { position:relative; width:2.667in; height:3.5in; outline:0.5pt solid #b9b9b9; background:#fff; }
.flat.rot, .half.rot { transform:rotate(180deg); }
.half { position:absolute; left:0; right:0; height:1.75in; }
.half.top { top:0; } .half.bot { top:1.75in; }
.foldline { position:absolute; left:0.06in; right:0.06in; top:1.75in; border-top:0.8pt dashed #9a9a9a; }
.closed { position:relative; width:2.667in; height:1.75in; outline:0.5pt solid #b9b9b9; background:#fff; }
.closed::after { content:"fold"; position:absolute; top:-12px; left:50%; transform:translateX(-50%); font-family:Inter; font-size:6pt; color:#888; letter-spacing:.2em; text-transform:uppercase; }
.pn { position:absolute; inset:0.1in; }
.pn.cover { background:#1f2f5c; border:1px solid #c9a24a; color:#fff; text-align:center; display:flex; flex-direction:column; align-items:center; padding-top:0.12in; }
.pc-day { font-family:Inter; font-weight:900; font-size:15pt; letter-spacing:.06em; text-transform:uppercase; color:#efe2bf; }
.pstar { width:0.2in; height:0.2in; fill:#c9a24a; margin:3px 0 3px; }
.pc-lab { font-family:Inter; font-weight:800; font-size:5.8pt; letter-spacing:.18em; text-transform:uppercase; color:#c9a24a; }
.pc-clue { font-family:Caladea; font-style:italic; font-size:9.5pt; line-height:1.2; padding:2px 0.18in 0; }
.pc-lift { position:absolute; bottom:0.06in; left:0; right:0; font-family:Inter; font-weight:700; font-size:5pt; letter-spacing:.2em; text-transform:uppercase; color:#efe2bf; }
.hole { position:absolute; top:0.07in; width:0.14in; height:0.14in; border-radius:50%; border:1px dashed #efe2bf; background:#17234a; }
.hole.l { left:0.1in; } .hole.r { right:0.1in; }
.pn.reveal { background:#fbf8f1; border:0.06in solid #1f2f5c; display:flex; flex-direction:column; align-items:center; justify-content:center; text-align:center; }
.pr-top { position:absolute; top:0; left:0; right:0; background:#1f2f5c; color:#efe2bf; font-family:Inter; font-weight:800; font-size:6.5pt; letter-spacing:.2em; text-transform:uppercase; padding:2px 0 3px; }
.pr-t { font-family:Inter; font-weight:800; font-size:13pt; line-height:1.05; color:#1f2f5c; text-transform:uppercase; margin-top:0.1in; padding:0 0.1in; }
.pr-rule { width:0.6in; height:2px; background:#c9a24a; margin:6px auto 4px; }
.pr-ref { font-family:Caladea; font-style:italic; font-size:9.5pt; color:#2b3f78; }
.pn.txtp { display:flex; flex-direction:column; }
.pn.txtp .lab { margin-top:3px; font-size:5.8pt; } .pn.txtp .lab:first-child { margin-top:0; }
.pn.txtp .txt { font-size:8pt; line-height:1.18; }
.pf { margin-top:auto; font-family:Inter; font-size:5pt; color:#8a8a8a; text-align:center; }
/* garland */
.gl { position:absolute; left:0.6in; right:0.6in; top:1.35in; height:3.2in; }
.gl svg.rib { position:absolute; left:0; top:0; width:7.8in; z-index:6; }
.gc { position:absolute; width:1.33in; height:1.75in; zoom:1; }
.gc .cardmini { position:absolute; inset:0; }
.gcard { position:absolute; left:0; top:0; width:2.667in; height:3.5in; zoom:0.5; background:#fff; outline:1pt solid #b9b9b9; }
.mock .cb { inset:0.16in; } .mock .cb .txt { font-size:8.9pt; line-height:1.22; } .mock .cb .lab { margin-top:6px; } .mock .cb-head { font-size:9.2pt; }
.gpeg { position:absolute; top:-0.08in; width:0.07in; height:0.28in; background:#b98d4d; border-radius:2px; left:50%; margin-left:-0.035in; z-index:3; }
.punch { position:absolute; top:0.17in; width:0.13in; height:0.13in; border-radius:50%; border:1px dashed #9a9a9a; background:#fff; z-index:5; }
'''

def garland_page():
    # current flat cards, shown small hanging on a ribbon, clue side out; Day 1 already flipped to its name
    cards = ""; pts = []
    xs = [0.25, 1.85, 3.45, 5.05, 6.65]
    ys = [0.2, 0.42, 0.5, 0.42, 0.2]
    for i, (x, y) in enumerate(zip(xs, ys)):
        n = i + 1
        inner = BP.front_day(d(n)) if n == 1 else BP.back_day(d(n))
        cards += f'<div class="gc" style="left:{x}in;top:{y}in"><div class="gcard">{inner}<i class="punch" style="left:0.55in"></i><i class="punch" style="right:0.55in"></i></div></div>'
        hy = y + 0.12
        pts += [(x + 0.31, hy), (x + 1.02, hy)]
    path = "M-30 0 " + " ".join(f"L{px*100:.0f} {py*100:.0f}" for px, py in pts) + " L810 0"
    rib = f'<svg class="rib" style="height:1in;overflow:visible" viewBox="0 0 780 100" preserveAspectRatio="none"><path d="{path}" fill="none" stroke="#9a2b2b" stroke-width="2.5"/></svg>'
    flatf = f'<div class="flat">{BP.front_day(d(5))}<i class="punch" style="left:0.55in"></i><i class="punch" style="right:0.55in"></i></div>'
    flatb = f'<div class="flat">{BP.back_day(d(5))}<i class="punch" style="left:0.55in"></i><i class="punch" style="right:0.55in"></i></div>'
    return f'''<div class="page mock"><div class="mh">Option 2 · Punch and hang garland</div>
<div class="ms">Same cards as now, with two punch marks at the top. String them on ribbon with the clue side out. Each night, read the clue, guess, then flip that card around to show His name.</div>
<div class="gl">{rib}{cards}</div>
<div class="row" style="top:4.15in;gap:0.6in"><div>{flatf}<div class="cap">Printed front<span>punch marks on both sides line up</span></div></div><div>{flatb}<div class="cap">Printed back<span>this side faces out until the day comes</span></div></div></div></div>'''

def fold_page(n=5):
    return f'''<div class="page mock"><div class="mh">Option 1 · Fold, punch and flip up</div>
<div class="ms">Each card folds in half like a little note. The clue is on the outside and His name is hidden inside. Punch the two marks, hang all 25 on a ribbon or ring, and lift one open each night.</div>
<div class="row" style="zoom:0.9;gap:0.25in"><div>{flat_B(n)}<div class="cap">Printed side 1<span>top half prints upside down on purpose</span></div></div>
<div>{flat_A(n)}<div class="cap">Printed side 2<span>this side ends up inside</span></div></div>
<div style="padding-top:0.3in">{closed(n)}<div class="cap">Folded, hanging<span>the clue shows; punch through both layers</span></div></div>
<div>{opened(n)}<div class="cap">Lifted open on the day<span>His name, the verse, and talk questions</span></div></div></div></div>'''

if __name__ == "__main__":
    base = os.path.dirname(os.path.abspath(__file__))
    css = open(os.path.join(base, "cards.css")).read() + CSS
    pages = fold_page(5) + fold_page(23).replace("Option 1 · Fold, punch and flip up", "Option 1 · Longest day check (Day 23)") + garland_page()
    open(sys.argv[1], "w").write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><base href="file://{base}/"><style>{css}</style></head><body>{pages}</body></html>')
