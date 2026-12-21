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
    if l.get('clips'):
        lis = ''.join(f'<li><a href="{esc(u, quote=True)}" target="_blank" rel="noopener">{esc(t)}</a>'
                      f'{(" · " + esc(n)) if n else ""}</li>' for t, u, n in l['clips'])
        out += (f'<div class="nblock clips"><div class="nhead"><h3>Clips</h3></div>'
                f'<p class="hint">Preview each one before class. Links open in a new tab.</p><ul>{lis}</ul></div>')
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
<div class="titlerow"><p class="eyebrow">Dance · Lesson {i + 1}{' · Optional' if l.get('opt') else ''}</p><h1>{esc(l['title'])}</h1></div>
<div class="cols"><div class="col">
<section class="card goal"><p class="label">Learning goal</p><p class="goaltext">{esc(l['goal'])}</p></section>
<section class="card crit"><p class="label">Success criteria</p><ul>{crit}</ul></section></div>
<div class="col">{render_cards(l['cards'])}
<section class="card build"><p class="label">Build</p><ol>{build}</ol></section></div></div>
<section class="notes" id="notes" hidden><h2>Teacher notes</h2>{render_notes(l)}<p class="hint">Curriculum: Ontario Grade 8 Dance {esc(l['ex'])}{(' · specific ' + esc(l['spec'])) if l.get('spec') else ' · builds the fundamental concepts'}</p></section>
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
                cards += f'<a class="lcard" href="{l["id"]}.html"><h3>{i + 1}. {esc(l["title"])}{'<span class="opt">Optional</span>' if l.get('opt') else ''}</h3><p>{esc(l["goal"])}</p></a>'
        secs += f'<section class="sec"><h2>{esc(name)}</h2><p class="blurb">{esc(blurb)}</p><div class="grid">{cards}</div></section>'
    return f'''<!doctype html><html lang="en"><head>{HEAD}<title>Grade 8 Dance</title></head>
<body class="index-page">{bar_index("Grade 8 Dance")}
<main class="wrap idx"><div class="titlerow"><p class="eyebrow">Dance</p><h1>Lessons</h1></div>
<p class="lead">Pick a lesson. Each page has the goal, success criteria and challenge for the board. Turn on <b>Randomizer</b> to split the screen, and <b>Teacher notes</b> for the plan, group prompts, music and access ideas. Lessons marked Optional are the ones to skip when the calendar gets tight. The <a href="overview.html">unit overview</a> has the weekly routine, the Class Phrase, access for everyone and the culminating task.</p>
{secs}</main></body></html>'''


ROUTINE = [
    ('Setup', '3 min', 'Desks to the perimeter. Class stands in 3 circles of about 10.'),
    ('Circle', '7 min', 'Lessons 1–4: one physical theatre warm-up that teaches the week’s focus (Complete the Image, Soft Focus Walk, 7 Levels of Tension). From Lesson 5: the Class Phrase (about 3 min), then one drama-based focus exercise (about 4 min, hard stop). No third activity, so Build and Sharing keep their time.'),
    ('Challenge', '3 min', 'Goal and success criteria on the board. Demo under 60 seconds. Run the randomizer; groups have 10 seconds to get to their spot. Give each group its prompt by number.'),
    ('Build', '15 min', 'Call the build steps out loud as they work. One coaching tip per group. Watch your 5–8 spotlight students.'),
    ('Sharing', '9 min', 'Last practice (2 min), share (5 min), close (2 min): name 2 great moments. Say what you saw, not who did it, if a student would be uncomfortable being named.'),
    ('Reset', '3 min', '“Reset!” Desks back to their marks.'),
]

