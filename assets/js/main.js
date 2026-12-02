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

  /* videos: loaded only when needed; poster only with reduced motion or data saver */
  let videoOk = !reduced && !(navigator.connection && navigator.connection.saveData);
  const play = v => {
    if (!v || !videoOk) return;
    if (!v.src) v.src = v.dataset.src;
    v.muted = true;
    v.play().catch(() => {});
  };

  /* slider */
  const hero = $('.hero');
  if (hero) {
    const slides = $$('.slide', hero), tabs = $$('.tab', hero), pause = $('.pause', hero);
    let i = 0, timer, paused = !videoOk, seen = true;
    const show = (n, restart = true) => {
      i = (n + slides.length) % slides.length;
      slides.forEach((s, k) => {
        const v = $('video', s);
        s.classList.toggle('on', k === i);
        s.inert = k !== i;
        if (k === i && !paused && seen) {
          if (restart && v.src) v.currentTime = 0;
          play(v);
        } else if (k !== i) {
          setTimeout(() => { if (!s.classList.contains('on')) v.pause(); }, 1200);
        } else v.pause();
      });
      tabs.forEach((t, k) => { t.classList.remove('on'); if (k === i) { void t.offsetWidth; t.classList.add('on'); } });
      clearTimeout(timer);
      if (!paused && seen) timer = setTimeout(() => show(i + 1), 10000);
    };
    const setPaused = p => {
      paused = p;
      hero.classList.toggle('paused', p);
      pause.setAttribute('aria-pressed', p);
      pause.textContent = p ? '►' : '❚❚';
      show(i, false);
    };
    tabs.forEach((t, k) => t.addEventListener('click', () => show(k)));
    pause.addEventListener('click', () => { if (paused) videoOk = true; setPaused(!paused); });
    let x0 = null;
    hero.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; }, { passive: true });
    hero.addEventListener('touchend', e => {
      if (x0 === null) return;
      const d = e.changedTouches[0].clientX - x0;
      if (Math.abs(d) > 50) show(i + (d < 0 ? 1 : -1));
      x0 = null;
    });
    setPaused(paused);
    new IntersectionObserver(([e]) => {
      if (e.isIntersecting === seen) return;
      seen = e.isIntersecting;
      show(i, false);
    }).observe(hero);
  }

  /* project doors: each one is a small slideshow */
  $$('.door').forEach((door, order) => {
    const pics = $$('.door-slides img', door), kind = $('.door-kind', door), pause = $('.door-pause', door);
    let i = 0, timer, stopped = reduced, visible = false;
    const load = k => { const p = pics[k]; if (p.dataset.src && !p.getAttribute('src')) p.src = p.dataset.src; };
    const show = n => {
      i = (n + pics.length) % pics.length;
      load(i); load((i + 1) % pics.length);
      pics.forEach((p, k) => p.classList.toggle('on', k === i));
      kind.textContent = pics[i].dataset.kind;
    };
    const run = () => {
      clearTimeout(timer);
      pause.textContent = stopped ? '►' : '❚❚';
      pause.setAttribute('aria-pressed', stopped);
      if (visible && !stopped) timer = setTimeout(() => { show(i + 1); run(); }, 3800 + order * 600);
    };
    $$('[data-dir]', door).forEach(b => b.addEventListener('click', () => { show(i + Number(b.dataset.dir)); run(); }));
    pause.addEventListener('click', () => { stopped = !stopped; run(); });
    let x0 = null;
    door.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; }, { passive: true });
    door.addEventListener('touchend', e => {
      if (x0 === null) return;
      const d = e.changedTouches[0].clientX - x0;
      if (Math.abs(d) > 50) { e.preventDefault(); show(i + (d < 0 ? 1 : -1)); run(); }
      x0 = null;
    });
    new IntersectionObserver(([e]) => { visible = e.isIntersecting; if (visible) load(1); run(); }).observe(door);
  });

  /* full-width video bands */
  $$('.vband').forEach(band => {
    const v = $('video', band), btn = $('.vtoggle', band);
    let stopped = !videoOk, visible = false;
    const sync = () => {
      if (visible && !stopped) play(v); else v.pause();
      btn.textContent = stopped ? '►' : '❚❚';
      btn.setAttribute('aria-pressed', stopped);
    };
    btn.addEventListener('click', () => { stopped = !stopped; if (!stopped) videoOk = true; sync(); });
    new IntersectionObserver(([e]) => { visible = e.isIntersecting; sync(); }, { threshold: .2 }).observe(band);
  });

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

  /* contact form: sends by email; second button opens WhatsApp with the message ready */
  $$('form[data-ajax]').forEach(f => {
    const state = $('.form-status', f), send = $('button[type="submit"]', f);
    const say = (text, bad) => { state.textContent = text; state.classList.toggle('bad', !!bad); };
    f.addEventListener('submit', async e => {
      e.preventDefault();
      send.disabled = true;
      say(f.dataset.sending);
      try {
        const data = Object.fromEntries(new FormData(f));
        data.page = location.href;
        const r = await fetch(f.dataset.ajax, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
          body: JSON.stringify(data)
        });
        const answer = await r.json();
        if (!r.ok || String(answer.success) !== 'true') throw new Error(answer.message);
        f.reset();
        say(f.dataset.ok);
      } catch (err) {
        say(f.dataset.fail, true);
      }
      send.disabled = false;
    });
    $('.by-wa', f).addEventListener('click', () => {
      const name = f.elements.namedItem('name');
      if (!name.value.trim()) { name.reportValidity(); return; }
      const d = new FormData(f);
      const lines = [`${f.dataset.hello} ${d.get('name')}.`, `${f.dataset.int}: ${d.get('interest')}.`];
      if (d.get('email')) lines.push(`${f.dataset.mail}: ${d.get('email')}`);
      if (d.get('message')) lines.push(d.get('message'));
      window.open(`https://wa.me/${f.dataset.wa}?text=${encodeURIComponent(lines.join('\n'))}`, '_blank', 'noopener');
    });
  });
})();
