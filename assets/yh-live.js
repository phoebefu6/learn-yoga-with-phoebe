/* yh-live.js - the Practice Planner for learn-yoga-with-phoebe (session 4)
 *
 * CONSTRUCTED: Wren, the block library and every plan are invented for teaching. Each block's
 * intensity is the MET of the Compendium category it best matches (a teaching judgement); the
 * strength, balance, spine-direction and side tags are a constructed classification. The checks
 * are real arithmetic against published guidance (WHO 2020). Not medical advice.
 * Data: assets/pp-data.js from materials/build_pp_data.py. Python reference (same rules):
 * materials/pp_reference.py must agree exactly (integer arithmetic, METs in tenths).
 *
 * The rules, in plain words:
 *   - A week is 7 days, each an ordered list of blocks.
 *   - Minutes = sum of block minutes. MET-minutes = sum of minutes x MET.
 *   - Aerobic minutes (WHO-style moderate equivalent): a block at 3.0 to 5.9 MET counts its
 *     minutes once, 6.0 or more counts twice, under 3.0 counts zero.
 *   - Strength day: a day with at least one strength-tagged block. Balance day: same for balance.
 *   - Spine directions: which of forward fold, backbend, side bend, twist appear in the week.
 *   - Unpaired side: a one-sided block whose partner side is missing that day.
 *   - Practice days, and the longest run of days off (the week wraps: Sunday meets Monday).
 * Anti-lever "Save it all for Sunday": every block moves to Sunday.
 * Break button "Busy week": Monday to Friday keep only the blocks that fit in the first 10 minutes.
 */
