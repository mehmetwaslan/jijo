(function () {
  var btn = document.querySelector('.menu-toggle');
  var nav = document.getElementById('nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }
  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px' });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }
  // hide broken media so the earth-coloured background shows instead of a broken icon
  document.querySelectorAll('.tile-img img').forEach(function (img) {
    img.addEventListener('error', function () { img.style.visibility = 'hidden'; });
  });
  // phones sometimes refuse to start a background video on their own (battery saver,
  // data saver); start it again when the page is ready and on the first touch or scroll
  var vids = document.querySelectorAll('video[autoplay]');
  if (vids.length) {
    var kick = function () {
      vids.forEach(function (v) {
        v.muted = true; v.defaultMuted = true; v.playsInline = true;
        if (v.paused) { var p = v.play(); if (p && p.catch) p.catch(function () {}); }
      });
    };
    kick();
    window.addEventListener('load', kick);
    window.addEventListener('pageshow', kick);
    document.addEventListener('visibilitychange', function () { if (!document.hidden) kick(); });
    ['touchstart', 'touchend', 'click', 'scroll'].forEach(function (ev) {
      window.addEventListener(ev, kick, { passive: true });
    });
  }
})();
