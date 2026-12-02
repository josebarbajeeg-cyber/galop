(() => {
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;

  $$('[data-year]').forEach(e => { e.textContent = new Date().getFullYear(); });

  /* header, back to top */
  const head = $('.top'), up = $('.to-top');
  const onScroll = () => {
    head.classList.toggle('small-head', scrollY > 30);
    up.classList.toggle('show', scrollY > 700);
  };
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  up.addEventListener('click', () => scrollTo({ top: 0, behavior: reduced ? 'auto' : 'smooth' }));

  /* mobile menu */
  const burger = $('.burger'), menu = $('#menu');
  const setMenu = open => {
    menu.classList.toggle('open', open);
    burger.setAttribute('aria-expanded', open);
    document.body.style.overflow = open ? 'hidden' : '';
  };
  burger.addEventListener('click', () => setMenu(burger.getAttribute('aria-expanded') !== 'true'));
  addEventListener('keydown', e => { if (e.key === 'Escape') setMenu(false); });
  menu.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });
  matchMedia('(min-width: 1181px)').addEventListener('change', () => setMenu(false));

  /* slider */
  const hero = $('.hero');
  if (hero) {
    const slides = $$('.slide', hero), tabs = $$('.tab', hero), pause = $('.pause', hero);
    let i = 0, timer, paused = reduced;
    const show = n => {
      i = (n + slides.length) % slides.length;
      slides.forEach((s, k) => { s.classList.toggle('on', k === i); s.inert = k !== i; });
      tabs.forEach((t, k) => { t.classList.remove('on'); if (k === i) { void t.offsetWidth; t.classList.add('on'); } });
      clearTimeout(timer);
      if (!paused) timer = setTimeout(() => show(i + 1), 7000);
    };
    const setPaused = p => {
      paused = p;
      hero.classList.toggle('paused', p);
      pause.setAttribute('aria-pressed', p);
      pause.textContent = p ? '►' : '❚❚';
      show(i);
    };
    tabs.forEach((t, k) => t.addEventListener('click', () => show(k)));
    pause.addEventListener('click', () => setPaused(!paused));
    let x0 = null;
    hero.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; }, { passive: true });
    hero.addEventListener('touchend', e => {
      if (x0 === null) return;
      const d = e.changedTouches[0].clientX - x0;
      if (Math.abs(d) > 50) show(i + (d < 0 ? 1 : -1));
      x0 = null;
    });
    setPaused(paused);
  }

  /* reveal on scroll + count up */
  const count = el => {
    const end = Number(el.dataset.count);
    if (reduced) return;
    const t0 = performance.now();
    const step = t => {
      const p = Math.min(1, (t - t0) / 1600);
      el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3)));
      if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };
  const io = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (!e.isIntersecting) return;
      e.target.classList.add('in');
      $$('[data-count]', e.target).forEach(count);
      io.unobserve(e.target);
    });
  }, { rootMargin: '0px 0px -8% 0px' });
  $$('.rv, .wipe').forEach(el => io.observe(el));

  /* highlight the current section in the project sub-menu */
  const links = $$('.subnav a');
  if (links.length) {
    const spy = new IntersectionObserver(entries => {
      entries.forEach(e => {
        if (!e.isIntersecting) return;
        links.forEach(a => {
          const on = a.hash === '#' + e.target.id;
          a.classList.toggle('on', on);
          if (on) a.parentElement.scrollTo({ left: a.offsetLeft - 40, behavior: 'smooth' });
        });
      });
    }, { rootMargin: '-35% 0px -60% 0px' });
    links.forEach(a => { const s = $(a.hash); if (s) spy.observe(s); });
  }

  /* photo viewer */
  const box = $('.lightbox');
  const shots = $$('.shot');
  if (box && shots.length) {
    const img = $('img', box), cap = $('figcaption', box);
    let k = 0;
    const set = n => {
      k = (n + shots.length) % shots.length;
      img.src = shots[k].dataset.full;
      img.alt = cap.textContent = shots[k].dataset.cap;
    };
    shots.forEach((s, n) => s.addEventListener('click', () => { set(n); box.showModal(); }));
    $('.lb-close', box).addEventListener('click', () => box.close());
    $('.lb-prev', box).addEventListener('click', () => set(k - 1));
    $('.lb-next', box).addEventListener('click', () => set(k + 1));
    box.addEventListener('click', e => { if (e.target === box) box.close(); });
    box.addEventListener('keydown', e => {
      if (e.key === 'ArrowLeft') set(k - 1);
      if (e.key === 'ArrowRight') set(k + 1);
    });
  }

  /* contact form opens WhatsApp with the message ready */
  $$('form[data-wa]').forEach(f => f.addEventListener('submit', e => {
    e.preventDefault();
    const d = new FormData(f);
    const lines = [`${f.dataset.hello} ${d.get('name')}.`, `${f.dataset.int}: ${d.get('interest')}.`];
    if (d.get('email')) lines.push(`${f.dataset.mail}: ${d.get('email')}`);
    if (d.get('message')) lines.push(d.get('message'));
    window.open(`https://wa.me/${f.dataset.wa}?text=${encodeURIComponent(lines.join('\n'))}`, '_blank', 'noopener');
  }));
})();
