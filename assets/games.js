/* Client-side quiz player and virtual hunt. No accounts, ads, or trackers.
   Hunt progress uses localStorage key els-quill-hunt. Quiz pages keep answers
   only in memory for the current visit. */
(function () {
  var HUNT_KEY = 'els-quill-hunt';

  function $(sel, root) { return (root || document).querySelector(sel); }
  function $all(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }

  function normalize(value) {
    return String(value || '').trim().toLowerCase().replace(/[^a-z0-9]+/g, ' ').replace(/\s+/g, ' ').trim();
  }

  function readHunt() {
    try {
      var raw = localStorage.getItem(HUNT_KEY);
      var data = raw ? JSON.parse(raw) : {};
      if (!data || typeof data !== 'object') data = {};
      if (!Array.isArray(data.solved)) data.solved = [];
      return data;
    } catch (e) {
      return { solved: [] };
    }
  }

  function writeHunt(data) {
    try { localStorage.setItem(HUNT_KEY, JSON.stringify(data)); } catch (e) {}
  }

  function loadJson(path) {
    return fetch(path, { credentials: 'same-origin' }).then(function (res) {
      if (!res.ok) throw new Error('Could not load ' + path);
      return res.json();
    });
  }

  function assetPrefix() {
    return document.body.getAttribute('data-asset-prefix') || '';
  }

  function initQuiz() {
    var root = $('#quiz-app');
    if (!root) return;
    var params = new URLSearchParams(window.location.search);
    var quizId = params.get('id') || root.getAttribute('data-quiz-id');
    Promise.all([
      loadJson(assetPrefix() + 'assets/games/quizzes.json'),
      loadJson(assetPrefix() + 'assets/learn/sources.json')
    ]).then(function (parts) {
      var pack = parts[0];
      var catalog = parts[1];
      var quiz = (pack.quizzes || []).filter(function (item) { return item.id === quizId; })[0];
      if (!quiz) {
        root.innerHTML = '<p>Choose a quiz from the <a href="games.html">Games hub</a>.</p>';
        return;
      }
      document.title = quiz.title + ' | Explorers Legacy Studios™';
      var heading = $('#quiz-title');
      if (heading) heading.textContent = quiz.title;
      var eyebrow = $('#quiz-eyebrow');
      if (eyebrow) eyebrow.textContent = quiz.eyebrow;
      var summary = $('#quiz-summary');
      if (summary) summary.textContent = quiz.summary;
      var safety = $('#quiz-safety');
      if (safety) safety.textContent = quiz.safety;
      var index = 0;
      var score = 0;
      var locked = false;

      function renderSources(catalog) {
        var list = $('#quiz-sources');
        if (!list) return;
        list.innerHTML = '';
        var titles = {};
        (catalog || []).forEach(function (entry) { titles[entry.id] = entry.title; });
        (quiz.sources || []).forEach(function (id) {
          var li = document.createElement('li');
          var a = document.createElement('a');
          a.href = 'sources.html#' + id;
          a.textContent = titles[id] || id;
          li.appendChild(a);
          list.appendChild(li);
        });
      }

      function renderQuestion() {
        locked = false;
        var q = quiz.questions[index];
        $('#quiz-progress').textContent = 'Question ' + (index + 1) + ' of ' + quiz.questions.length;
        $('#quiz-prompt').textContent = q.prompt;
        var form = $('#quiz-form');
        form.innerHTML = '';
        var fieldset = document.createElement('fieldset');
        fieldset.className = 'quiz-choices';
        var legend = document.createElement('legend');
        legend.textContent = 'Choose one answer';
        fieldset.appendChild(legend);
        q.choices.forEach(function (choice, i) {
          var label = document.createElement('label');
          var input = document.createElement('input');
          input.type = 'radio';
          input.name = 'quiz-choice';
          input.value = String(i);
          label.appendChild(input);
          label.appendChild(document.createTextNode(choice));
          fieldset.appendChild(label);
        });
        form.appendChild(fieldset);
        var actions = document.createElement('div');
        actions.className = 'quiz-actions';
        var check = document.createElement('button');
        check.type = 'submit';
        check.className = 'button button-primary';
        check.textContent = 'Check this answer';
        actions.appendChild(check);
        form.appendChild(actions);
        $('#quiz-feedback').hidden = true;
        $('#quiz-feedback').textContent = '';
        $('#quiz-next').hidden = true;
        var first = form.querySelector('input');
        if (first) first.focus();
      }

      function showResults() {
        $('#quiz-play').hidden = true;
        var results = $('#quiz-results');
        results.hidden = false;
        $('#quiz-score').textContent = 'You marked ' + score + ' of ' + quiz.questions.length + ' answers. A score is a snapshot of this visit, not a measure of mastery.';
        $('#quiz-results-heading').focus();
      }

      $('#quiz-form').addEventListener('submit', function (event) {
        event.preventDefault();
        if (locked) return;
        var chosen = $('#quiz-form input[name="quiz-choice"]:checked');
        var feedback = $('#quiz-feedback');
        if (!chosen) {
          feedback.hidden = false;
          feedback.dataset.result = 'try';
          feedback.textContent = 'Choose an answer, then check it.';
          return;
        }
        locked = true;
        var q = quiz.questions[index];
        var correct = Number(chosen.value) === q.answer;
        if (correct) score += 1;
        feedback.hidden = false;
        feedback.dataset.result = correct ? 'correct' : 'try';
        feedback.innerHTML = '';
        var lead = document.createElement('p');
        lead.textContent = correct ? 'That matches the source.' : 'That is not the answer used here. The why note is below.';
        var why = document.createElement('p');
        why.textContent = q.why;
        feedback.appendChild(lead);
        feedback.appendChild(why);
        $('#quiz-next').hidden = false;
        $('#quiz-next').focus();
      });

      $('#quiz-next').addEventListener('click', function () {
        index += 1;
        if (index >= quiz.questions.length) showResults();
        else renderQuestion();
      });

      $('#quiz-retry').addEventListener('click', function () {
        index = 0;
        score = 0;
        $('#quiz-results').hidden = true;
        $('#quiz-play').hidden = false;
        renderQuestion();
      });

      renderSources(catalog);
      renderQuestion();
    }).catch(function () {
      root.innerHTML = '<p>The quiz file could not be loaded. Return to the <a href="games.html">Games hub</a>.</p>';
    });
  }

  function clueById(pack, id) {
    return (pack.clues || []).filter(function (clue) { return clue.id === id; })[0];
  }

  function answerMatches(clue, value) {
    var got = normalize(value);
    return (clue.answers || []).some(function (answer) { return normalize(answer) === got; });
  }

  function initClueStation() {
    var station = $('[data-clue-id]');
    if (!station) return;
    var clueId = station.getAttribute('data-clue-id');
    loadJson(assetPrefix() + 'assets/games/hunt.json').then(function (pack) {
      var clue = clueById(pack, clueId);
      if (!clue) return;
      var hunt = readHunt();
      var feedback = $('.clue-feedback', station);
      var next = $('.clue-next', station);
      if (hunt.solved.indexOf(clue.id) !== -1) {
        feedback.hidden = false;
        feedback.dataset.result = 'correct';
        feedback.textContent = 'This clue is already marked on this browser. The next stop is ready.';
        if (next) next.hidden = false;
      }
      station.addEventListener('submit', function (event) {
        event.preventDefault();
        var input = $('input[name="clue-answer"]', station);
        if (!answerMatches(clue, input && input.value)) {
          feedback.hidden = false;
          feedback.dataset.result = 'try';
          feedback.textContent = 'Not yet. Read the clue again, or open the hint.';
          return;
        }
        hunt = readHunt();
        if (hunt.solved.indexOf(clue.id) === -1) hunt.solved.push(clue.id);
        writeHunt(hunt);
        feedback.hidden = false;
        feedback.dataset.result = 'correct';
        feedback.textContent = 'Clue marked. Continue when you are ready.';
        if (next) {
          next.hidden = false;
          next.focus();
        }
        if (clue.id === 'clue-cache') {
          var cache = document.getElementById('quill-cache');
          var locked = document.getElementById('cache-locked');
          if (cache) cache.hidden = false;
          if (locked) locked.hidden = true;
        }
      });
    });
  }

  function initHuntPage() {
    var root = $('#hunt-app');
    if (!root) return;
    loadJson(assetPrefix() + 'assets/games/hunt.json').then(function (pack) {
      var hunt = readHunt();
      var list = $('#hunt-progress-list');
      list.innerHTML = '';
      pack.clues.forEach(function (clue) {
        var li = document.createElement('li');
        var solved = hunt.solved.indexOf(clue.id) !== -1;
        if (solved) li.className = 'solved';
        var a = document.createElement('a');
        a.href = clue.page + '#' + clue.anchor;
        a.textContent = 'Clue ' + clue.step + ': ' + clue.title + (solved ? ' — marked' : '');
        li.appendChild(a);
        list.appendChild(li);
      });
      var allSolved = pack.clues.every(function (clue) { return hunt.solved.indexOf(clue.id) !== -1; });
      var cache = $('#quill-cache');
      var locked = $('#cache-locked');
      if (allSolved) {
        cache.hidden = false;
        if (locked) locked.hidden = true;
      } else {
        cache.hidden = true;
        if (locked) locked.hidden = false;
      }
      var reset = $('#hunt-reset');
      if (reset) {
        reset.addEventListener('click', function () {
          writeHunt({ solved: [] });
          window.location.reload();
        });
      }
      var printBtn = $('#print-certificate');
      if (printBtn) {
        printBtn.addEventListener('click', function () { window.print(); });
      }
    });
  }

  document.addEventListener('DOMContentLoaded', function () {
    initQuiz();
    initClueStation();
    initHuntPage();
  });
})();
