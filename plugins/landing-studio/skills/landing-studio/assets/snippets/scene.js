// Scene runner: a looping animation that plays only while its element is on screen.
//   escena(el, async function (vivo) { ...one round...; if (!vivo()) return; await espera(500); ... });
// The runner repeats the round while the element is visible and stops at the next vivo() check after it leaves.
var $ = function (s, r) { return (r || document).querySelector(s); };
var $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
var espera = function (ms) { return new Promise(function (r) { setTimeout(r, ms); }); };

// Run fn once, the first time el becomes visible (reveals).
function cuando(el, fn, th) {
  new IntersectionObserver(function (es, o) {
    es.forEach(function (e) { if (e.isIntersecting) { fn(e.target); o.unobserve(e.target); } });
  }, { threshold: th || .3 }).observe(el);
}

// on() when el enters the screen, off() when it leaves.
function mientras(el, on, off) {
  new IntersectionObserver(function (es) { es[0].isIntersecting ? on() : off && off(); }, { threshold: .15 }).observe(el);
}

function escena(el, fn) {
  if (matchMedia('(prefers-reduced-motion:reduce)').matches) return;
  var tok = null;
  mientras(el, function () {
    if (tok) return;
    var me = tok = {};
    (async function () { while (tok === me) { await fn(function () { return tok === me; }); } })();
  }, function () { tok = null; });
}

// Example: a streak that counts up across five day circles.
// escena($('#rach'), async function (vivo) {
//   var ds = $$('#rach .dias span');
//   ds.forEach(function (d) { d.classList.remove('ok'); });
//   for (var j = 0; j < ds.length; j++) { if (!vivo()) return; ds[j].classList.add('ok'); await espera(500); }
//   await espera(1800);
// });