DRAMA = [
    ('Tableau', 'Shape, held for counts (Lesson 1)'),
    ('Blocking', 'Pathways and directions (Lesson 2)'),
    ('Slow motion, freeze-frame', 'Tempo (Lesson 3)'),
    ('Levels of tension', 'Energy (Lesson 4)'),
    ('Chorus', 'Unison and flocking (Lesson 5)'),
    ('Character gestures', 'Gesture phrase (Lesson 6)'),
    ('Machine', 'Canon and accumulation (Lesson 7)'),
    ('Status', 'Relationship, call and response (Lesson 8)'),
    ('Genre switch', 'Theme and variation (Lesson 9)'),
    ('Wordless scene', 'Narrative dance (Lesson 15)'),
    ('Symbol', 'Motif (Lesson 16)'),
    ('Devised piece', 'Dance for Change (Lessons 17–19)'),
]

SHARING = [
    ('Half-and-half carousel', 'Groups 1–4 dance while 5–8 watch with a job (guess, spot, whisper), then switch.'),
    ('Silent gallery walk', 'Half the groups loop their dance while the other half walk past silently, then switch.'),
    ('Group swap', 'Pairs of groups (1+2, 3+4, 5+6, 7+8) dance for each other and say “I noticed…”.'),
    ('Everyone at once', 'All groups dance at the same time, twice. No audience.'),
]

ACCESS = [
    ('Any body, any level', 'Every move can be done standing, seated, in place or with arms only. A wheelchair path is a pathway. Small and slow are full answers.'),
    ('No contact', 'No touching, lifts or leaning on each other. Shapes connect through space.'),
    ('Roles', 'Counter (calls or shows the counts), Outside Eye (watches and directs), Music (cues the track). Roles rotate, and everyone dances at least part of the piece.'),
    ('Opt-in only', 'Solos, being named, and leading are always a choice. There is no filming. A student who needs a break watches and gives feedback, then rejoins.'),
    ('See it, don’t just hear it', 'Demo every task. Keep a dance word wall with simple pictures (levels, pathway, tempo, energy, unison, canon, motif). Give groups a count sheet: 8 boxes per eight-count.'),
    ('Predictable', 'Same routine every week. Give a 1-minute warning before groups and before sharing. Keep a calm spot in the room and the volume moderate.'),
    ('Ramadan', 'Expected about February 8 to March 9, 2027, so it likely overlaps the first 4–5 lessons. Offer lower-energy versions (half time, smaller moves, the Outside Eye role) without singling anyone out.'),
    ('Respect', 'No one plays a group of people they don’t belong to, or mimics an accent, a disability or a classmate. Students share dances from their own cultures only if they offer.'),
]

EXPECT = [
    ('A1 Creating and Presenting', 'Create dance pieces using the elements of dance (body, space, time, energy, relationship) and choreographic forms to communicate feelings, ideas and stories.'),
    ('A2 Reflecting, Responding and Analysing', 'Respond to dance pieces and experiences, describe how the elements create meaning, and name strengths and next steps.'),
    ('A3 Exploring Forms and Cultural Contexts', 'Show understanding of dance forms, traditions and styles from the past and present, and their social and cultural contexts.'),
]

SPEC = [
    ('A1.1', 'Create dance pieces to respond to issues that are personally meaningful to them.'),
    ('A1.2', 'Use dance as a language to communicate messages about themes of social justice and/or environmental health.'),
    ('A1.3', 'Use theme and variations in a variety of ways when creating dance pieces.'),
    ('A1.4', 'Use technology, including multimedia, to enhance the message communicated by the choreography.'),
    ('A2.1', 'Construct personal and/or group interpretations of themes in their own and others’ dance pieces.'),
    ('A2.2', 'Analyse their own and others’ dance pieces to identify the elements of dance and choreographic forms used, and explain how they help communicate meaning.'),
    ('A2.3', 'Identify their strengths and areas for growth as choreographers and audience members.'),
    ('A3.1', 'Describe how social, political and economic factors influenced the emergence and development of a dance form.'),
    ('A3.2', 'Identify a variety of types of dances and relate them to different roles in society.'),
]