(function (root) {
  "use strict";
  var D = root.PP_DATA || (typeof require === "function" ? require("./pp-data.js") : null);
  var BL = {};
  D.blocks.forEach(function (b) { BL[b.code] = b; });
  var DIRS = [["F", "forward fold"], ["B", "backbend"], ["S", "side bend"], ["T", "twist"]];

  function transform(week, opts) {
    var w = week.map(function (d) { return d.slice(); });
    if (opts.busy) {
      w = w.map(function (d, i) {
        if (i > 4) return d;
        var t = 0, keep = [];
        d.forEach(function (c) { if (t + BL[c].min <= D.check.busyCapMin) { keep.push(c); t += BL[c].min; } });
        return keep;
      });
    }
    if (opts.sunday) {
      var all = [];
      w.forEach(function (d) { all = all.concat(d); });
      w = [[], [], [], [], [], [], all];
    }
    return w;
  }

  function analyse(weekIn, opts) {
    opts = opts || {};
    var week = transform(weekIn, opts), C = D.check;
    var minutes = 0, metmin10 = 0, aerobic = 0, sDays = 0, bDays = 0, dirs = {}, unpaired = [];
    var days = week.map(function (d, i) {
      var m = 0, s = false, b = false, has = {};
      d.forEach(function (c) { has[c] = true; });
      d.forEach(function (c) {
        var bl = BL[c], met = D.cats[bl.cat].met10;
        m += bl.min; metmin10 += bl.min * met;
        if (met >= C.vigorousMet10) aerobic += 2 * bl.min;
        else if (met >= C.moderateMet10) aerobic += bl.min;
        if (bl.strength) s = true;
        if (bl.balance) b = true;
        bl.dirs.split("").forEach(function (x) { dirs[x] = true; });
        if (bl.side && !has[D.pair[c]]) unpaired.push(D.days[i] + " " + bl.name);
      });
      minutes += m; if (s) sDays++; if (b) bDays++;
      return { day: D.days[i], minutes: m, strength: s, balance: b, blocks: d.length };
    });
    var practice = days.filter(function (d) { return d.minutes > 0; }).length;
    var gap = 0;
    if (practice === 0) gap = 7;
    else {
      for (var i = 0; i < 7; i++) {
        var run = 0;
        while (run < 7 && days[(i + run) % 7].minutes === 0) run++;
        if (run > gap) gap = run;
      }
    }
    var missingDirs = DIRS.filter(function (x) { return !dirs[x[0]]; }).map(function (x) { return x[1]; });
    return {
      days: days, minutes: minutes, metMinutes: Math.round(metmin10 / 10), aerobic: aerobic,
      strengthDays: sDays, balanceDays: bDays, practiceDays: practice, longestGap: gap,
      dirsCovered: 4 - missingDirs.length, missingDirs: missingDirs, unpaired: unpaired,
      meetsAerobic: aerobic >= C.whoAerobicMin, meetsStrength: sDays >= C.whoStrengthDays
    };
  }

  function ladder(opts) {
    return D.plans.map(function (p) { var r = analyse(p.week, opts); r.id = p.id; r.name = p.name; return r; });
  }

  var PP = { data: D, analyse: analyse, ladder: ladder, transform: transform };
  root.PP = PP;
  if (typeof module !== "undefined") module.exports = PP;

  /* ---------- widget ---------- */
  if (typeof document === "undefined") return;
  function el(tag, cls, txt) { var e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; }

  function mount(host) {
    var state = { plan: 0, sunday: false, busy: false, week: null };
    state.week = D.plans[0].week.map(function (d) { return d.slice(); });
    host.innerHTML = "";
    var bar = el("div", "yh-bar");
    D.plans.forEach(function (p, i) {
      var b = el("button", "yh-rung", p.name); b.type = "button";
      b.addEventListener("click", function () { state.plan = i; state.week = p.week.map(function (d) { return d.slice(); }); draw(); });
      bar.appendChild(b);
    });
    host.appendChild(bar);
    var levers = el("div", "yh-levers");
    [["sunday", "Anti-lever: save it all for Sunday"], ["busy", "Break: busy week (10 min cap Mon-Fri)"]].forEach(function (lv) {
      var lab = el("label", "yh-lever"), cb = el("input"); cb.type = "checkbox";
      cb.addEventListener("change", function () { state[lv[0]] = cb.checked; draw(); });
      lab.appendChild(cb); lab.appendChild(document.createTextNode(" " + lv[1])); levers.appendChild(lab);
    });
    host.appendChild(levers);
    var note = el("p", "yh-note"); host.appendChild(note);
    var grid = el("div", "yh-week"); host.appendChild(grid);
    var add = el("div", "yh-add");
    var daySel = el("select"); D.days.forEach(function (d, i) { var o = el("option", null, d); o.value = i; daySel.appendChild(o); });
    var blkSel = el("select"); D.blocks.forEach(function (b) { var o = el("option", null, b.name + " (" + b.min + " min)"); o.value = b.code; blkSel.appendChild(o); });
    var addBtn = el("button", "yh-addbtn", "Add block"); addBtn.type = "button";
    addBtn.addEventListener("click", function () { state.week[+daySel.value].push(blkSel.value); state.plan = -1; draw(); });
    add.appendChild(el("span", "yh-addlab", "Edit the week:")); add.appendChild(daySel); add.appendChild(blkSel); add.appendChild(addBtn);
    host.appendChild(add);
    var read = el("div", "yh-read"); host.appendChild(read);
    var flags = el("ul", "yh-flags"); host.appendChild(flags);
    host.appendChild(el("p", "yh-rail", "Constructed plans and tags; intensities from Compendium categories; checks against WHO 2020 adult guidance. A teaching tool, not medical advice."));

    function draw() {
      Array.prototype.forEach.call(bar.children, function (b, i) { b.classList.toggle("on", i === state.plan); });
      note.textContent = state.plan >= 0 ? D.plans[state.plan].note : "Your own edit of the week. Click a block to remove it.";
      var shown = transform(state.week, state);
      var r = analyse(state.week, state);
      grid.innerHTML = "";
      shown.forEach(function (d, i) {
        var col = el("div", "yh-day" + (d.length ? "" : " off"));
        col.appendChild(el("b", null, D.days[i] + " · " + r.days[i].minutes + " min"));
        d.forEach(function (c, j) {
          var bl = BL[c], chip = el("button", "yh-blk yh-" + bl.cat, bl.name); chip.type = "button";
          chip.title = bl.min + " min · " + D.cats[bl.cat].label;
          if (!state.sunday && !state.busy) chip.addEventListener("click", function () { state.week[i].splice(j, 1); state.plan = -1; draw(); });
          col.appendChild(chip);
        });
        if (!d.length) col.appendChild(el("span", "yh-rest", "day off"));
        grid.appendChild(col);
      });
      read.innerHTML = "";
      [["Minutes", r.minutes], ["Aerobic min (need 150)", r.aerobic], ["Strength days (need 2)", r.strengthDays],
       ["Balance days", r.balanceDays], ["Spine directions", r.dirsCovered + " of 4"], ["Practice days", r.practiceDays],
       ["Longest gap", r.longestGap + (r.longestGap === 1 ? " day" : " days")], ["MET-minutes", r.metMinutes]].forEach(function (t) {
        var k = el("div", "yh-stat"); k.appendChild(el("span", "yh-v", String(t[1]))); k.appendChild(el("span", "yh-k", t[0])); read.appendChild(k);
      });
      flags.innerHTML = "";
      var f = [];
      if (!r.meetsAerobic) f.push("Aerobic: " + r.aerobic + " of 150 moderate minutes. Gentle yoga sits under 3 MET; walking or vigorous flow fills this.");
      if (!r.meetsStrength) f.push("Strength: " + r.strengthDays + " of 2 days.");
      if (r.missingDirs.length) f.push("Spine directions missing: " + r.missingDirs.join(", ") + ".");
      r.unpaired.forEach(function (u) { f.push("Unpaired side: " + u + "."); });
      if (r.longestGap >= 3) f.push("Longest gap " + r.longestGap + " days off in a row.");
      if (!f.length) f.push("Every check passes for this week.");
      f.forEach(function (t) { flags.appendChild(el("li", null, t)); });
    }
    draw();
  }
  function boot() { var h = document.getElementById("yh-bench"); if (h) mount(h); }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", boot); else boot();
})(typeof window !== "undefined" ? window : globalThis);
