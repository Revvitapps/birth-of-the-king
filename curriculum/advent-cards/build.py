"""Build 25 Days of Jesus (Beyond the Manger edition) as HTML for Chromium PDF."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from cards import DAYS, NAMES

ASSETS = sys.argv[1]          # folder with cover.jpg, fhk_logo.png
OUT = sys.argv[2]
STORE = "Search “Beyond the Manger” on Etsy"

# card sheets: 8.5 x 11 portrait, 0.25in margins, 3 x 3 cells of 2.667 x 3.5
M, CW, CH = 0.25, 8.0/3, 3.5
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
    return f'''<div class="cf art"><img src="file://{os.environ.get('ART', ASSETS)}/cta_card.jpg">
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
    return f'''<div class="cf art"><img src="file://{os.environ.get('ART', ASSETS)}/cta_card.jpg">
<div class="art-text"><div class="cf-kick">Go deeper</div><div class="art-title bm">Beyond<br>the Manger</div>
<div class="art-sub">A Detailed Look into the Story<br>of the Promised King</div></div></div>'''

def back_howto():
    return '''<div class="cb howto-b"><div class="cb-head">How to use these cards</div>
<div class="lab">1. Fold</div><div class="txt">Fold each day card in half on the dashed line, with the clue on the outside.</div>
<div class="lab">2. Punch and hang</div><div class="txt">Punch the two circles through both layers. Hang the cards in order on a ribbon or ring.</div>
<div class="lab">3. Guess</div><div class="txt">Each night, read the clue on the outside and let everyone guess.</div>
<div class="lab">4. Lift and reveal</div><div class="txt">Lift the card open to see His name and the Scripture. Talk through the thought and Dig Deeper question.</div>
<div class="lab">5. Do and pray</div><div class="txt">Flip to the back for today’s action and prayer.</div>
<div class="cb-foot">© 2026 Beyond the Manger</div></div>'''

def back_logo():
    return f'<div class="cb logo">{STAR}<div class="logo-t">25 Days of Jesus</div><div class="logo-s">A free companion to<br><b>Beyond the Manger</b></div><div class="cb-foot">© 2026 Beyond the Manger</div></div>'

def back_cta():
    return f'''<div class="cb"><div class="cb-head">Beyond the Manger</div>
<div class="txt" style="margin-top:6px">Loved these cards? Keep going with the full curriculum: seven lessons through Matthew 1–2 and Luke 1–2, from the promised King to the road home to Nazareth.</div>
<div class="lab">What’s inside</div>
<ul class="inc"><li>Teacher Edition with teaching notes</li><li>Student activity pages for every lesson</li><li>Maps and painted scenes</li><li>Page-turning flip book</li><li>Printable lesson packs</li></ul>
<div class="lab">Where to find it</div><div class="txt"><b>{STORE}</b></div>
<div class="cb-foot">© 2026 Beyond the Manger</div></div>'''

# 27 cards on 3 sheets: cover card (how-to on back), 25 days, Beyond the Manger card
os.environ.setdefault("ART", ASSETS)
import advent_calendar as _calmod  # noqa
_calmod.CARD_WH = (CW - 0.22, CH - 0.22)
import reveal as _rv, fold as _fd
fronts = [_rv.r2()] + [_fd.flat_B(n) for n in range(1, 26)] + [front_cta()]
backs  = [back_howto()] + [_fd.flat_A(n) for n in range(1, 26)] + [back_cta()]
assert len(fronts) == 27

def cell(r, c, inner, cls=""):
    x, y = M + c*CW, M + r*CH
    return f'<div class="cell {cls}" style="left:{x}in;top:{y}in">{inner}</div>'

def cutlines(filled):
    s = ""
    for k in range(4):
        s += f'<div class="vl" style="left:{M+k*CW}in"></div>'
    for k in range(4):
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
ART_DIR = os.environ.get("ART", ASSETS)
pages.append(f'''<div class="page cover arch-cover"><div class="ac-sky"><i style="left:45.2%;top:56.0%;background:#bbb4a3;transform:scale(0.77)"></i><i style="left:50.8%;top:58.7%;background:#636673;transform:scale(0.81)"></i><i style="left:63.0%;top:79.3%;background:#585c6d;transform:scale(0.64)"></i><i style="left:9.1%;top:81.0%;background:#9f9b94;transform:scale(0.43)"></i><i style="left:98.2%;top:96.5%;background:#9b9891;transform:scale(0.89)"></i><i style="left:15.7%;top:1.5%;background:#8c8a89;transform:scale(0.45)"></i><i style="left:19.0%;top:24.2%;background:#51576a;transform:scale(0.77)"></i><i style="left:44.1%;top:84.2%;background:#8c8a89;transform:scale(0.91)"></i><i style="left:50.0%;top:66.2%;background:#838284;transform:scale(0.62)"></i><i style="left:99.8%;top:99.6%;background:#b0ab9d;transform:scale(0.97)"></i><i style="left:31.5%;top:23.0%;background:#70717a;transform:scale(0.46)"></i><i style="left:76.6%;top:40.0%;background:#b3ad9e;transform:scale(0.71)"></i><i style="left:95.8%;top:84.7%;background:#4d5367;transform:scale(0.57)"></i><i style="left:91.0%;top:47.0%;background:#c2baa6;transform:scale(0.72)"></i><i style="left:7.3%;top:62.9%;background:#aaa59a;transform:scale(0.62)"></i><i style="left:8.7%;top:33.3%;background:#bfb8a5;transform:scale(1.01)"></i><i style="left:11.8%;top:24.6%;background:#5a5e6e;transform:scale(0.45)"></i><i style="left:79.7%;top:17.8%;background:#908e8c;transform:scale(0.76)"></i><i style="left:19.1%;top:73.2%;background:#5c606f;transform:scale(0.91)"></i><i style="left:11.7%;top:42.1%;background:#676a75;transform:scale(0.62)"></i><i style="left:97.1%;top:80.3%;background:#72737b;transform:scale(1.11)"></i><i style="left:21.1%;top:39.4%;background:#b3ad9e;transform:scale(0.91)"></i><i style="left:10.0%;top:98.9%;background:#676a75;transform:scale(0.61)"></i><i style="left:77.3%;top:32.9%;background:#70717a;transform:scale(0.46)"></i><i style="left:9.0%;top:58.3%;background:#696c76;transform:scale(0.88)"></i><i style="left:37.2%;top:45.3%;background:#bfb8a5;transform:scale(0.79)"></i><i style="left:57.5%;top:86.7%;background:#636673;transform:scale(0.52)"></i><i style="left:90.8%;top:81.8%;background:#6b6d78;transform:scale(0.55)"></i><i style="left:73.9%;top:94.0%;background:#656874;transform:scale(1.16)"></i><i style="left:88.2%;top:60.4%;background:#7f7f82;transform:scale(0.48)"></i><i style="left:3.9%;top:96.3%;background:#696c76;transform:scale(0.96)"></i><i style="left:25.7%;top:82.4%;background:#94928e;transform:scale(0.63)"></i><i style="left:17.5%;top:72.0%;background:#565a6c;transform:scale(0.58)"></i><i style="left:55.9%;top:85.2%;background:#96948f;transform:scale(0.62)"></i><i style="left:91.7%;top:20.4%;background:#4f5568;transform:scale(0.62)"></i><i style="left:44.6%;top:6.0%;background:#636673;transform:scale(0.70)"></i><i style="left:57.2%;top:13.2%;background:#78797f;transform:scale(1.11)"></i><i style="left:98.0%;top:65.7%;background:#9f9b94;transform:scale(0.87)"></i><i style="left:14.0%;top:3.5%;background:#4f5568;transform:scale(1.13)"></i><i style="left:70.1%;top:96.3%;background:#4f5568;transform:scale(0.91)"></i><i style="left:48.2%;top:73.0%;background:#74757c;transform:scale(1.20)"></i><i style="left:7.5%;top:54.6%;background:#a6a197;transform:scale(1.12)"></i><i style="left:73.7%;top:70.4%;background:#aca79b;transform:scale(1.13)"></i><i style="left:35.2%;top:68.5%;background:#b9b2a2;transform:scale(1.10)"></i><i style="left:41.7%;top:79.1%;background:#b3ad9e;transform:scale(0.86)"></i><i style="left:62.5%;top:38.2%;background:#92908d;transform:scale(0.89)"></i><i style="left:8.0%;top:63.9%;background:#c4bca8;transform:scale(1.10)"></i><i style="left:72.8%;top:38.8%;background:#a39f96;transform:scale(0.86)"></i><i style="left:44.1%;top:83.8%;background:#585c6d;transform:scale(1.00)"></i><i style="left:3.0%;top:60.1%;background:#858486;transform:scale(0.58)"></i><i style="left:69.8%;top:49.7%;background:#96948f;transform:scale(1.14)"></i><i style="left:25.6%;top:1.1%;background:#72737b;transform:scale(0.94)"></i><i style="left:20.3%;top:17.0%;background:#b9b2a2;transform:scale(0.93)"></i><i style="left:44.2%;top:89.2%;background:#74757c;transform:scale(0.93)"></i><i style="left:19.9%;top:43.1%;background:#aca79b;transform:scale(1.13)"></i><i style="left:88.0%;top:38.4%;background:#92908d;transform:scale(0.65)"></i><i style="left:13.6%;top:49.6%;background:#b0ab9d;transform:scale(1.08)"></i><i style="left:71.1%;top:95.0%;background:#6d6f79;transform:scale(0.54)"></i><i style="left:45.1%;top:27.5%;background:#676a75;transform:scale(0.73)"></i><i style="left:62.6%;top:49.4%;background:#72737b;transform:scale(1.07)"></i><i style="left:98.2%;top:45.2%;background:#565a6c;transform:scale(0.43)"></i><i style="left:87.3%;top:4.1%;background:#a19d95;transform:scale(0.86)"></i><i style="left:30.9%;top:79.2%;background:#4f5568;transform:scale(0.51)"></i><i style="left:45.5%;top:2.5%;background:#b0ab9d;transform:scale(0.59)"></i><i style="left:14.1%;top:4.7%;background:#999690;transform:scale(0.76)"></i><i style="left:63.0%;top:65.5%;background:#aca79b;transform:scale(1.17)"></i><i style="left:68.4%;top:19.9%;background:#858486;transform:scale(0.54)"></i><i style="left:1.1%;top:47.2%;background:#a19d95;transform:scale(0.54)"></i><i style="left:27.2%;top:34.6%;background:#9f9b94;transform:scale(0.82)"></i><i style="left:61.4%;top:75.6%;background:#7d7d81;transform:scale(1.03)"></i><i style="left:90.6%;top:8.7%;background:#bbb4a3;transform:scale(0.98)"></i><i style="left:13.0%;top:45.4%;background:#96948f;transform:scale(1.13)"></i><i style="left:37.7%;top:56.9%;background:#b5ae9f;transform:scale(1.04)"></i><i style="left:94.4%;top:46.4%;background:#9b9891;transform:scale(0.56)"></i><i style="left:72.2%;top:81.8%;background:#999690;transform:scale(0.97)"></i><i style="left:21.3%;top:90.0%;background:#c2baa6;transform:scale(1.18)"></i><i style="left:53.7%;top:79.1%;background:#74757c;transform:scale(1.13)"></i><i style="left:85.6%;top:34.9%;background:#585c6d;transform:scale(0.75)"></i><i style="left:55.0%;top:76.8%;background:#878687;transform:scale(0.42)"></i><i style="left:80.9%;top:6.4%;background:#aca79b;transform:scale(0.54)"></i><i style="left:33.5%;top:78.8%;background:#5e6271;transform:scale(0.52)"></i><i style="left:51.7%;top:72.4%;background:#b0ab9d;transform:scale(0.95)"></i><i style="left:94.6%;top:49.3%;background:#bdb6a4;transform:scale(0.47)"></i><i style="left:22.1%;top:52.7%;background:#70717a;transform:scale(0.98)"></i><i style="left:63.9%;top:52.3%;background:#b0ab9d;transform:scale(0.85)"></i><i style="left:31.2%;top:38.1%;background:#b0ab9d;transform:scale(1.12)"></i><i style="left:20.8%;top:85.1%;background:#bfb8a5;transform:scale(0.82)"></i><i style="left:57.3%;top:20.1%;background:#8c8a89;transform:scale(0.80)"></i><i style="left:60.5%;top:2.8%;background:#bfb8a5;transform:scale(0.81)"></i><i style="left:40.1%;top:80.1%;background:#908e8c;transform:scale(0.79)"></i><i style="left:69.1%;top:6.6%;background:#8e8c8a;transform:scale(0.73)"></i><i style="left:95.7%;top:92.3%;background:#6d6f79;transform:scale(0.78)"></i><i style="left:12.7%;top:43.4%;background:#aea99c;transform:scale(1.12)"></i><i style="left:47.7%;top:31.7%;background:#656874;transform:scale(0.89)"></i><i style="left:92.5%;top:12.9%;background:#aaa59a;transform:scale(0.42)"></i><i style="left:19.4%;top:22.7%;background:#9f9b94;transform:scale(0.66)"></i><i style="left:35.5%;top:62.0%;background:#5a5e6e;transform:scale(0.98)"></i><i style="left:12.3%;top:51.0%;background:#6b6d78;transform:scale(0.56)"></i><i style="left:53.0%;top:43.7%;background:#7a7b80;transform:scale(0.73)"></i><i style="left:52.9%;top:16.0%;background:#656874;transform:scale(0.91)"></i><i style="left:63.8%;top:53.0%;background:#b3ad9e;transform:scale(0.89)"></i><i style="left:85.7%;top:23.3%;background:#a6a197;transform:scale(1.05)"></i><i style="left:90.3%;top:31.6%;background:#72737b;transform:scale(1.14)"></i><i style="left:21.8%;top:99.8%;background:#b7b0a1;transform:scale(0.51)"></i><i style="left:23.9%;top:72.7%;background:#6b6d78;transform:scale(0.48)"></i><i style="left:83.2%;top:42.2%;background:#aaa59a;transform:scale(0.50)"></i><i style="left:40.3%;top:68.5%;background:#4f5568;transform:scale(0.56)"></i><i style="left:68.2%;top:91.1%;background:#bfb8a5;transform:scale(0.49)"></i><i style="left:50.6%;top:75.8%;background:#898888;transform:scale(0.95)"></i><i style="left:18.9%;top:7.1%;background:#5a5e6e;transform:scale(0.43)"></i><i style="left:55.2%;top:51.5%;background:#908e8c;transform:scale(0.52)"></i><i style="left:18.5%;top:20.4%;background:#b0ab9d;transform:scale(1.19)"></i><i style="left:92.7%;top:9.5%;background:#53586b;transform:scale(1.16)"></i><i style="left:46.2%;top:76.5%;background:#74757c;transform:scale(0.77)"></i><i style="left:51.5%;top:43.0%;background:#94928e;transform:scale(0.41)"></i><i style="left:70.1%;top:84.4%;background:#636673;transform:scale(0.76)"></i><i style="left:73.9%;top:40.5%;background:#656874;transform:scale(0.53)"></i><i style="left:51.3%;top:1.5%;background:#b7b0a1;transform:scale(1.04)"></i><i style="left:70.5%;top:86.1%;background:#999690;transform:scale(0.72)"></i><i style="left:60.0%;top:50.4%;background:#c2baa6;transform:scale(1.04)"></i><i style="left:25.8%;top:91.1%;background:#a6a197;transform:scale(1.02)"></i><i style="left:81.5%;top:40.6%;background:#b7b0a1;transform:scale(1.10)"></i><i style="left:69.5%;top:76.7%;background:#a8a398;transform:scale(0.72)"></i><i style="left:72.3%;top:7.1%;background:#76777d;transform:scale(0.78)"></i><i style="left:1.1%;top:35.6%;background:#999690;transform:scale(0.90)"></i><i style="left:23.2%;top:94.5%;background:#9d9993;transform:scale(0.67)"></i><i style="left:66.0%;top:57.0%;background:#8c8a89;transform:scale(0.71)"></i><i style="left:100.0%;top:64.2%;background:#a19d95;transform:scale(1.01)"></i><i style="left:98.0%;top:2.3%;background:#96948f;transform:scale(0.99)"></i><i style="left:25.7%;top:40.2%;background:#53586b;transform:scale(0.56)"></i><i style="left:37.6%;top:9.8%;background:#6b6d78;transform:scale(1.12)"></i><i style="left:55.0%;top:50.8%;background:#bfb8a5;transform:scale(0.85)"></i><i style="left:99.5%;top:63.8%;background:#aea99c;transform:scale(0.46)"></i><i style="left:59.8%;top:75.9%;background:#51576a;transform:scale(1.14)"></i><i style="left:16.0%;top:47.2%;background:#606472;transform:scale(0.80)"></i><i style="left:61.1%;top:5.9%;background:#bdb6a4;transform:scale(0.74)"></i><i style="left:52.7%;top:59.8%;background:#78797f;transform:scale(0.63)"></i><i style="left:65.5%;top:56.1%;background:#70717a;transform:scale(0.97)"></i><i style="left:29.6%;top:1.4%;background:#696c76;transform:scale(0.43)"></i><i style="left:15.7%;top:75.5%;background:#7a7b80;transform:scale(1.12)"></i><i style="left:74.8%;top:5.0%;background:#c2baa6;transform:scale(1.16)"></i><i style="left:7.4%;top:90.6%;background:#818183;transform:scale(0.78)"></i><i style="left:97.3%;top:24.4%;background:#8c8a89;transform:scale(1.15)"></i><i style="left:72.3%;top:46.8%;background:#c2baa6;transform:scale(1.05)"></i><i style="left:60.4%;top:11.5%;background:#96948f;transform:scale(0.76)"></i><i style="left:20.4%;top:5.2%;background:#8c8a89;transform:scale(0.50)"></i><i style="left:44.3%;top:66.8%;background:#838284;transform:scale(0.61)"></i><i style="left:58.2%;top:42.0%;background:#aaa59a;transform:scale(0.82)"></i><i style="left:99.8%;top:95.3%;background:#a39f96;transform:scale(0.59)"></i><i style="left:11.4%;top:89.3%;background:#aaa59a;transform:scale(0.90)"></i><i style="left:35.9%;top:27.2%;background:#9f9b94;transform:scale(0.85)"></i><i style="left:59.2%;top:63.3%;background:#a6a197;transform:scale(0.55)"></i><i style="left:24.9%;top:98.0%;background:#b9b2a2;transform:scale(1.10)"></i><i style="left:4.0%;top:6.1%;background:#6d6f79;transform:scale(0.74)"></i><i style="left:62.3%;top:10.2%;background:#8e8c8a;transform:scale(0.46)"></i><i style="left:8.6%;top:67.6%;background:#8e8c8a;transform:scale(0.90)"></i><i style="left:37.3%;top:47.9%;background:#676a75;transform:scale(0.67)"></i><i style="left:74.5%;top:83.9%;background:#565a6c;transform:scale(0.50)"></i><i style="left:80.9%;top:62.4%;background:#a8a398;transform:scale(0.57)"></i><i style="left:42.4%;top:25.8%;background:#aea99c;transform:scale(0.70)"></i><i style="left:65.4%;top:98.9%;background:#74757c;transform:scale(0.84)"></i><i style="left:74.6%;top:92.1%;background:#818183;transform:scale(0.70)"></i><i style="left:9.7%;top:87.5%;background:#565a6c;transform:scale(0.47)"></i><i style="left:56.4%;top:48.5%;background:#9f9b94;transform:scale(0.64)"></i><i style="left:77.6%;top:7.6%;background:#676a75;transform:scale(0.93)"></i><i style="left:8.2%;top:30.4%;background:#a39f96;transform:scale(0.96)"></i><i style="left:28.3%;top:14.3%;background:#78797f;transform:scale(0.98)"></i><i style="left:36.6%;top:11.7%;background:#a19d95;transform:scale(0.86)"></i><i style="left:91.9%;top:94.0%;background:#b9b2a2;transform:scale(0.75)"></i><i style="left:80.3%;top:30.5%;background:#72737b;transform:scale(0.72)"></i><i style="left:93.5%;top:89.5%;background:#6b6d78;transform:scale(0.69)"></i><i style="left:36.6%;top:36.3%;background:#7d7d81;transform:scale(0.71)"></i><i style="left:19.5%;top:56.4%;background:#aca79b;transform:scale(0.83)"></i><i style="left:83.6%;top:56.3%;background:#636673;transform:scale(1.01)"></i><i style="left:88.1%;top:28.1%;background:#4f5568;transform:scale(0.81)"></i><i style="left:54.4%;top:56.7%;background:#bfb8a5;transform:scale(0.92)"></i><i style="left:80.4%;top:6.4%;background:#8e8c8a;transform:scale(1.03)"></i><i style="left:8.4%;top:8.2%;background:#a6a197;transform:scale(1.12)"></i><i style="left:8.5%;top:63.4%;background:#5e6271;transform:scale(1.00)"></i><i style="left:64.9%;top:24.5%;background:#676a75;transform:scale(1.01)"></i><i style="left:52.2%;top:76.5%;background:#7d7d81;transform:scale(0.67)"></i><i style="left:96.8%;top:67.2%;background:#878687;transform:scale(0.83)"></i><i style="left:72.1%;top:70.8%;background:#b9b2a2;transform:scale(0.73)"></i><i style="left:82.6%;top:66.7%;background:#b3ad9e;transform:scale(1.04)"></i><i style="left:83.4%;top:88.9%;background:#bfb8a5;transform:scale(0.91)"></i><i style="left:52.4%;top:71.0%;background:#aca79b;transform:scale(0.74)"></i><i style="left:42.0%;top:14.6%;background:#a6a197;transform:scale(1.19)"></i><i style="left:37.6%;top:16.8%;background:#656874;transform:scale(0.74)"></i><i style="left:29.2%;top:97.0%;background:#53586b;transform:scale(0.65)"></i><i style="left:11.5%;top:64.8%;background:#aaa59a;transform:scale(0.54)"></i><i style="left:6.2%;top:45.9%;background:#92908d;transform:scale(1.13)"></i><i style="left:3.6%;top:10.9%;background:#636673;transform:scale(0.57)"></i><i style="left:23.5%;top:71.7%;background:#94928e;transform:scale(0.58)"></i><i style="left:18.5%;top:28.1%;background:#606472;transform:scale(1.01)"></i><i style="left:31.2%;top:54.8%;background:#aea99c;transform:scale(0.78)"></i><i style="left:26.0%;top:88.7%;background:#b9b2a2;transform:scale(0.67)"></i><i style="left:54.7%;top:95.7%;background:#878687;transform:scale(0.58)"></i><i style="left:5.0%;top:94.8%;background:#aca79b;transform:scale(0.71)"></i><i style="left:52.8%;top:51.6%;background:#6d6f79;transform:scale(1.19)"></i><i style="left:65.8%;top:23.8%;background:#4f5568;transform:scale(0.78)"></i><i style="left:37.2%;top:79.7%;background:#a19d95;transform:scale(0.88)"></i><i style="left:15.7%;top:15.7%;background:#74757c;transform:scale(0.61)"></i><i style="left:86.9%;top:51.6%;background:#999690;transform:scale(1.19)"></i><i style="left:26.7%;top:53.5%;background:#5e6271;transform:scale(1.02)"></i><i style="left:0.1%;top:82.1%;background:#b3ad9e;transform:scale(1.06)"></i><i style="left:8.2%;top:27.0%;background:#a19d95;transform:scale(0.48)"></i><i style="left:48.0%;top:46.9%;background:#bfb8a5;transform:scale(0.87)"></i><i style="left:85.7%;top:30.4%;background:#aaa59a;transform:scale(0.73)"></i><i style="left:91.7%;top:9.1%;background:#aea99c;transform:scale(0.57)"></i><i style="left:54.3%;top:52.6%;background:#606472;transform:scale(1.07)"></i><i style="left:31.1%;top:31.1%;background:#565a6c;transform:scale(0.64)"></i><i style="left:46.7%;top:71.5%;background:#78797f;transform:scale(0.95)"></i><i style="left:10.6%;top:39.4%;background:#838284;transform:scale(1.17)"></i><i style="left:83.0%;top:65.4%;background:#4f5568;transform:scale(0.70)"></i><i style="left:71.0%;top:23.7%;background:#908e8c;transform:scale(0.77)"></i><i style="left:1.0%;top:99.2%;background:#aca79b;transform:scale(0.57)"></i><i style="left:61.6%;top:29.0%;background:#7a7b80;transform:scale(0.83)"></i><i style="left:29.8%;top:33.7%;background:#7d7d81;transform:scale(0.93)"></i><i style="left:25.6%;top:20.0%;background:#a39f96;transform:scale(0.66)"></i><i style="left:94.5%;top:56.3%;background:#a39f96;transform:scale(0.67)"></i></div>
<div class="ac-frame"></div>
<div class="ac-door">
  <div class="ac-leaf l"><div class="ac-lperf"></div><div class="ac-pull"></div></div>
  <div class="ac-leaf r"><div class="ac-lperf"></div><div class="ac-pull"></div></div>
  <div class="ac-perf"></div>
  <div class="ac-arch"><img src="file://{ART_DIR}/l2_birth.jpg"></div>
  <div class="ac-tag">25</div>
</div>
<div class="ac-panel"><div class="cv-kick">A family Advent</div><h1>25 Days<br>of Jesus</h1><div class="cv-sub">Knowing the One We Celebrate</div><div class="cv-rule"></div>
<div class="cv-line">25 printable cards: one for each day, December 1 to 25</div>
<div class="cv-line">A free companion to <b>Beyond the Manger</b></div>
<div class="cv-free">Free for your family, church, or class. Please don’t sell.</div></div>
<div class="ac-foot">© 2026 Beyond the Manger</div></div>''')

# page 2 instructions
pages.append('''<div class="page info"><div class="band"><div class="kick">25 Days of Jesus</div><h2>Download &amp; Print</h2><div class="gold"></div></div>
<div class="info-body"><div class="two">
<div><h3>Two-sided printer</h3><ol>
<li>Use letter-size (8.5 × 11 in) cardstock.</li>
<li>Print <b>pages 3 to 8 only</b>.</li>
<li>Choose <b>Portrait</b> and <b>100% / Actual size</b>. Turn off “Fit to page.”</li>
<li>Choose <b>two-sided, flip on long edge</b> (the usual setting).</li>
<li><b>Test first:</b> print pages 3 to 4 on plain paper. Hold the sheet up to a window. Each Day 1 panel should sit right behind its matching Day 1 panel.</li>
</ol>
<div class="fix"><b>Backs upside down, or behind the wrong card?</b> The printer flipped on the short edge. Change the setting to <b>long edge</b> and print the test again.</div></div>
<div><h3>Cut, fold, and hang</h3><ol>
<li>Cut along the thin gray lines. You’ll have 27 cards: a cover card with how-to steps on the back, 25 daily cards, and a Beyond the Manger card.</li>
<li>Fold each daily card in half on the dashed line, clue on the outside.</li>
<li>Punch the two circles through both layers, then hang the cards in order on a ribbon or ring.</li>
</ol></div></div>
<div class="use"><b>Each day:</b> read the clue on the outside and let everyone guess. Lift the card open to reveal His name, then flip it over for the action and prayer. An adult should handle any candles.</div>
<div class="cta-strip"><div><div class="kick">Want to go deeper?</div><div class="cta-t">Beyond the Manger</div><div class="cta-s">A Detailed Look into the Story of the Promised King. Seven lessons through Matthew 1–2 and Luke 1–2.</div></div><div class="cta-r">''' + STORE + '''</div></div>
<div class="legal">© 2026 Athena Bryan. Beyond the Manger. These cards are free to print for your own family, church, or class. Please don’t sell them or post the file elsewhere.</div>
</div></div>''')

# pages 3-10 duplex sheets
for s in range(3):
    f = cutlines(True)
    b = ""
    for i in range(9):
        r, c = divmod(i, 3)
        slot = s*9 + i
        f += cell(r, c, fronts[slot])
        b += cell(r, 2-c, backs[slot])   # mirrored for long-edge flip (portrait)
    pages.append(f'<div class="page sheet">{f}<div class="pnum">Sheet {s+1} · front</div></div>')
    pages.append(f'<div class="page sheet">{b}<div class="pnum">Sheet {s+1} · back</div></div>')

# final page: CTA
pages.append(f'''<div class="page cover"><div class="cv-art"><img src="file://{ASSETS}/cover.jpg"></div>
<div class="cv-panel"><div class="cv-kick">An in-depth Bible curriculum</div><h1 class="bm">Beyond<br>the Manger</h1><div class="cv-sub">A Detailed Look into the Story of the Promised King</div><div class="cv-rule"></div>
<div class="cv-line">Seven lessons through Matthew 1–2 and Luke 1–2, for families, homeschools, and church classes.</div>
<ul class="cv-inc"><li>Teacher Edition with teaching notes</li><li>Student activity pages for every lesson</li><li>Maps and painted scenes</li><li>Page-turning flip book and printable lesson packs</li></ul>
<div class="cv-store">{STORE}</div></div>
<div class="cv-bot">© 2026 Beyond the Manger</div></div>''')

if os.environ.get("TEST"):
    pages = [p.replace('Sheet 1 · front', 'TEST PRINT · print both pages: two-sided, flip on long edge').replace('Sheet 1 · back', 'TEST PRINT · back') for p in pages[2:4]]
css = open(os.path.join(os.path.dirname(__file__), "cards.css")).read() + _rv.CSS + _fd.CSS + open(os.path.join(os.path.dirname(__file__), "cards.css")).read().split("/* FINAL */")[-1]
html = f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>25 Days of Jesus</title><base href="file://{os.path.dirname(os.path.abspath(__file__))}/"><style>{css}{CAL_CSS}</style></head><body>{"".join(pages)}</body></html>'
open(OUT, "w").write(html)
print(len(pages), "pages")
