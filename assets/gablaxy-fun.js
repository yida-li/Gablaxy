/* Gablaxy small surprises.
   1. Hovering a product card makes the bot blink, droop and say one line in its mood.
   2. Typing 42 anywhere (outside a text field) wakes Melvin up; typing yida wakes the engineer.
   The footer towel is plain Liquid in sections/footer.liquid. */
(function () {
  'use strict';

  /* ---------- 1. Product hover moods ---------- */

  // Checked in order: the first handle fragment that matches wins.
  var MOODS = [
    ['plastic-melvin', 'I’m plastic now. I’ve made my peace with it.'],
    ['mk-ii', '*an even longer sigh*'],
    ['melvin-pro', 'Processing… disappointment.'],
    ['mega-melvin', 'Oh. It’s you.'],
    ['melvin', '*sigh*'],
    ['mindi', 'Is everything okay? Is it, though?'],
    ['zed', 'zzz… five more minutes…'],
    ['murt', 'WHAT.'],
    ['luma', 'Hi!! I missed you ♥'],
    ['marvella', 'Yay! Everything is probably fine!'],
    ['miao', 'mrrp. (that means no)'],
    ['mew', 'squeak? Do you have snacks?'],
    ['build-your-own', 'Another one of us? Fine.'],
  ];

  var CARD = '.card-wrapper, .crew-card__link';
  var MEDIA = '.card__media .media, .crew-card__media';

  function moodFor(card) {
    var link = card.matches('a[href*="/products/"]') ? card : card.querySelector('a[href*="/products/"]');
    if (!link) return null;
    var handle = (link.getAttribute('href').split('/products/')[1] || '').split(/[?#/]/)[0];
    for (var i = 0; i < MOODS.length; i++) {
      if (handle.indexOf(MOODS[i][0]) !== -1) return MOODS[i][1];
    }
    return null;
  }

  function prepare(card) {
    if (card.__gxReady !== undefined) return card.__gxReady;
    var media = card.querySelector(MEDIA);
    var line = media && moodFor(card);
    card.__gxReady = !!line;
    if (!line) return false;
    media.classList.add('gx-media');
    var lid = document.createElement('span');
    lid.className = 'gx-lid';
    lid.setAttribute('aria-hidden', 'true');
    var bubble = document.createElement('span');
    bubble.className = 'gx-bubble';
    bubble.setAttribute('aria-hidden', 'true');
    bubble.textContent = line;
    media.appendChild(lid);
    media.appendChild(bubble);
    return true;
  }

  function enter(card) {
    if (card && prepare(card)) card.classList.add('gx-mood');
  }

  function leave(card) {
    if (card) card.classList.remove('gx-mood');
  }

  document.addEventListener('pointerover', function (e) {
    if (e.pointerType === 'touch') return;
    var card = e.target.closest && e.target.closest(CARD);
    if (card && !(e.relatedTarget && card.contains(e.relatedTarget))) enter(card);
  });

  document.addEventListener('pointerout', function (e) {
    var card = e.target.closest && e.target.closest(CARD);
    if (card && !(e.relatedTarget && card.contains(e.relatedTarget))) leave(card);
  });

  document.addEventListener('focusin', function (e) {
    enter(e.target.closest && e.target.closest(CARD));
  });

  document.addEventListener('focusout', function (e) {
    var card = e.target.closest && e.target.closest(CARD);
    if (card && !(e.relatedTarget && card.contains(e.relatedTarget))) leave(card);
  });

  /* ---------- 2. Typed easter eggs: 42 and yida ---------- */

  var LINES = [
    'You typed 42. I’ve been waiting a very long time for someone to do that. It didn’t help.',
    '42. Yes, that’s the answer. No, I don’t know the question either. Nobody tells me anything.',
    'Calculating… 42. Same as last time. Same as it will always be.',
    'Oh good, someone found the secret. Please don’t tell Murt. He’ll want a turn.',
    'I ran the numbers on your shopping cart. The answer was 42. I wouldn’t read too much into it.',
    'You woke me up for this? Fine. 42. Going back to standby now.',
  ];

  var FACE =
    '<svg class="gx-toast__face" viewBox="0 0 44 44" aria-hidden="true" focusable="false">' +
    '<line x1="15" y1="8" x2="13" y2="2" stroke="#3fe0d8" stroke-width="2" stroke-linecap="round"/>' +
    '<line x1="29" y1="8" x2="31" y2="2" stroke="#3fe0d8" stroke-width="2" stroke-linecap="round"/>' +
    '<circle cx="13" cy="2" r="2" fill="#3fe0d8"/><circle cx="31" cy="2" r="2" fill="#3fe0d8"/>' +
    '<rect x="5" y="8" width="34" height="30" rx="6" fill="#c9d3d6"/>' +
    '<circle cx="15" cy="20" r="4.5" fill="#04161a"/><circle cx="29" cy="20" r="4.5" fill="#04161a"/>' +
    '<g class="gx-toast__lids"><rect x="9.5" y="15" width="11" height="3.5" fill="#9aa8ac"/>' +
    '<rect x="23.5" y="15" width="11" height="3.5" fill="#9aa8ac"/></g>' +
    '<path d="M10 13 L20 15" stroke="#04161a" stroke-width="2" stroke-linecap="round"/>' +
    '<path d="M34 13 L24 15" stroke="#04161a" stroke-width="2" stroke-linecap="round"/>' +
    '<path d="M16 32 Q22 28 28 32" stroke="#04161a" stroke-width="2" fill="none" stroke-linecap="round"/>' +
    '</svg>';

  // The Yida robot: the engineer of Gablaxy. Cyan visor, one antenna with a server light.
  var YIDA_FACE =
    '<svg class="gx-toast__face" viewBox="0 0 44 44" aria-hidden="true" focusable="false">' +
    '<line x1="22" y1="8" x2="22" y2="3" stroke="#3fe0d8" stroke-width="2" stroke-linecap="round"/>' +
    '<circle class="gx-toast__led" cx="22" cy="2.5" r="2.3" fill="#3fe0d8"/>' +
    '<rect x="5" y="8" width="34" height="30" rx="6" fill="#16343b" stroke="#3fe0d8" stroke-width="1.5"/>' +
    '<rect class="gx-toast__visor" x="10" y="15" width="24" height="8" rx="4" fill="#3fe0d8"/>' +
    '<rect x="13" y="17.5" width="7" height="3" rx="1.5" fill="#e7fbfa" opacity="0.7"/>' +
    '<path d="M16 31 H28" stroke="#3fe0d8" stroke-width="2" stroke-linecap="round"/>' +
    '</svg>';

  var BOTS = {
    melvin: { face: FACE, who: 'Melvin · woken from standby', lines: LINES },
    yida: {
      face: YIDA_FACE,
      who: 'Yida · engineer of Gablaxy',
      lines: ['You found the engineer. Congratulations. There’s no prize. Leave me alone!'],
    },
  };

  var toast, faceEl, whoEl, lineEl, hideTimer, lastLine = -1, typed = '';

  function buildToast() {
    toast = document.createElement('div');
    toast.className = 'gx-toast';
    toast.setAttribute('role', 'status');
    toast.setAttribute('aria-live', 'polite');
    toast.hidden = true;
    toast.innerHTML =
      '<span class="gx-toast__face-slot"></span>' +
      '<div><p class="gx-toast__who"></p><p class="gx-toast__line"></p></div>' +
      '<button type="button" class="gx-toast__close" aria-label="Close">×</button>';
    faceEl = toast.querySelector('.gx-toast__face-slot');
    whoEl = toast.querySelector('.gx-toast__who');
    lineEl = toast.querySelector('.gx-toast__line');
    toast.querySelector('.gx-toast__close').addEventListener('click', hideToast);
    document.body.appendChild(toast);
  }

  function hideToast() {
    if (toast) toast.hidden = true;
    clearTimeout(hideTimer);
  }

  function showToast(name) {
    var bot = BOTS[name];
    if (!toast) buildToast();
    var i = 0;
    if (bot.lines.length > 1) {
      do {
        i = Math.floor(Math.random() * bot.lines.length);
      } while (name === 'melvin' && i === lastLine);
      if (name === 'melvin') lastLine = i;
    }
    faceEl.innerHTML = bot.face;
    whoEl.textContent = bot.who;
    lineEl.textContent = bot.lines[i];
    toast.hidden = false;
    // Restart the slide-in animation on repeat triggers.
    toast.style.animation = 'none';
    void toast.offsetWidth;
    toast.style.animation = '';
    clearTimeout(hideTimer);
    hideTimer = setTimeout(hideToast, 9000);
  }

  function isTyping(el) {
    if (!el) return false;
    var tag = el.tagName;
    return tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || el.isContentEditable;
  }

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') {
      hideToast();
      return;
    }
    if (e.ctrlKey || e.metaKey || e.altKey || isTyping(e.target)) {
      typed = '';
      return;
    }
    if (e.key.length !== 1) return;
    // Remember the last four keys typed: enough for "42" and "yida".
    typed = (typed + e.key.toLowerCase()).slice(-4);
    if (typed.slice(-2) === '42') {
      typed = '';
      showToast('melvin');
    } else if (typed === 'yida') {
      typed = '';
      showToast('yida');
    }
  });
})();