RUBRIC = [
    ('Knowledge & Understanding', 'Uses and names the elements of dance (levels, pathways, tempo, energy, relationship)',
     ['with limited accuracy', 'with some accuracy', 'with considerable accuracy', 'with a high degree of accuracy']),
    ('Thinking', 'Chooses tools, music and the extra on purpose to show the issue, and uses feedback to revise',
     ['with limited purpose', 'with some purpose', 'with considerable purpose', 'with a high degree of purpose']),
    ('Communication', 'Communicates the message through a clear beginning, middle and end',
     ['with limited clarity', 'with some clarity', 'with considerable clarity', 'with a high degree of clarity']),
    ('Application', 'Applies at least 2 choreography or physical theatre tools and one extra (a dance form or a tech touch)',
     ['with limited effectiveness', 'with some effectiveness', 'with considerable effectiveness', 'with a high degree of effectiveness']),
]


def overview_page():
    routine = ''.join(f'<div class="prow"><dt>{esc(a)}<br><span class="mins">{esc(b)}</span></dt><dd>{esc(c)}</dd></div>' for a, b, c in ROUTINE)
    drama = ''.join(f'<div class="prow"><dt>{esc(a)}</dt><dd>{esc(c)}</dd></div>' for a, c in DRAMA)
    sharing = ''.join(f'<div class="prow"><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>' for a, b in SHARING)
    access = ''.join(f'<div class="prow"><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>' for a, b in ACCESS)
    expect = ''.join(f'<div class="prow"><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>' for a, b in EXPECT)
    spec = ''.join(f'<div class="prow"><dt>{esc(a)}</dt><dd>{esc(b)}</dd></div>' for a, b in SPEC)
    rub = ''.join(f'<tr><th>{esc(c)}</th><td>{esc(d)}</td>' + ''.join(f'<td>{esc(x)}</td>' for x in lv) + '</tr>' for c, d, lv in RUBRIC)
    rows = ''
    for i, l in enumerate(LESSONS):
        ex = l['ex']
        cells = ''.join(f'<td class="ck">{"✓" if k in ex else ""}</td>' for k in ('A1', 'A2', 'A3'))
        rows += f'<tr><td>{i + 1}</td><td><a href="{l["id"]}.html">{esc(l["title"])}</a></td><td>{esc(SECT[l["sec"]][0])}</td>{cells}<td>{esc(l.get("spec") or "")}</td></tr>'
    return f'''<!doctype html><html lang="en"><head>{HEAD}<title>Unit overview · Grade 8 Dance</title></head>
<body class="index-page">{bar_index("Grade 8 Dance")}
<main class="wrap idx ov"><div class="titlerow"><p class="eyebrow">Dance</p><h1>Unit overview</h1></div>
<p class="lead">16 core lessons plus 3 optional ones, one a week, same routine as drama. Once March Break, PA days, holidays, snow days and grad prep come out of February to June, expect about 15–16 dance periods, so plan on the core lessons and add Chance Dance, Social &amp; Line Dance or Dance on Screen when you have a spare week. No Class Phrase step and no culminating step lives in an optional lesson, so skipping one breaks nothing.</p>

<section class="sec"><h2>Weekly routine (40 min)</h2><dl class="plan">{routine}</dl></section>

<section class="sec"><h2>Dance for drama teachers</h2>
<p>This unit is built as physical theatre. Every dance idea starts from a drama tool you already teach, and each lesson’s Teacher notes open with a “Drama link”. You don’t need to dance well to teach it: demo with 2 volunteers while you count, let clips and students who dance model style, and ask the drama questions (who, where, why, what changes). Your job is the one you had in drama: call the counts, coach choices and keep it safe. If you lose the count, call “5, 6, 7, 8” and start again.</p>
<dl class="plan"><div class="prow"><dt>In drama</dt><dd><b>In dance</b></dd></div>{drama}</dl></section>

<section class="sec"><h2>The Class Phrase</h2>
<p>The class goal, like Ensemble Count in drama. It is 4 eight-counts (32 counts), short enough to remember from one week to the next. Lesson 5 teaches eight-count 1, and Lessons 6, 7 and 8 each add one, taken from a move you saw in the last lesson’s sharing. From then on it is the warm-up at the start of every Circle: run it, then try it at half time, facing a new wall, or with a sharper ending. Pick one instrumental track for it and keep it all unit. At the showcase the whole class dances it together, all at once, with no audience.</p></section>

<section class="sec"><h2>Access for everyone</h2><dl class="plan">{access}</dl><p>Each lesson’s Teacher notes have a “For everyone” line with an idea for that lesson.</p></section>

<section class="sec"><h2>Sharing formats</h2><p>Low-key only: no solos unless a student chooses one, and no whole-class performances. Use carousels with a reluctant class.</p><dl class="plan">{sharing}</dl></section>

<section class="sec"><h2>Culminating task: Dance for Change</h2>
<p>Random groups devise a 30–45 second dance (8–12 eight-counts) about an issue that matters to them (Lesson 17), refine it with peer feedback (Lesson 18), and share it in a half-and-half carousel (Lesson 19). Groups bring their own issue first, with your approval, and the list in Lesson 17 is the backup. They build from moves they already own (the Class Phrase, their motif, tableaux and slow motion, gesture phrases), so nobody starts from zero. Each group adds one extra: an idea borrowed from a dance form we studied, or a tech touch such as an image projected behind them (A1.4). If the first build day runs short, use a spare week from a skipped optional lesson as a second build day.</p>
<dl class="plan"><div class="prow"><dt>A1</dt><dd>Beginning, middle and end; at least 2 choreography or physical theatre tools; music that supports the message.</dd></div>
<div class="prow"><dt>A2</dt><dd>Feedback that names a dance term and its effect; a personal strength and goal.</dd></div>
<div class="prow"><dt>A3</dt><dd>Choices that draw on forms from the unit (social, street, screen, community dance), through the “Pick one extra” card.</dd></div></dl>
<h3>Rubric for the dance</h3>
<p>Mark the group dance at the showcase, plus what you saw in Lessons 17 and 18. Collaboration and sharing ideas go on Learning Skills, not the mark. Never mark flexibility, strength or how “good a dancer” someone looks.</p>
<div class="tscroll"><table class="map rub"><thead><tr><th>Category</th><th>The student…</th><th>Level 1</th><th>Level 2</th><th>Level 3</th><th>Level 4</th></tr></thead><tbody>{rub}</tbody></table></div></section>

<section class="sec"><h2>Assessment</h2><p>No exit ticket. Each lesson, spotlight 5–8 students per class using the Spotlight line in the Teacher notes, and track it by overall expectation (the Specific column in the curriculum map shows what each lesson targets). The culminating dance has its own rubric above. Assess choices, clarity and collaboration, never flexibility, strength or how “good a dancer” someone looks.</p></section>

<section class="sec"><h2>Music</h2><p>Mostly instrumentals: film and game scores, electronic and lo-fi beats, and a few classical pieces. Without lyrics, students lock into the beat instead of feeling they have to perform the words, and nothing reads as a little-kid song. Preview everything, and play the clean version of any song with lyrics. Students can suggest tracks; you approve them.</p></section>

<section class="sec"><h2>Ontario Grade 8 Dance (Arts, 2009)</h2><dl class="plan">{expect}</dl>
<h3>Grade 8 specific expectations (shortened)</h3><dl class="plan">{spec}</dl>
<p>Every lesson builds the fundamental concepts (body, space, time, energy, relationship) that the A1 expectations use. The Specific column shows the expectations each lesson works on most.</p>
<table class="map"><thead><tr><th>#</th><th>Lesson</th><th>Section</th><th>A1</th><th>A2</th><th>A3</th><th>Specific</th></tr></thead><tbody>{rows}</tbody></table></section>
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
.lcard h3 .opt{display:inline-block;margin-left:8px;padding:1px 8px;border-radius:10px;background:#efe6d6;color:#5b5f7a;font-size:13px;font-weight:600;vertical-align:middle}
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
