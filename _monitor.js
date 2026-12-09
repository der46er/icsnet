/* header photo line: every ~1.7 s one print swaps to a drawn photo not shown on the others; about 1 in 100 swaps it is the cat */
(function () {
  var pr = document.querySelectorAll('.mon .pr'), n = pr.length, shown = [], last = -1, i, k, N;
  if (!n) return;
  N = pr[0].querySelectorAll('.sc').length - 1; /* last .sc is the cat */
  function set(p, idx) { var s = pr[p].querySelectorAll('.sc'); if (shown[p] != null) s[shown[p]].classList.remove('on'); s[idx].classList.add('on'); shown[p] = idx; }
  function free() { var f = []; for (k = 0; k < N; k++) if (shown.indexOf(k) < 0) f.push(k); return f[Math.floor(Math.random() * f.length)]; }
  for (i = 0; i < n; i++) set(i, free());
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  function tick() {
    var p; do { p = Math.floor(Math.random() * n); } while (p === last && n > 1); last = p;
    set(p, Math.random() < 0.01 ? N : free());
    setTimeout(tick, 1700);
  }
  setTimeout(tick, 1700);
})();
