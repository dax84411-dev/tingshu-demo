(function () {
  'use strict';

  var D = window.DEMO_DATA;
  if (!D || !D.samples || !D.samples.length) return;

  var audio = new Audio();
  var cur = 0;
  var activeSentence = -1;

  function $(id) { return document.getElementById(id); }
  var tabsEl = $('tabs');
  var trEl = $('transcript');
  var playBtn = $('playBtn');
  var npTitle = $('npTitle');
  var curTime = $('curTime');
  var durTime = $('durTime');
  var fill = $('trackFill');
  var track = $('track');

  function fmt(s) {
    s = Math.max(0, Math.floor(s || 0));
    var m = Math.floor(s / 60);
    var r = s % 60;
    return m + ':' + (r < 10 ? '0' + r : r);
  }

  function setPlaying(on) {
    if (on) playBtn.classList.add('is-playing');
    else playBtn.classList.remove('is-playing');
  }

  function buildTabs() {
    D.samples.forEach(function (s, i) {
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'tab';
      b.setAttribute('role', 'tab');
      b.textContent = s.title;
      b.addEventListener('click', function () { switchTo(i); });
      tabsEl.appendChild(b);
    });
  }

  function renderTranscript(sample) {
    trEl.innerHTML = '';
    sample.sentences.forEach(function (sen, i) {
      var li = document.createElement('li');
      li.textContent = sen.text;
      li.addEventListener('click', function () {
        audio.currentTime = sen.t;
        if (audio.paused) {
          var p = audio.play();
          if (p && p.catch) p.catch(function () {});
        }
      });
      trEl.appendChild(li);
    });
    activeSentence = -1;
  }

  function switchTo(i) {
    cur = i;
    var sample = D.samples[i];
    Array.prototype.forEach.call(tabsEl.children, function (b, j) {
      b.classList.toggle('is-on', j === i);
    });
    audio.pause();
    audio.src = sample.audio;
    audio.load();
    npTitle.textContent = sample.title;
    durTime.textContent = fmt(sample.duration);
    curTime.textContent = '0:00';
    fill.style.width = '0%';
    renderTranscript(sample);
    setPlaying(false);
  }

  playBtn.addEventListener('click', function () {
    if (audio.paused) {
      var p = audio.play();
      if (p && p.catch) p.catch(function () {});
    } else {
      audio.pause();
    }
  });

  audio.addEventListener('play', function () { setPlaying(true); });
  audio.addEventListener('pause', function () { setPlaying(false); });
  audio.addEventListener('ended', function () { setPlaying(false); });
  audio.addEventListener('loadedmetadata', function () {
    if (isFinite(audio.duration) && audio.duration > 0) {
      durTime.textContent = fmt(audio.duration);
    }
  });

  audio.addEventListener('timeupdate', function () {
    var sample = D.samples[cur];
    var t = audio.currentTime;
    curTime.textContent = fmt(t);
    fill.style.width = Math.min(100, (t / (sample.duration || 1)) * 100) + '%';

    var idx = -1;
    for (var i = 0; i < sample.sentences.length; i++) {
      if (t >= sample.sentences[i].t - 0.06) idx = i;
    }
    if (idx !== activeSentence) {
      activeSentence = idx;
      Array.prototype.forEach.call(trEl.children, function (li, j) {
        li.classList.toggle('is-on', j === idx);
      });
      if (idx >= 0 && trEl.children[idx] && trEl.children[idx].scrollIntoView) {
        trEl.children[idx].scrollIntoView({ block: 'nearest', behavior: 'smooth' });
      }
    }
  });

  /* 点进度条跳转 */
  track.addEventListener('click', function (e) {
    var r = track.getBoundingClientRect();
    var p = Math.max(0, Math.min(1, (e.clientX - r.left) / r.width));
    var sample = D.samples[cur];
    audio.currentTime = p * (sample.duration || 1);
  });

  /* 空格键 播放/暂停 */
  document.addEventListener('keydown', function (e) {
    if (e.code === 'Space' && e.target === document.body) {
      e.preventDefault();
      playBtn.click();
    }
  });

  buildTabs();
  switchTo(0);
})();