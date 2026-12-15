"""Clone page 1's head/masthead for a new session page. Usage: make_head.py N slug "Title" "accent-h1-html" desc ogdesc chip agenda2 agenda3 sub level"""
import sys, re, pathlib
N, slug, title, h1, desc, ogd, chip, a2, a3, sub, level = sys.argv[1:12]
d = pathlib.Path(__file__).resolve().parent.parent / "courses"
s = (d / "01-your-first-twenty-minutes.html").read_text()
h = s[:s.index('<main class="wrap">')]
def sub1(a, b):
    global h
    assert a in h, a
    h = h.replace(a, b)
sub1('Session 1 of 6. A 2 m by 1 m patch of floor, props from around the house, the arrive, move, rest shape of a short practice, and who should check with a clinician first. Then build your own first twenty minutes.', desc)
sub1('Session 1 of 6. Space, household props, the arrive, move, rest shape, and who should check first.', ogd)
sub1('Session 1 of 6. Space, household props, the arrive, move, rest shape.', ogd)
sub1('Your first twenty minutes - learn yoga with phoebe', title + ' - learn yoga with phoebe')
sub1('01-your-first-twenty-minutes.html', slug)
sub1('Session 1 · ', f'Session {N} · ')
sub1('/ Session 1 of 6', f'/ Session {N} of 6')
sub1('Phoebe · Session 1 of 6', f'Phoebe · Session {N} of 6')
sub1('Your first <span class="accent">twenty minutes</span>', h1)
sub1('<span class="chip audience">A patch of floor</span>', f'<span class="chip audience">{chip}</span>')
sub1('<span class="chip level">🟢 Foundations</span>', f'<span class="chip level">{level}</span>')
sub1('3-18 · Space, shape, safety', '3-18 · ' + a2)
sub1('18-40 · Build-along: your first 20', '18-40 · Build-along: ' + a3)
h = re.sub(r'<p class="sub">.*?</p>', '<p class="sub">' + sub + '</p>', h, flags=re.S)
(d / slug).write_text(h + '<main class="wrap">\n')
print("wrote", slug)
