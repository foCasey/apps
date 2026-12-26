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

  // 단톡방: 보는 사람의 시계에 맞는 대화로 바꿈 (대화와 시간은 tools/story.py)
  const box = document.getElementById('chat'), again = document.getElementById('again'), tip = document.getElementById('next');
  const day = box.innerHTML, talks = [...document.querySelectorAll('.chat template')];
  const pick = d => {
    const h = d.getHours() + d.getMinutes() / 60, w = d.getDay();
    const on = (t, h, w) => t.dataset.days.includes(w) && h >= +t.dataset.from && h < +t.dataset.to;
    return talks.find(t => on(t, h, w) || on(t, h + 24, (w + 6) % 7))?.dataset.slot;     // 지금 시간의 칸 번호
  };
  const two = n => String(n).padStart(2, '0');
  let turn = 0;
  const fill = () => {
    const d = new Date(), slot = pick(d), next = new Date(d), some = talks.filter(t => t.dataset.slot === slot);
    box.innerHTML = some.length ? some[((some[0].dataset.days.length > 1 ? d.getDate() : 0) + turn) % some.length].innerHTML : day;   // 날마다 다른 것부터. 그날만 하는 얘기는 항상 먼저
    again.textContent = some.length > 1 ? '다른 얘기 보기' : '다시 보기';
    box.querySelectorAll('time').forEach(t => { t.textContent = two(d.getHours()) + ':' + two(d.getMinutes()); });
    next.setMinutes(next.getMinutes() < 30 ? 30 : 60, 0, 0);
    while (pick(next) === slot) next.setMinutes(next.getMinutes() + 30);
    const h = next.getHours(), part = h < 6 ? '새벽' : h < 10 ? '아침' : h < 12 ? '오전' : h < 18 ? '낮' : h < 21 ? '저녁' : '밤';
    tip.textContent = `${part} ${h % 12 || 12}시${next.getMinutes() ? ' 반' : ''}에는 다른 얘기를 해요`; tip.hidden = false;
    return [...box.children];
  };
  let rows = fill();
  if (calm) {                                                       // 움직임을 끈 휴대폰: 대화를 처음부터 다 보여 줌
    again.hidden = false;
    again.onclick = () => { turn++; fill(); box.scrollTop = 0; };
    return;
  }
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
  const start = () => { i = 0; again.hidden = true; rows = fill(); rows.forEach(r => { r.classList.add('off'); r.classList.remove('in', 'typing'); }); next(); };
  box.addEventListener('click', () => { if (i < rows.length) say(); });   // 누르면 바로 다음 말
  again.addEventListener('click', () => { turn++; start(); });
  rows.forEach(r => r.classList.add('off'));
  new IntersectionObserver((e, o) => { if (e[0].isIntersecting) { o.disconnect(); start(); } }, { threshold: .3 }).observe(box);
})();
