"""Build index.html from the donor's head/style block + this course's body. Mindmap data via json.dumps."""
import json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
donor = (R.parent / "learn-yoga-course-design-with-phoebe" / "index.html").read_text()
style = donor[donor.index("<style>"):donor.index("</style>") + 8]
U = "https://phoebefu6.github.io/learn-yoga-with-phoebe/"
head = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- social:start -->
<meta name="description" content="Six sessions for starting yoga at home from zero: a space and props you already own, breath as your pace, effort versus pain, a practice planner that checks your week against WHO and NHS guidance in your browser, joining a class well, and keeping it going. Free, by Phoebe Fu. Not medical advice.">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Learn with Phoebe">
<meta property="og:title" content="Learn Yoga with Phoebe">
<meta property="og:description" content="Start yoga at home from zero. Breath as your pace, effort not pain, a planner that checks your week, and a habit that survives a bad week.">
<meta property="og:url" content="{U}">
<meta property="og:image" content="{U}assets/og-cover.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Learn Yoga with Phoebe">
<meta name="twitter:description" content="Start yoga at home from zero, with a planner that checks your week in your browser.">
<meta name="twitter:image" content="{U}assets/og-cover.png">
<!-- social:end -->
<title>Learn Yoga with Phoebe</title>
<link rel="stylesheet" href="assets/style.css?v=1">
{style}
</head>
'''
S = [
 ("01-your-first-twenty-minutes.html", "🏠", "Session 1 · foundations", "Your first twenty minutes", "A single bed of floor, five household props, the arrive, move, rest shape, and who should check with a clinician first. Write your first twenty.", "#34D399", '<span class="pill amber">▶ Start here</span>', ["A single bed of floor", "Arrive, move, rest", "Who checks first"]),
 ("02-breath-sets-the-pace.html", "🌬️", "Session 2 · foundations", "Breath sets the pace", "In to open, out to fold; count breaths, not seconds; and the breath signs that say ease off. Re-pace your twenty by breath.", "#34D399", '<span class="pill">your own clock</span>', ["In to open, out to fold", "Count breaths", "Breath strain signals"]),
 ("03-effort-not-pain.html", "🚦", "Session 3 · foundations", "Effort, not pain", "A traffic light for sensation, three versions of the same poses with household props, and what to raise with a clinician.", "#34D399", '<span class="pill">stop on sharp pain</span>', ["Sensation traffic light", "Props bring the pose", "What to raise first"]),
 ("04-the-practice-planner.html", "🧮", "Session 4 · bench night", "The practice planner", "Your week checked in your browser against WHO and NHS guidance: aerobic minutes, strength days, spine directions, paired sides, gaps.", "#F87171", '<span class="pill amber">★ the planner</span>', ["Two buckets a week", "Yoga is mostly light", "Short and often"]),
 ("05-joining-a-class-well.html", "🧑‍🏫", "Session 5 · core", "Joining a class well", "Class styles in plain words and measured intensity, reading a timetable, and what to tell a teacher before your first class.", "#FBBF24", '<span class="pill">a teacher who can see you</span>', ["Three style families", "Beginner signs", "Tell the teacher"]),
 ("06-keeping-it-going.html", "🌱", "Session 6 · deeper", "Keeping it going", "How long habits really take, range first; why one missed day is fine; three sizes of practice; and your next twelve weeks.", "#FB923C", '<span class="pill amber">🔒 your 12 weeks</span>', ["18 to 254 days", "Never miss twice", "Three sizes"]),
]
cards = "\n".join(f'''      <a class="course-card" href="courses/{f}" style="--diff:{c}">
        <span class="cicon">{i}</span>
        <span class="cnum">{n}</span>
        <h3>{t}</h3>
        <p>{d}</p>
        <span class="meta">{m}</span>
      </a>''' for f, i, n, t, d, c, m, _ in S)
def step(k): return f'<a class="pstep" href="courses/{S[k-1][0]}">{k}</a>'
arr = '<span class="parr">→</span>'
body = f'''<body>
<header class="masthead">
  <div class="wrap">
    <div class="eyebrow">Learn with Phoebe · Movement</div>
    <h1>Learn <span class="accent">Yoga</span> with Phoebe</h1>
    <p class="sub">Starting yoga at home, from zero. Six sessions on setting up a space with things you already own, letting your breath set the pace, telling effort from pain, planning a week that covers what the guidance asks for, joining a class where a teacher can see you, and keeping the practice going past the first busy week. One constructed learner, Wren, and one planner that checks any week in your browser.</p>
    <div class="stats-row">
      <div class="stat"><b data-count="6">6</b><span>sessions</span></div>
      <div class="stat"><b data-count="20">20</b><span>minutes to start</span></div>
      <div class="stat"><b data-count="150">150</b><span>aerobic min a week (WHO)</span></div>
      <div class="stat"><b data-count="2">2</b><span>strength days (NHS)</span></div>
      <div class="stat"><b data-count="45">45</b><span>min per session</span></div>
    </div>
  </div>
