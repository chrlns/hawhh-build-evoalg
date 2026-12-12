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

  function manifest() {
    var el = document.getElementById("manifest-data");
    if (!el) return null;
    try { return JSON.parse(el.textContent); } catch (e) { return null; }
  }

  /* ---------------- Fortschritt: besuchte Lektionen ---------------- */
  function initProgress() {
    var m = manifest();
    if (!m || !m.lessons) return;
    var slug = currentSlug();
    var key = NS + ".progress.visited";
    var visited = [];
    try { visited = JSON.parse(safeGet(key) || "[]"); } catch (e) { visited = []; }
    if (slug && visited.indexOf(slug) === -1) {
      visited.push(slug);
      safeSet(key, JSON.stringify(visited));
    }
    var indicators = document.querySelectorAll("[data-progress]");
    var text = visited.length + " von " + m.lessons.length + " Lektionen besucht";
    for (var i = 0; i < indicators.length; i++) indicators[i].textContent = text;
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

    function updateScore() {
      var answered = 0, correct = 0;
      for (var k in results) {
        answered++;
        if (results[k] && results[k].correct) correct++;
      }
      if (answered > 0) {
        scoreEl.hidden = false;
        scoreEl.textContent = "Zwischenstand: " + correct + " von " + quiz.items.length + " Fragen richtig beantwortet.";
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
        output.textContent = lines.join("\n") || "(keine Ausgabe)";
      } catch (e) {
        output.textContent = "Fehler: " + e.message;
      }
    });
  }

  function init() {
    initProgress();
    initNav();
    initQuizzes();
    initRunnables();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();