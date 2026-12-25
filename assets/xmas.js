// 해마다 12월 20일부터 31일까지만 켜지는 크리스마스 옷과 눈. 날짜는 보는 사람의 휴대폰 시계를 따름
(() => {
  const now = new Date(), day = now.getDate();
  if (now.getMonth() !== 11 || day < 20) return;
  const late = day > 25;                                     // 26일부터는 '안 벗는' 농담
  const $ = q => document.querySelector(q);
  const line = 'stroke="#fff" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"';
  const horn = 'M-26 -88 Q-40 -112 -66 -126 M-42 -110 Q-40 -126 -46 -142 M26 -88 Q40 -112 66 -126 M42 -110 Q40 -126 46 -142';
  const WEAR = {
    bear: `<path d="M-60 -76 Q-46 -150 14 -152 Q62 -150 88 -108 Q62 -118 46 -108 L60 -76 Z" ${line} fill="#d8344a"/><circle cx="90" cy="-102" r="17" fill="#fff" stroke="#cdd6ee" stroke-width="3"/><rect x="-72" y="-92" width="144" height="28" rx="14" fill="#fff" stroke="#cdd6ee" stroke-width="3"/>`,
    frog: `<path d="${horn}" fill="none" stroke="#fff" stroke-width="25" stroke-linecap="round"/><path d="${horn}" fill="none" stroke="#8a5a34" stroke-width="12" stroke-linecap="round"/><circle cy="-6" r="19" fill="#ea2f45"/><circle cx="-6" cy="-13" r="5" fill="#fff" opacity=".85"/>`,
    rabbit: `<g transform="translate(0 -11) scale(.8)"><path d="M0 -164 L26 -126 H16 L38 -94 H24 L46 -58 H-46 L-24 -94 H-38 L-16 -126 H-26 Z" ${line} fill="#2f9e6e"/><path d="M0 -186 L6 -172 L21 -171 L9 -161 L13 -147 L0 -155 L-13 -147 L-9 -161 L-21 -171 L-6 -172 Z" fill="#ffc933" stroke="#fff" stroke-width="5" stroke-linejoin="round" paint-order="stroke"/><circle cx="-8" cy="-112" r="6" fill="#e5384d"/><circle cx="12" cy="-98" r="6" fill="#ffd23f"/><circle cx="-18" cy="-74" r="6.5" fill="#ffd23f"/><circle cx="8" cy="-72" r="6.5" fill="#e5384d"/><circle cx="27" cy="-68" r="5" fill="#fff"/></g>`,
    cat: `<path d="M0 -82 Q-22 -124 -52 -112 Q-66 -92 -48 -74 Q-24 -66 0 -82 Q22 -124 52 -112 Q66 -92 48 -74 Q24 -66 0 -82 Z" ${line} fill="#d8344a"/><path d="M-6 -82 L-30 -50 L-14 -52 L-8 -38 L2 -74 L10 -38 L16 -52 L32 -50 L8 -82 Z" fill="#b52338"/><circle cy="-84" r="15" fill="#ee5468"/>`,
    penguin: `<path d="M-76 14 Q-58 30 -26 32 Q-12 24 0 32 Q12 24 26 32 Q58 30 76 14 Q88 48 64 62 Q62 88 36 88 Q20 108 0 98 Q-20 108 -36 88 Q-62 88 -64 62 Q-88 48 -76 14 Z" fill="#fff" stroke="#b9c3e0" stroke-width="5" stroke-linejoin="round"/><path d="M-34 58 Q-24 68 -14 58 M14 58 Q24 68 34 58 M-10 78 Q0 88 10 78" fill="none" stroke="#cdd6ee" stroke-width="5" stroke-linecap="round"/>`,
  };
  const SAY = {
    bear: '산타 아니곰. 모자만 썼곰',
    frog: '루돌프 사슴코는 기록기록!',
    rabbit: '트리를 꾸미다가… 어디까지 했더라?',
    cat: '내가 선물이야. 반품 안 돼',
    penguin: '산타 면접 떨어졌습니다. 수염은 주셨습니다',
  };
  const put = (e, k) => {
    if (!e) return;
    const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
    g.innerHTML = WEAR[k]; (e.localName === 'svg' && e.querySelector('.j') || e).append(g);
    if (e.ownerSVGElement) e.ownerSVGElement.style.overflow = 'visible';
  };
  const kind = document.body.dataset.fun, all = ['frog', 'rabbit', 'bear', 'cat', 'penguin'];
  document.querySelectorAll('.stage .f').forEach(f => { put(f.querySelector('.d'), f.dataset.k); f.dataset.xmas = SAY[f.dataset.k]; });
  all.forEach(k => put(document.getElementById('f-' + k), k));
  document.querySelectorAll('.gang svg').forEach((s, i) => put(s, all[i]));
  put($('.big .face'), kind); put($('.soon .d'), kind); put($('.mind .j'), 'bear'); put($('.pet .j'), 'frog');
  if (late && $('.hint')) $('.hint').textContent = '크리스마스는 지났는데 안 벗겠대요';

  if (matchMedia('(prefers-reduced-motion:reduce)').matches) return;      // 움직임을 끈 휴대폰: 눈은 빼고 옷만
  const c = document.createElement('canvas'), x = c.getContext('2d');
  c.setAttribute('aria-hidden', 'true');
  c.style.cssText = 'position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:8';
  document.body.append(c);
  let w, h, snow = [], last = 0;
  const flake = y => ({ x: Math.random() * w, y, r: 1.6 + Math.random() * 3, v: 22 + Math.random() * 34, p: Math.random() * 7 });
  const size = () => {
    const d = Math.min(devicePixelRatio || 1, 2);
    w = innerWidth; h = innerHeight; c.width = w * d; c.height = h * d; x.setTransform(d, 0, 0, d, 0, 0);
    const n = Math.min(70, Math.round(w / 13));
    while (snow.length < n) snow.push(flake(Math.random() * h));
    snow.length = n;
  };
  const fall = t => {
    const s = Math.min((t - last) / 1000, .1); last = t;
    x.clearRect(0, 0, w, h); x.fillStyle = 'rgba(255,255,255,.92)'; x.strokeStyle = 'rgba(120,150,215,.32)'; x.lineWidth = 1.2;   // 흰 바탕에서도 보이게 옅은 테두리
    snow.forEach((f, i) => {
      f.y += f.v * s; if (f.y > h + 8) f = snow[i] = flake(-8);
      x.beginPath(); x.arc(f.x + Math.sin(t / 1300 + f.p) * 14, f.y, f.r, 0, 7); x.fill(); x.stroke();
    });
    requestAnimationFrame(fall);
  };
  size(); addEventListener('resize', size); requestAnimationFrame(fall);
})();
