"""Builds the Grade 8 Dance site from tools/lessons.py.
Run from anywhere:  python3 tools/build.py
Writes index.html, overview.html and one page per lesson into the repo root.
"""
import html, os
from lessons import LESSONS, SECT

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAND = 'https://gdrutz-blip.github.io/random/'
esc = html.escape

HEAD = '''<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito+Sans:wght@400;600;700&family=Rubik:wght@500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">'''

TICK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'


def render_cards(cards):
    out = ''
    for label, big, text in cards:
        inner = f'<p class="label">{esc(label)}</p>'
        if big:
            inner += f'<p class="big">{esc(big)}</p>'
        inner += f'<p class="ctext">{esc(text)}</p>'
        out += f'<section class="card challenge">{inner}</section>'
    return out


def render_notes(l):
    out = ''
    if l['groups']:
        hint, items = l['groups']
        lis = ''.join(f'<li>{esc(x)}</li>' for x in items)
        out += (f'<div class="nblock"><div class="nhead"><h3>Group prompts</h3>'
                f'<button class="copy" data-copy="{esc(chr(10).join(items), quote=True)}">Copy list</button></div>'
                f'<p class="hint">{esc(hint)}</p><ol>{lis}</ol></div>')
    rows = ''.join(f'<div class="prow"><dt>{esc(k)}</dt><dd>{esc(v)}</dd></div>' for k, v in l['plan'])
    out += f'<div class="nblock"><div class="nhead"><h3>Lesson plan</h3></div><dl class="plan">{rows}</dl></div>'
    return out


def lesson_page(i, l):
    prev = LESSONS[i - 1]['id'] if i > 0 else None
    nxt = LESSONS[i + 1]['id'] if i < len(LESSONS) - 1 else None
    crit = ''.join(f'<li>{TICK}<span>{esc(c)}</span></li>' for c in l['crit'])
    build = ''.join(f'<li><span class="num">{n}</span><span>{esc(b)}</span></li>' for n, b in enumerate(l['build'], 1))
    nav_prev = f'<a class="btn" href="{prev}.html" title="Previous (←)">‹ Prev</a>' if prev else '<span class="btn off">‹ Prev</span>'
    nav_next = f'<a class="btn" href="{nxt}.html" title="Next (→)">Next ›</a>' if nxt else '<span class="btn off">Next ›</span>'
    return f'''<!doctype html><html lang="en"><head>{HEAD}<title>{esc(l['title'])} · Dance</title></head>
<body class="lesson-page" data-rand="{RAND}">
<header class="bar"><a class="home" href="index.html">☰ All lessons</a><div class="spacer"></div>
{nav_prev}{nav_next}
<button class="btn tgl" id="tn" aria-pressed="false" title="Teacher notes (N)">Teacher notes</button>
<button class="btn tgl" id="tr" aria-pressed="false" title="Randomizer (R)">Randomizer</button></header>
<div class="stage"><main class="lesson" id="lesson"><div class="wrap">
<div class="titlerow"><p class="eyebrow">Dance · Lesson {i + 1}</p><h1>{esc(l['title'])}</h1></div>
<div class="cols"><div class="col">
<section class="card goal"><p class="label">Learning goal</p><p class="goaltext">{esc(l['goal'])}</p></section>
<section class="card crit"><p class="label">Success criteria</p><ul>{crit}</ul></section></div>
<div class="col">{render_cards(l['cards'])}
<section class="card build"><p class="label">Build</p><ol>{build}</ol></section></div></div>
<section class="notes" id="notes" hidden><h2>Teacher notes</h2>{render_notes(l)}<p class="hint">Curriculum: Ontario Grade 8 Dance {esc(l['ex'])}</p></section>
</div></main>
<aside class="rpanel" id="rpanel" hidden><div class="rbar"><strong>Randomizer</strong><a href="{RAND}" target="_blank" rel="noopener">Open in new tab ↗</a></div><iframe id="rframe" title="Randomizer" data-src="{RAND}"></iframe></aside></div>
<script src="assets/app.js"></script></body></html>'''


