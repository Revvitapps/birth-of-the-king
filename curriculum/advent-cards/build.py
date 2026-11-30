"""Build 25 Days of Jesus (Beyond the Manger edition) as HTML for Chromium PDF."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from cards import DAYS, NAMES

ASSETS = sys.argv[1]          # folder with cover.jpg, fhk_logo.png
OUT = sys.argv[2]
STORE = "Search “Beyond the Manger” on Etsy"

# grid: 11 x 8.5 landscape, 0.25in margins, 4 x 2 cells of 2.625 x 4.0
M, CW, CH = 0.25, 2.625, 4.0
STAR = '<svg class="star" viewBox="0 0 40 40"><path d="M20 0 L23.2 16.8 L40 20 L23.2 23.2 L20 40 L16.8 23.2 L0 20 L16.8 16.8 Z" fill="#c9a24a"/></svg>'

def front_day(d):
    k, title, ref = d[0], d[1], d[2]
    return f'''<div class="cf"><div class="cf-top">{k}</div>{STAR}
<div class="cf-title">{title}</div><div class="cf-rule"></div><div class="cf-ref">{ref}</div></div>'''

def back_day(d):
    _, _, ref, head, guess, thought, dig, act, pray = d
    sec = lambda t, x: f'<div class="lab">{t}</div><div class="txt">{x}</div>'
    return f'''<div class="cb"><div class="cb-head">{head}</div>
{sec("Guess first", guess)}{sec("Today’s thought", thought)}{sec("Dig deeper", dig)}{sec("Today’s action", act)}{sec("Today’s prayer", pray)}
<div class="cb-foot">© 2026 Beyond the Manger</div></div>'''

def front_cover():
    return f'''<div class="cf art"><img src="file://{ASSETS}/cover.jpg"><div class="art-shade"></div>
<div class="art-text"><div class="cf-kick">A family Advent</div><div class="art-title">25 Days<br>of Jesus</div>
<div class="art-sub">Knowing the One<br>We Celebrate</div></div></div>'''

def front_howto():
    return '''<div class="cf plain"><div class="cf-top">How to use</div><div class="howto">
<p><b>1. Guess.</b> Lay the card front side down. A leader reads the clue on the back.</p>
<p><b>2. Reveal.</b> Turn the card over and read the Scripture.</p>
<p><b>3. Talk.</b> Share the thought and the Dig Deeper question.</p>
<p><b>4. Do and pray.</b> Try the action, then pray.</p>
<p><b>All ages:</b> Younger kids can guess and draw the name. Older kids can read, answer Dig Deeper, or lead the night.</p>
<p>Busy night? Save the action for the weekend.</p></div></div>'''

def front_names():
    li = "".join(f"<div>{n}</div>" for n in NAMES)
    return f'<div class="cf plain"><div class="cf-top">Names we’ve learned</div>{STAR}<div class="names">{li}</div></div>'

def front_cta():
    return f'''<div class="cf art"><img src="file://{ASSETS}/cover.jpg"><div class="art-shade"></div>
<div class="art-text"><div class="cf-kick">Go deeper</div><div class="art-title bm">Beyond<br>the Manger</div>
<div class="art-sub">A Detailed Look into the Story<br>of the Promised King</div></div></div>'''

def back_logo():
    return f'<div class="cb logo">{STAR}<div class="logo-t">25 Days of Jesus</div><div class="logo-s">A free companion to<br><b>Beyond the Manger</b></div><div class="cb-foot">© 2026 Beyond the Manger</div></div>'

def back_cta():
    return f'''<div class="cb"><div class="cb-head">Beyond the Manger</div>
<div class="txt" style="margin-top:6px">Loved these cards? Keep going with the full curriculum: seven lessons through Matthew 1–2 and Luke 1–2, from the promised King to the road home to Nazareth.</div>
<div class="lab">What’s inside</div>
<ul class="inc"><li>Teacher Edition with teaching notes</li><li>Student activity pages for every lesson</li><li>Maps and painted scenes</li><li>Page-turning flip book</li><li>Printable lesson packs</li></ul>
<div class="lab">Where to find it</div><div class="txt"><b>{STORE}</b></div>
<div class="cb-foot">© 2026 Beyond the Manger</div></div>'''

# 32 slots on 4 sheets
os.environ.setdefault("ART", ASSETS)
import advent_calendar as _calmod  # noqa
fronts = [_calmod.card_front(os.environ.get("COVER_VERSION", "3")), front_howto()] + [front_day(d) for d in DAYS] + [front_names(), front_cta()]
backs  = [back_logo(), back_logo()] + [back_day(d) for d in DAYS] + [back_logo(), back_cta()]
while len(fronts) < 32:
    fronts.append(""); backs.append("")

def cell(r, c, inner, cls=""):
    x, y = M + c*CW, M + r*CH
    return f'<div class="cell {cls}" style="left:{x}in;top:{y}in">{inner}</div>'

def cutlines(filled):
    s = ""
    for k in range(5):
        s += f'<div class="vl" style="left:{M+k*CW}in"></div>'
    for k in range(3):
        s += f'<div class="hl" style="top:{M+k*CH}in"></div>'
    return s

pages = []
# page 1 cover: advent calendar (version chosen in COVER_VERSION)
COVER_VERSION = os.environ.get("COVER_VERSION", "3")
import subprocess, re as _re
_cal = os.path.join(os.path.dirname(os.path.abspath(__file__)), "_cal.html")
subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "advent_calendar.py"), os.environ.get("ART", ASSETS), _cal, COVER_VERSION], check=True)
_c = open(_cal).read()
CAL_CSS = _re.search(r"<style>(.*)</style>", _c, _re.S).group(1)
pages.append(_re.search(r"<body>(.*)</body>", _c, _re.S).group(1))

# page 2 instructions
pages.append('''<div class="page info"><div class="band"><div class="kick">25 Days of Jesus</div><h2>Download &amp; Print</h2><div class="gold"></div></div>
<div class="info-body"><div class="two">
<div><h3>Two-sided printer</h3><ol>
<li>Use letter-size (8.5 × 11 in) cardstock.</li>
<li>Print <b>pages 3 to 10 only</b>.</li>
<li>Choose <b>Landscape</b> and <b>100% / Actual size</b>. Turn off “Fit to page.”</li>
<li>Choose <b>two-sided, flip on short edge</b>.</li>
<li><b>Test first:</b> print pages 3 to 4 on plain paper. Hold the sheet up to a window. The Day 1 clue should sit right behind the Day 1 card, right side up.</li>
</ol>
<div class="fix"><b>Backs upside down, or behind the wrong card?</b> The printer flipped on the long edge. Change the setting to <b>short edge</b> and print the test again.</div></div>
<div><h3>No two-sided printer?</h3><ol>
<li>Print <b>pages 11 to 18 only</b>, one-sided, Landscape, 100%.</li>
<li>Cut out each pair along the solid gray lines.</li>
<li>Fold on the dotted line so the printing is on the outside.</li>
<li>Glue the halves together. A glue stick works well.</li>
</ol>
<h3>Cutting the two-sided cards</h3><ol>
<li>With the card fronts facing up, cut along the thin gray lines.</li>
<li>You’ll have 25 daily cards, a cover card, a how-to card, a names card, and a bonus card.</li>
</ol></div></div>
<div class="use"><b>Each day:</b> lay the card front side down, read the clue on the back, and let everyone guess. Then turn it over. An adult should handle any candles.</div>
<div class="cta-strip"><div><div class="kick">Want to go deeper?</div><div class="cta-t">Beyond the Manger</div><div class="cta-s">A Detailed Look into the Story of the Promised King. Seven lessons through Matthew 1–2 and Luke 1–2.</div></div><div class="cta-r">''' + STORE + '''</div></div>
<div class="legal">© 2026 Athena Bryan. Beyond the Manger. These cards are free to print for your own family, church, or class. Please don’t sell them or post the file elsewhere.</div>
</div></div>''')

# pages 3-10 duplex sheets
for s in range(4):
    f = cutlines(True)
    b = ""
    for i in range(8):
        r, c = divmod(i, 4)
        slot = s*8 + i
        f += cell(r, c, fronts[slot])
        b += cell(r, 3-c, backs[slot])   # mirrored for short-edge flip
    pages.append(f'<div class="page sheet">{f}<div class="pnum">Sheet {s+1} · front</div></div>')
    pages.append(f'<div class="page sheet">{b}<div class="pnum">Sheet {s+1} · back</div></div>')

# pages 11-18 fold-and-glue (one-sided)
pairs = [(fronts[i], backs[i]) for i in range(29)]
FW = 2.625; FH = 4.0
gx = (11 - 4*FW - 0.25)/2   # two pairs per row with 0.25 gutter
gy = (8.5 - 2*FH - 0.2)/2
for p in range(0, len(pairs), 4):
    h = ""
    for j, (fr, bk) in enumerate(pairs[p:p+4]):
        r, c = divmod(j, 2)
        x = gx + c*(2*FW + 0.25); y = gy + r*(FH + 0.2)
        h += f'<div class="pair" style="left:{x}in;top:{y}in"><div class="cell" style="left:0;top:0">{fr}</div><div class="cell" style="left:{FW}in;top:0">{bk}</div><div class="fold"></div></div>'
    pages.append(f'<div class="page sheet">{h}<div class="pnum">One-sided option · cut, fold, glue</div></div>')

# final page: CTA
pages.append(f'''<div class="page cover"><div class="cv-art"><img src="file://{ASSETS}/cover.jpg"></div>
<div class="cv-panel"><div class="cv-kick">An in-depth Bible curriculum</div><h1 class="bm">Beyond<br>the Manger</h1><div class="cv-sub">A Detailed Look into the Story of the Promised King</div><div class="cv-rule"></div>
<div class="cv-line">Seven lessons through Matthew 1–2 and Luke 1–2, for families, homeschools, and church classes.</div>
<ul class="cv-inc"><li>Teacher Edition with teaching notes</li><li>Student activity pages for every lesson</li><li>Maps and painted scenes</li><li>Page-turning flip book and printable lesson packs</li></ul>
<div class="cv-store">{STORE}</div></div>
<div class="cv-bot">© 2026 Beyond the Manger</div></div>''')

css = open(os.path.join(os.path.dirname(__file__), "cards.css")).read()
html = f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>25 Days of Jesus</title><base href="file://{os.path.dirname(os.path.abspath(__file__))}/"><style>{css}{CAL_CSS}</style></head><body>{"".join(pages)}</body></html>'
open(OUT, "w").write(html)
print(len(pages), "pages")