</header>
<main class="wrap">
  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>The six sessions 🧘 <span style="font-size:.85rem;font-weight:600;color:var(--muted)">· from a patch of floor to a practice that lasts</span></h2>
      <p class="plede">The running case is <strong>Wren, a constructed desk worker</strong> who has never done yoga, with a 2 m by 1 m stretch of living-room floor and a twenty-minute video a friend sent. Wren and every plan Wren makes are invented for teaching, and every page says so.</p>
      <p class="plede"><strong>Not medical advice.</strong> These pages cannot see your body, diagnose anything or clear you for exercise. If you are pregnant, an older adult, recovering from injury or surgery, or managing a condition, talk to a clinician first. Chest pain, dizziness, or sharp pain that gets worse as you move: stop and seek care.</p>
    </div>
    <div class="course-grid">
{cards}
    </div>
    <div class="diff-legend">
      <span><i style="background:#34D399"></i>foundations</span>
      <span><i style="background:#FBBF24"></i>core</span>
      <span><i style="background:#FB923C"></i>deeper</span>
      <span><i style="background:#F87171"></i>bench night</span>
    </div>
  </section>
  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>Your passport 🎫</h2>
      <p class="plede">Clear all three quiz questions in a session and it gets stamped. Six stamps means you can set up a home practice, pace it by breath, tell effort from pain, plan a balanced week, choose a class and keep going through a bad week. Stamps live in this browser only.</p>
    </div>
    <div class="pp-strip"></div>
  </section>
  <section class="section">
    <div class="not-this">
      <h3>What this is not, so you land in the right place 🧭</h3>
      <table class="clean">
        <tr><th>If your question is</th><th>Go here instead</th></tr>
        <tr><td>Where does yoga come from, and what are the eight limbs?</td><td><a href="https://phoebefu6.github.io/learn-yoga-theory-with-phoebe/">Yoga Theory ↗</a></td></tr>
        <tr><td>Why are poses and classes built the way they are: anatomy, sequencing, cueing?</td><td><a href="https://phoebefu6.github.io/learn-yoga-theory-with-phoebe/">Yoga Theory, sessions 5 to 8 ↗</a></td></tr>
        <tr><td>How do I link poses smoothly, or plan a class for others?</td><td><a href="https://phoebefu6.github.io/learn-yoga-flow-design-with-phoebe/">Yoga Flow Design ↗</a> or <a href="https://phoebefu6.github.io/learn-yoga-course-design-with-phoebe/">Yoga Course Design ↗</a></td></tr>
        <tr><td>I want a sitting practice or a walking habit</td><td><a href="https://phoebefu6.github.io/learn-meditation-with-phoebe/">Meditation ↗</a> or <a href="https://phoebefu6.github.io/learn-walking-with-phoebe/">Walking ↗</a></td></tr>
        <tr><td>Something hurts and I want to know what it is</td><td>a doctor or physiotherapist, never a web page</td></tr>
        <tr><td><strong>I have never done yoga and want to start at home, safely, and keep going.</strong></td><td><strong>you are in the right place</strong></td></tr>
      </table>
      <p style="margin-top:.7rem;font-size:.86rem;color:var(--muted)"><strong>No form demos.</strong> Poses are drawn as simple figures with the movement labelled. For feedback on your own form, session 5 helps you find a teacher who can see you.</p>
    </div>
  </section>
  <section class="section">
    <div class="paths">
      <h2>Choose your path 🗺️</h2>
      <p class="plede">Three doors into the same practice.</p>
      <div class="path"><b>⏳ I want to start tomorrow</b>
        {step(1)}{arr}
        {step(3)}
        <span style="font-size:.82rem;color:var(--muted)">set up, then learn the stop signs</span>
      </div>
      <div class="path"><b>📅 I practise, but not every week</b>
        {step(4)}{arr}
        {step(6)}
        <span style="font-size:.82rem;color:var(--muted)">plan the week, then make it survive a bad one</span>
      </div>
      <div class="path"><b>🧘 The whole start</b>
        {step(1)}{arr}{step(2)}{arr}{step(3)}{arr}{step(4)}{arr}{step(5)}{arr}{step(6)}
        <span style="font-size:.82rem;color:var(--muted)">from a patch of floor to twelve weeks planned</span>
      </div>
    </div>
  </section>
  <section class="section">
    <div class="paths" style="margin-top:0">
      <h2>What is honest here 🧾</h2>
      <p class="plede">Some of what beginners hear about yoga is guidance, some is convention, and some is myth. Each claim on these pages carries its status.</p>
    </div>
    <table class="clean">
      <tr><th>Claim</th><th>Status</th></tr>
      <tr><td>"Yoga three times a week covers your exercise"</td><td><strong>Half.</strong> The NHS lists yoga as muscle-strengthening; Hatha measures 2.3 METs, under the 3.0 where moderate starts, so it adds few aerobic minutes. Session 4</td></tr>
      <tr><td>"Breathe in to open, out to fold"</td><td><strong>A teaching convention,</strong> useful, not a law. Session 2</td></tr>
      <tr><td>"Yoga is safe"</td><td><strong>Generally safe for healthy people</strong> under a qualified instructor (NCCIH); some groups should check with a provider first. Sessions 1 and 3</td></tr>
      <tr><td>"A habit takes 21 days"</td><td><strong>Not what the best-known study found.</strong> Time to automaticity ranged from 18 to 254 days. Session 6</td></tr>
      <tr><td>Every planner figure</td><td><strong>Computed</strong> in your browser from a constructed block library; intensities from the 2024 Compendium. Session 4</td></tr>
      <tr><td>Wren and every plan Wren makes</td><td><strong>Constructed,</strong> for teaching</td></tr>
    </table>
  </section>
  <section class="section mm-section">
    <h2>The knowledge map 🧠</h2>
    <p class="mm-lede">The whole path at a glance - hover a session to spotlight its concepts, click any node to jump in.</p>
    <div class="mm-wrap"><div id="mindmap"></div></div>
  </section>
  <footer class="pagefoot">
    <span>learn-yoga-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href="https://phoebefu6.github.io/learn-with-phoebe/">Learn with Phoebe ↗</a></span>
    <span>Neighbours on the shelf: <a href="https://phoebefu6.github.io/learn-yoga-theory-with-phoebe/">Yoga Theory ↗</a> &nbsp;·&nbsp; <a href="https://phoebefu6.github.io/learn-yoga-flow-design-with-phoebe/">Yoga Flow Design ↗</a></span>
  </footer>
</main>
'''
labels = ["Your first\ntwenty minutes", "Breath sets\nthe pace", "Effort,\nnot pain", "The practice\nplanner", "Joining a\nclass well", "Keeping it\ngoing"]
mm = {"title": "Yoga at\nHome", "centerColor": "#5C452E", "sessions": [
    {"label": labels[k], "href": "courses/" + s[0], "color": s[5],
     "concepts": [{"label": c, "href": "courses/" + s[0]} for c in s[7]]} for k, s in enumerate(S)]}
tail = f'''<script>
window.MINDMAP_DATA = {json.dumps(mm, indent=1, ensure_ascii=False)};
</script>
<script src="assets/mindmap.js?v=1"></script>
<script src="assets/app.js?v=1"></script>
</body>
</html>
'''
(R / "index.html").write_text(head + body + tail)
print("ok")