def bar_index(title):
    return (f'<header class="bar"><a class="home" href="index.html">{esc(title)}</a><div class="spacer"></div>'
            f'<a class="btn" href="overview.html">Unit overview</a>'
            f'<a class="btn" href="{RAND}" target="_blank" rel="noopener">Randomizer ↗</a></header>')


def index_page():
    secs = ''
    for j, (name, blurb) in enumerate(SECT):
        cards = ''
        for i, l in enumerate(LESSONS):
            if l['sec'] == j:
                cards += f'<a class="lcard" href="{l["id"]}.html"><h3>{i + 1}. {esc(l["title"])}</h3><p>{esc(l["goal"])}</p></a>'
        secs += f'<section class="sec"><h2>{esc(name)}</h2><p class="blurb">{esc(blurb)}</p><div class="grid">{cards}</div></section>'
    return f'''<!doctype html><html lang="en"><head>{HEAD}<title>Grade 8 Dance</title></head>
<body class="index-page">{bar_index("Grade 8 Dance")}
<main class="wrap idx"><div class="titlerow"><p class="eyebrow">Dance</p><h1>Lessons</h1></div>
<p class="lead">Pick a lesson. Each page has the goal, success criteria and challenge for the board. Turn on <b>Randomizer</b> to split the screen, and <b>Teacher notes</b> for the plan, group prompts and music. The <a href="overview.html">unit overview</a> has the weekly routine, the Class Phrase and the culminating task.</p>
{secs}</main></body></html>'''


ROUTINE = [
    ('Setup', '3 min', 'Desks to the perimeter. Class stands in 3 circles of about 10.'),
    ('Circle', '7 min', 'A familiar game with a dance twist, then a game that teaches the week’s focus. From Lesson 5, end with the Class Phrase.'),
    ('Challenge', '3 min', 'Goal and success criteria on the board. Demo under 60 seconds. Run the randomizer; groups have 10 seconds to get to their spot. Give each group its prompt by number.'),
    ('Build', '15 min', 'Call the build steps out loud as they work. One coaching tip per group. Watch your 5–8 spotlight students.'),
    ('Sharing', '9 min', 'Last practice (2 min), share (5 min), close (2 min): name 2 great moments. Say what you saw, not who did it, if a student would be uncomfortable being named.'),
    ('Reset', '3 min', '“Reset!” Desks back to their marks.'),
]

SHARING = [
    ('Half-and-half carousel', 'Groups 1–4 dance while 5–8 watch with a job (guess, spot, whisper), then switch.'),
    ('Silent gallery walk', 'Half the groups loop their dance while the other half walk past silently, then switch.'),
    ('Group swap', 'Pairs of groups (1+2, 3+4, 5+6, 7+8) dance for each other and say “I noticed…”.'),
    ('Everyone at once', 'All groups dance at the same time, twice. No audience.'),
]

EXPECT = [
    ('A1 Creating and Presenting', 'Create dance pieces using the elements of dance (body, space, time, energy, relationship) and choreographic forms to communicate feelings, ideas and stories.'),
    ('A2 Reflecting, Responding and Analysing', 'Respond to dance pieces and experiences, describe how the elements create meaning, and name strengths and next steps.'),
    ('A3 Exploring Forms and Cultural Contexts', 'Show understanding of dance forms, traditions and styles from the past and present, and their social and cultural contexts.'),
]


