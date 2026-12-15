/* Evolutionäre Algorithmen — Lernplattform
   Verbessert die statischen Seiten: Fortschritt (localStorage), Quiz-Interaktivität,
   Code-Runner, Navigation. Ohne dieses Skript bleiben alle Inhalte lesbar. */
(function () {
  "use strict";

  var NS = "evo-alg";

  function safeGet(key) {
    try { return window.localStorage.getItem(key); } catch (e) { return null; }
  }
  function safeSet(key, value) {
    try { window.localStorage.setItem(key, value); } catch (e) { /* Speicher nicht verfügbar */ }
  }
  function safeRemove(key) {
    try { window.localStorage.removeItem(key); } catch (e) { /* ignore */ }
  }

  function manifest() {
    var el = document.getElementById("manifest-data");
    if (!el) return null;
    try { return JSON.parse(el.textContent); } catch (e) { return null; }
  }

  /* Lokalisierung: vom Build injizierte UI-Texte, mit englischen Defaults
     (alle Seiten haben das ui-strings-Tag; Defaults sind nur Fallback) */
  var UI_DEFAULTS = {
    progress_done: "{visited} of {total} lessons completed",
    done_mark: "Mark as completed",
    done_unmark: "Completed — click to reset",
    quiz_score: "Interim score: {correct} of {total} questions answered correctly.",
    runnable_error: "Error: ",
    runnable_no_output: "(no output)"
  };
  function uiStrings() {
    var el = document.getElementById("ui-strings");
    var s = {};
    for (var k in UI_DEFAULTS) s[k] = UI_DEFAULTS[k];
    if (el) {
      try {
        var parsed = JSON.parse(el.textContent);
        for (var k2 in parsed) s[k2] = parsed[k2];
      } catch (e) { /* Defaults behalten */ }
    }
    return s;
  }
  function fmt(template, vars) {
    return template.replace(/\{(\w+)\}/g, function (m, key) {
      return (key in vars) ? vars[key] : m;
    });
  }

  /* ---------------- Fortschritt: explizit als erledigt markierte Lektionen
     Speicherung schlüsselbasiert (evo-alg.progress.done, Array von Slugs).
     Da die Slugs über alle Sprachversionen identisch sind, ist der Status
     sprachübergreifend einheitlich. Kein automatisches Markieren beim
     Besuchen — nur per Button. Ohne JS bleibt der Button verborgen. */
  var DONE_KEY = "evo-alg.progress.done";
  function loadDone() {
    try {
      var d = JSON.parse(safeGet(DONE_KEY) || "[]");
      return Array.isArray(d) ? d : [];
    } catch (e) { return []; }
  }
  function initProgress() {
    var m = manifest();
    if (!m || !m.lessons) return;
    /* Altes automatisches Besuchs-Schema aufräumen (andere Semantik) */
    safeRemove(NS + ".progress.visited");
    var slug = currentSlug();
    var strings = uiStrings();
    function render() {
      var done = loadDone();
      var text = fmt(strings.progress_done, { visited: done.length, total: m.lessons.length });
      var indicators = document.querySelectorAll("[data-progress]");
      for (var i = 0; i < indicators.length; i++) indicators[i].textContent = text;
      /* Fortschrittsbalken (rechte Rail, Desktop) */
      var pct = m.lessons.length ? Math.round((done.length / m.lessons.length) * 100) : 0;
      var bars = document.querySelectorAll("[data-progress-bar]");
      for (var b = 0; b < bars.length; b++) bars[b].style.width = pct + "%";
    }
    var box = document.querySelector("[data-done-toggle]");
    if (box && slug) {
      var btn = box.querySelector("[data-done]");
      var label = box.querySelector("[data-done-label]");
      function renderBtn() {
        var isDone = loadDone().indexOf(slug) !== -1;
        btn.setAttribute("aria-pressed", isDone ? "true" : "false");
        if (label) label.textContent = isDone ? strings.done_unmark : strings.done_mark;
      }
      btn.addEventListener("click", function () {
        var done = loadDone();
        var idx = done.indexOf(slug);
        if (idx === -1) done.push(slug); else done.splice(idx, 1);
        safeSet(DONE_KEY, JSON.stringify(done));
        renderBtn();
        render();
      });
      box.hidden = false;
      renderBtn();
    }
    render();
  }

  function currentSlug() {
    var path = window.location.pathname;
    var m = path.match(/pages\/([\w.-]+)\.html$/);
    return m ? m[1] : null;
  }

  /* ---------------- Navigation (mobil) ---------------- */
  function initNav() {
    var toggle = document.querySelector(".nav-toggle");
    var sidebar = document.querySelector(".sidebar");
    if (!toggle || !sidebar) return;
    toggle.addEventListener("click", function () {
      sidebar.classList.toggle("open");
    });
    /* Mobil: Drawer nach der Auswahl einer Lektion schließen */
    var links = sidebar.querySelectorAll("a");
    for (var i = 0; i < links.length; i++) {
      links[i].addEventListener("click", function () {
        sidebar.classList.remove("open");
      });
    }
  }

  /* ---------------- Quiz ---------------- */
  function initQuizzes() {
    var sections = document.querySelectorAll(".quiz[data-quiz]");
    for (var s = 0; s < sections.length; s++) initQuiz(sections[s]);
  }

  function initQuiz(section) {
    var slug = section.getAttribute("data-quiz");
    var dataEl = section.querySelector(".quiz-data");
    if (!dataEl) return;
    var quiz;
    try { quiz = JSON.parse(dataEl.textContent); } catch (e) { return; }

    var items = section.querySelectorAll(".quiz-item");
    var storeKey = NS + ".quiz." + slug;
    var results = {};
    try { results = JSON.parse(safeGet(storeKey) || "{}"); } catch (e) { results = {}; }

    var scoreEl = section.querySelector(".quiz-score");
    var strings = uiStrings();

    function updateScore() {
      var answered = 0, correct = 0;
      for (var k in results) {
        answered++;
        if (results[k] && results[k].correct) correct++;
      }
      if (answered > 0) {
        scoreEl.hidden = false;
        scoreEl.textContent = fmt(strings.quiz_score, { correct: correct, total: quiz.items.length });
      }
    }

    function restore() {
      for (var i = 0; i < items.length; i++) {
        var idx = parseInt(items[i].getAttribute("data-index"), 10);
        var r = results[idx];
        if (!r) continue;
        applyState(items[i], quiz.items[idx], r, true);
      }
      updateScore();
    }

    function applyState(itemEl, item, r, restoreMode) {
      itemEl.classList.remove("correct", "incorrect");
      var solution = itemEl.querySelector(".quiz-solution");
      if (solution) solution.open = !!r.revealed;
      if (r.correct) {
        itemEl.classList.add("correct");
      } else if (r.attempts && r.attempts >= 1 && r.revealed) {
        itemEl.classList.add("incorrect");
      }
      if (!restoreMode) markChoice(itemEl, item, r);
    }

    function markChoice(itemEl, item, r) {
      var inputs = itemEl.querySelectorAll("input[type=radio], input[type=checkbox]");
      var correctSet = {};
      if (Array.isArray(item.correct)) {
        for (var c = 0; c < item.correct.length; c++) correctSet[item.correct[c]] = true;
      } else {
        correctSet[item.correct] = true;
      }
      for (var i = 0; i < inputs.length; i++) {
        var val = parseInt(inputs[i].value, 10);
        if (correctSet[val]) inputs[i].checked = true;
      }
    }

    function check(itemEl, item) {
      var idx = parseInt(itemEl.getAttribute("data-index"), 10);
      var r = results[idx] || { attempts: 0, correct: false, revealed: false };
      var wasCorrect = r.correct;

      if (item.type === "single-choice" || item.type === "multiple-choice") {
        var selected = [];
        var inputs = itemEl.querySelectorAll("input:checked");
        for (var i = 0; i < inputs.length; i++) selected.push(parseInt(inputs[i].value, 10));
        if (selected.length === 0) return;
        var correctSet = {};
        if (Array.isArray(item.correct)) {
          for (var c = 0; c < item.correct.length; c++) correctSet[item.correct[c]] = true;
        } else {
          correctSet[item.correct] = true;
        }
        var ok = selected.length === Object.keys(correctSet).length;
        for (var k in correctSet) {
          if (selected.indexOf(parseInt(k, 10)) === -1) { ok = false; break; }
        }
        r.attempts++;
        if (ok) {
          r.correct = true;
          r.revealed = true;
        }
      } else if (item.type === "text") {
        var input = itemEl.querySelector(".quiz-text");
        var value = (input && input.value ? input.value : "").trim();
        if (!value) return;
        var pattern = new RegExp(item.answer_pattern, "i");
        r.attempts++;
        if (pattern.test(value)) {
          r.correct = true;
          r.revealed = true;
        } else if (r.attempts >= 2) {
          r.revealed = true; /* Erklärung erst nach einem Fehlversuch zeigen */
        }
      }

      results[idx] = r;
      safeSet(storeKey, JSON.stringify(results));
      applyState(itemEl, item, r, false);
      updateScore();
      if (!wasCorrect && r.correct) return;
    }

    for (var i = 0; i < items.length; i++) {
      (function (itemEl) {
        var idx = parseInt(itemEl.getAttribute("data-index"), 10);
        var btn = itemEl.querySelector(".quiz-check");
        if (!btn) return;
        btn.addEventListener("click", function () {
          check(itemEl, quiz.items[idx]);
        });
      })(items[i]);
    }

    /* Ohne JS sind Lösungen sofort sichtbar (details); mit JS erst nach Freischaltung */
    var solutions = section.querySelectorAll(".quiz-solution");
    for (var j = 0; j < solutions.length; j++) solutions[j].open = false;

    restore();
  }

  /* ---------------- Code-Runner ---------------- */
  function initRunnables() {
    var blocks = document.querySelectorAll(".runnable");
    for (var i = 0; i < blocks.length; i++) initRunnable(blocks[i]);
  }

  function initRunnable(block) {
    var input = block.querySelector(".runnable-input");
    var output = block.querySelector(".runnable-output");
    var btn = block.querySelector(".runnable-run");
    if (!input || !output || !btn) return;
    var strings = uiStrings();
    btn.addEventListener("click", function () {
      var lines = [];
      var fakeConsole = {
        log: function () {
          lines.push(Array.prototype.map.call(arguments, String).join(" "));
        }
      };
      output.textContent = "";
      try {
        /* Sandboxed, lokal: Function-Konstruktor, keine Module, keine DOM-Zugriffe */
        var fn = new Function("console", input.value);
        fn(fakeConsole);
        output.textContent = lines.join("\n") || strings.runnable_no_output;
      } catch (e) {
        output.textContent = strings.runnable_error + e.message;
      }
    });
  }

  /* ---------------- Dark Mode: Auto / Dunkel / Hell ----------------
     Explizite Wahl per Umschalter; Standard ist Auto (System-Präferenz
     via prefers-color-scheme). Ohne JS bleibt die Auswahl verborgen und
     allein die System-Präferenz wirkt. */
  function initTheme() {
    var switches = document.querySelectorAll("[data-theme-switch]");
    if (!switches.length) return;
    /* Alle Instancen einsammeln (Desktop: Sidebar, Mobil: fixe Leiste) */
    var btns = [];
    for (var s = 0; s < switches.length; s++) {
      var found = switches[s].querySelectorAll("[data-theme-set]");
      for (var f = 0; f < found.length; f++) btns.push(found[f]);
    }
    var strings = uiStrings();
    var labels = {
      auto: strings.theme_auto,
      dark: strings.theme_dark,
      light: strings.theme_light
    };
    function getMode() {
      var m = safeGet(NS + ".theme");
      return (m === "dark" || m === "light") ? m : "auto";
    }
    function render(mode) {
      for (var i = 0; i < btns.length; i++) {
        var b = btns[i];
        var m = b.getAttribute("data-theme-set");
        b.setAttribute("aria-pressed", m === mode ? "true" : "false");
        if (labels[m]) b.textContent = labels[m];
      }
      for (var j = 0; j < switches.length; j++) {
        switches[j].setAttribute("data-theme-mode", mode);
      }
    }
    function apply(mode) {
      var root = document.documentElement;
      if (mode === "auto") root.removeAttribute("data-theme");
      else root.setAttribute("data-theme", mode);
      safeSet(NS + ".theme", mode);
      render(mode);
    }
    for (var i = 0; i < btns.length; i++) {
      btns[i].addEventListener("click", function () {
        apply(this.getAttribute("data-theme-set"));
      });
    }
    render(getMode());
  }

  function init() {
    initProgress();
    initNav();
    initQuizzes();
    initRunnables();
    initTheme();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();