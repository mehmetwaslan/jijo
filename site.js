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
  // the logo hedgehog bobs only while it is out walking
  var hog = document.querySelector('.hogstep');
  if (hog) {
    var t1, t2;
    var cycle = function () {
      var d = parseFloat(getComputedStyle(hog).animationDuration) * 1000 || 60000;
      clearTimeout(t1); clearTimeout(t2);
      hog.classList.add('bob');
      t1 = setTimeout(function () { hog.classList.remove('bob'); }, d * 0.32);
      t2 = setTimeout(function () { hog.classList.add('bob'); }, d * 0.34);
      setTimeout(function () { hog.classList.remove('bob'); }, d * 0.66);
    };
    hog.addEventListener('animationstart', function (e) { if (e.animationName === 'logoWalk') cycle(); });
    hog.addEventListener('animationiteration', function (e) { if (e.animationName === 'logoWalk') cycle(); });
  }
})();
