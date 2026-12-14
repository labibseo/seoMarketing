// قائمة الجوال + الرأس الزجاجي + حركة الظهور
(function () {
  var header = document.getElementById('header');
  var menu = document.getElementById('mobileMenu');
  var burger = document.getElementById('burger');
  var MENU = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h16M4 6h16M4 18h16"/></svg>';
  var CLOSE = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 6 6 18M6 6l12 12"/></svg>';

  function sync() { header.classList.toggle('scrolled', menu.classList.contains('open') || window.scrollY > 12); }
  burger.addEventListener('click', function () {
    var open = menu.classList.toggle('open');
    burger.innerHTML = open ? CLOSE : MENU;
    document.body.style.overflow = open ? 'hidden' : '';
    sync();
  });
  window.addEventListener('scroll', sync, { passive: true });
  sync();

  var els = document.querySelectorAll('.reveal');
  if (!('IntersectionObserver' in window)) { els.forEach(function (el) { el.classList.add('is-visible'); }); return; }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-visible'); io.unobserve(e.target); } });
  }, { threshold: 0.12, rootMargin: '0px 0px -60px 0px' });
  els.forEach(function (el) { io.observe(el); });
})();
