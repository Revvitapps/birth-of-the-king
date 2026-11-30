import os
ASSETS=os.environ.get("ART","art")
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
<div class="lab">1. Guess</div><div class="txt">Lay the card front side down. A leader reads the clue on the back.</div>
<div class="lab">2. Reveal</div><div class="txt">Turn the card over and read the Scripture.</div>
<div class="lab">3. Talk</div><div class="txt">Share the thought and the Dig Deeper question.</div>
<div class="lab">4. Do and pray</div><div class="txt">Try the action, then pray.</div>
<div class="lab">All ages</div><div class="txt">Younger kids can guess and draw the name. Older kids can read, answer Dig Deeper, or lead the night. Busy night? Save the action for the weekend.</div>
<div class="cb-foot">© 2026 Beyond the Manger</div></div>'''