def overview_page():
    routine = ''.join(f'<div class="prow"><dt>{esc(a)}<br><span class="mins">{esc(b)}</span></dt><dd>{esc(c)}</dd></div>' for a, b, c in ROUTINE)
    sharing = ''.join(f'<div class="prow"><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>' for a, b in SHARING)
    expect = ''.join(f'<div class="prow"><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>' for a, b in EXPECT)
    rows = ''
    for i, l in enumerate(LESSONS):
        ex = l['ex']
        cells = ''.join(f'<td class="ck">{"✓" if k in ex else ""}</td>' for k in ('A1', 'A2', 'A3'))
        rows += f'<tr><td>{i + 1}</td><td><a href="{l["id"]}.html">{esc(l["title"])}</a></td><td>{esc(SECT[l["sec"]][0])}</td>{cells}</tr>'
    return f'''<!doctype html><html lang="en"><head>{HEAD}<title>Unit overview · Grade 8 Dance</title></head>
<body class="index-page">{bar_index("Grade 8 Dance")}
<main class="wrap idx ov"><div class="titlerow"><p class="eyebrow">Dance</p><h1>Unit overview</h1></div>
<p class="lead">19 lessons, one a week, same routine as drama. Skip a lesson if time runs short: Chance Dance, Dance on Screen and Moving an Idea are the easiest to drop.</p>

<section class="sec"><h2>Weekly routine (40 min)</h2><dl class="plan">{routine}</dl></section>

<section class="sec"><h2>The Class Phrase</h2>
<p>The class goal, like Ensemble Count in drama. Lesson 5 teaches eight-count 1. Lessons 6–12 each add one eight-count, taken from a move you saw in the last lesson’s sharing. By Lesson 12 the phrase is 8 eight-counts long; after that it gets polished. At the showcase the whole class dances it together, all at once, with no audience.</p></section>

<section class="sec"><h2>Sharing formats</h2><p>Low-key only: no solos unless a student chooses one, and no whole-class performances. Use carousels with a reluctant class.</p><dl class="plan">{sharing}</dl></section>

<section class="sec"><h2>Culminating task: Dance for Change</h2>
<p>Random groups devise a 60–90 second dance about an issue that matters to our community (Lesson 17), refine it with peer feedback (Lesson 18), and share it in a half-and-half carousel (Lesson 19).</p>
<dl class="plan"><div class="prow"><dt>A1</dt><dd>Beginning, middle and end; at least 2 choreography tools; music that supports the message.</dd></div>
<div class="prow"><dt>A2</dt><dd>Feedback that names a dance term and its effect; a personal strength and goal.</dd></div>
<div class="prow"><dt>A3</dt><dd>Choices that draw on forms from the unit (social, street, screen, community dance).</dd></div></dl></section>

<section class="sec"><h2>Assessment</h2><p>No exit ticket. Each lesson, spotlight 5–8 students per class using the Spotlight line in the Teacher notes, and track it by overall expectation.</p></section>

<section class="sec"><h2>Music</h2><p>Each lesson’s Teacher notes suggest songs. Always play the clean version and preview it first. Any song with a steady beat works if a suggestion isn’t available.</p></section>

<section class="sec"><h2>Ontario Grade 8 Dance (Arts, 2009)</h2><dl class="plan">{expect}</dl>
<table class="map"><thead><tr><th>#</th><th>Lesson</th><th>Section</th><th>A1</th><th>A2</th><th>A3</th></tr></thead><tbody>{rows}</tbody></table></section>
</main></body></html>'''


EXTRA_CSS = '''
/* overview page */
.ov .sec p{max-width:900px}
.ov .prow dt{flex:0 0 220px}
.mins{font-weight:400;color:#5b5f7a;font-size:15px}
.map{border-collapse:collapse;margin-top:18px;width:100%;max-width:900px;font-size:17px}
.map th,.map td{text-align:left;padding:7px 10px;border-top:1px solid #e6dcc9}
.map th{color:var(--orange);font-size:15px;letter-spacing:1px;text-transform:uppercase}
.map td.ck{text-align:center;color:var(--orange);font-weight:700}
.map a{color:var(--navy)}
.lead a{color:var(--orange);font-weight:700}
@media (max-width:700px){.ov .prow{flex-direction:column;gap:2px}.ov .prow dt{flex:none}}
'''

if __name__ == '__main__':
    for i, l in enumerate(LESSONS):
        with open(os.path.join(ROOT, l['id'] + '.html'), 'w', encoding='utf8') as f:
            f.write(lesson_page(i, l))
    with open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf8') as f:
        f.write(index_page())
    with open(os.path.join(ROOT, 'overview.html'), 'w', encoding='utf8') as f:
        f.write(overview_page())
    css = os.path.join(ROOT, 'assets', 'style.css')
    s = open(css, encoding='utf8').read()
    if '/* overview page */' not in s:
        open(css, 'a', encoding='utf8').write(EXTRA_CSS)
    open(os.path.join(ROOT, '.nojekyll'), 'w').write('')
    print('ok', len(LESSONS), 'lessons')
