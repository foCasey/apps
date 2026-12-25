// 첫 페이지: 친구를 누르면 소리를 내고, 단톡방 말풍선이 하나씩 올라옴
(() => {
  const calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
  const stage = document.querySelector('.stage');
  let pop, hide, frogs = 0;
  const cry = f => {
    const who = f.dataset.k;
    const gift = f.dataset.xmas && (f.gift = !f.gift) && f.dataset.xmas;   // 크리스마스 말과 원래 소리를 번갈아
    if (!gift) frogs = who === 'frog' ? Math.min(frogs + 1, 6) : 0;          // 개구리는 누를수록 길어짐
    pop?.remove(); clearTimeout(hide);
    pop = document.createElement('div');
    pop.className = 'pop' + (frogs > 3 || gift ? ' long' : '');
    pop.setAttribute('role', 'status');
    pop.textContent = gift ? gift : who === 'frog' ? '기록기록'.concat(' 기록기록'.repeat(frogs - 1)) + '!' : f.dataset.s;
    stage.append(pop);
    const s = stage.getBoundingClientRect(), half = pop.offsetWidth / 2;
    const x = f.dataset.x / 800 * s.width, y = f.getBoundingClientRect().top - s.top - 8;   // 머리 바로 위
    pop.style.left = Math.max(half, Math.min(s.width - half, x)) + 'px';
    pop.style.top = y + 'px';
    if (!calm) f.querySelector('.j').animate(
      [{ transform: 'none' }, { transform: 'scale(1.12,.84)', offset: .18 }, { transform: 'translateY(-44px) scale(.94,1.1)', offset: .5 }, { transform: 'scale(1.1,.88)', offset: .82 }, { transform: 'none' }],
      { duration: 460, easing: 'ease-in-out' });
    hide = setTimeout(() => { pop.remove(); frogs = 0; }, gift ? 2600 : 1700);
  };
  stage.querySelectorAll('.f').forEach(f => {
    f.addEventListener('click', () => cry(f));
    f.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); cry(f); } });
  });

  const box = document.getElementById('chat'), again = document.getElementById('again'), rows = [...box.children];
  if (calm) return;                                                // 움직임을 끈 휴대폰: 대화를 처음부터 다 보여 줌
  let i, timer;
  const show = typing => {
    const r = rows[i];
    r.classList.remove('off'); r.classList.toggle('typing', typing); r.classList.toggle('in', !typing);
    box.scrollTop = box.scrollHeight;
  };
  const next = () => {
    clearTimeout(timer);
    if (i >= rows.length) { again.hidden = false; return; }
    show(true);
    timer = setTimeout(say, 420 + Math.min(rows[i].lastElementChild.textContent.length * 28, 700));
  };
  const say = () => { clearTimeout(timer); show(false); i++; timer = setTimeout(next, 750); };
  const start = () => { i = 0; again.hidden = true; rows.forEach(r => { r.classList.add('off'); r.classList.remove('in', 'typing'); }); next(); };
  box.addEventListener('click', () => { if (i < rows.length) say(); });   // 누르면 바로 다음 말
  again.addEventListener('click', start);
  rows.forEach(r => r.classList.add('off'));
  new IntersectionObserver((e, o) => { if (e[0].isIntersecting) { o.disconnect(); start(); } }, { threshold: .3 }).observe(box);
})();
