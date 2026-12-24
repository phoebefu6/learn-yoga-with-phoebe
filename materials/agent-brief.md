# Agent brief - shared by every fan-out page of learn-yoga-with-phoebe

Filled from course-builder agent-brief.template.md on 2026-12-14. Internal build document.

You are writing ONE static HTML session page. No servers, no npm. **If your target file already
exists on disk, do not write it; report that and stop.** Write the file, return its path and one
line of coverage plus any source you read that the map lacks. No HTML in your reply.

## Read first, in this order

1. The template page. Copy its structure, classes, SVG grammar and quiz markup EXACTLY, including
   4 options per question: `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-yoga-with-phoebe/courses/01-your-first-twenty-minutes.html` (never edit it).
2. The source map: `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-yoga-with-phoebe/materials/official-course-map.md`. Use ONLY its numbers and quotes; never
   invent a statistic; if a fact is missing, teach the uncertainty. Bench numbers come from its
   bench-canon section only.
3. Palette tokens: first 30 lines of `/Users/phoebe.fu/Documents/Claude_Work/github_repo/learn-yoga-with-phoebe/assets/style.css`.

## Page skeleton (keep every component)

Exactly as the template: toolbar (crumb EXACTLY "learn-yoga-with-phoebe / Session N of 6"),
masthead (eyebrow "Learn Yoga with Phoebe · Session N of 6", h1 with one span.accent, .sub,
.chip-row: level chip 🟢 Foundations for sessions 2 and 3, 🟡 Core for session 5, 🟠 Deeper for
session 6; then "Complete beginners" chip, one more audience chip of your choice, "45 min";
.agenda a1-a4), section#intro (Part 0 with the "Not medical advice" callout.tip, legend, the
callout.win "★ What you walk out with tonight"), section#part-1..3 (klabel "Part N · covers ...",
h2, tag "N min live", lede, ONE figure, details.card accordions, at least one callout.example with
ex-pill "Real world" on the page), section#demo-1 (tag "★ 22 min · everyone builds", lede, ONE
figure, .steps > .step each with a .prompt-box.good + span.label; last step = "Now write yours"),
section#exercise (ol, 4 items), section#quiz (3 x quiz-q, 4 options, p.qwhy, one p.quiz-score),
section#official h2 EXACTLY "What this session teaches, and where it came from" + .covered rows +
the .mono line EXACTLY "Every fact on this page, and its verification tier, is recorded in the
course's source map.", section.cheat#cheatsheet (h3 "Session N cheat sheet <span>· pin this</span>",
six cheat-items), .callout.next, footer.pagefoot, `<script src="../assets/app.js?v=1"></script>`.
Head: template's social meta block with this page's own title/description/url;
`<title>Session N · <Title> - learn yoga with phoebe</title>`; stylesheet `../assets/style.css?v=1`.
First details.card in Part 1 is open; no other. Sentence-case headings. Warm, concrete voice.
Escape & < > in prompt boxes. 450-650 lines is guidance about depth, never a target.

## Hard rules (a violation is rework)

- NEVER an em dash or en dash anywhere (prose, code, aria-labels, comments). Hyphen only.
- No meta text: never "this course", "in this course", "the course teaches". "session 4"
  cross-references are fine.
- Attribution "by Phoebe Fu". Never "built with" a tool.
- Every number from the map or labelled constructed.
- Contested or missing evidence: teach the disagreement.
- Describe chance in plain words. Never the x / cross mark as a bullet.
- Pose names in English. Any Sanskrit word carries its English in brackets right after it, every
  occurrence; better, just use the English.
- Not medical advice: never claim yoga treats, cures or prevents anything. Pain or warning signs ->
  stop and see a clinician.
- Seams: never re-teach Yoga Theory s5-s8 (anatomy, asana theory, one-class sequencing, cueing) or
  pranayama techniques (Theory s9), transitions (Flow Design), teacher-side intake (Course Design
  s2), habit science in depth (learn-meditation s6). Link them (map's seam table has URLs).
- Ids/classes: never start with `yh-` or `pp-` (reserved). Do not reuse sibling titles
  "Breath is the clock", "Making it stick", "The flow bench".

## Figure grammar (hand-drawn, every figure, as the template)

Palette ONLY: #2A221B ink · #6B5E52 muted · #8F6E4D primary · #5C452E deep · #7A5C3E mid ·
#DCC9B3 soft · #F8F1E9 tint · #3E6A8A contrast · #24425A contrast ink · #EAF1F6 contrast tint ·
#FFFFFF · reds #991B1B #FEF2F2 #FCA5A5 only for a wrong-way panel.
- figure.zoomable > svg viewBox="0 0 880 H" role="img" aria-label (the data) > defs + style +
  content, then figcaption "🔍 Click to zoom - takeaway". Grow H, never W.
- Prefix per figure: y<N><a|b|c|d> (y2a, y2b ... for session 2), used for every class and id.
- defs: wobble filter id PSk (as template), optional hachure PHc, optional arrow PAr. ALL shapes in
  ONE <g filter="url(#PSk)" fill="none" stroke="#2A221B" stroke-width="2" ...>; ALL <text> outside
  the filtered group. Text classes as template (.PH .PL .PS .PB .PV .PA .PN), never below 10.5px.
- Fit: max chars ≈ (box width - 20) / 7 at 12px, 6.4px/char at 11px; full-width note under 110
  chars; bottom note 22px below the last row, H clears it by 8px. No text crossing a path. When in
  doubt, shorten.
- Draw the mechanism (which way the spine moves on an in-breath, where the effort/pain boundary
  sits, what a timetable line encodes, how automaticity curves flatten). Stick figures are fine:
  head circle r 7-8, straight limb lines. Never decoration.

## Voice and honesty

Wren (constructed desk worker, 2 m x 1 m floor) appears on every page, labelled constructed.
Wren's 20-minute video = arrive 3, cat-cow 3, half sun salutations x4 5, lying twist left 2,
child's pose 2, final rest 5. The breath-in/breath-out pairings, the effort traffic light and the
style "families" beyond Yoga Alliance's three are conventions or constructed frames: say so.

## Cross-links (absolute URLs) - see the map's seam table. Hub: https://phoebefu6.github.io/learn-with-phoebe/

## Footer chain and session titles (exact)

1 Your first twenty minutes (01-your-first-twenty-minutes.html)
2 Breath sets the pace (02-breath-sets-the-pace.html)
3 Effort, not pain (03-effort-not-pain.html)
4 The practice planner (04-the-practice-planner.html)
5 Joining a class well (05-joining-a-class-well.html)
6 Keeping it going (06-keeping-it-going.html)
Footer left: "Session N of 6 · learn-yoga-with-phoebe · by Phoebe Fu &nbsp;·&nbsp; 📚 <a href=\"https://phoebefu6.github.io/learn-with-phoebe/\">Learn with Phoebe ↗</a>"
Footer right: "<a href=\"PREV\">← Prev: Title</a> &nbsp;·&nbsp; <a href=\"NEXT\">Next: Title →</a>" (session 6: Prev and "Course home" -> ../index.html).

## Before you return
Run: `cd ~/Documents/Claude_Work/github_repo && bash ~/Documents/claude_work/course-estate-audit/gate.sh learn-yoga-with-phoebe > /tmp/g_$N.log 2>&1; echo $?`
and fix every defect on YOUR page (other pages may be in flight; ignore their lines). Also grep
your page for "—" and "–" (must be 0).
