// 페이지마다 하나씩 있는 장난. 말은 tools/fun.py 에 있음
(() => {
  const $ = (q, e = document) => e.querySelector(q), $$ = q => [...document.querySelectorAll(q)];
  const calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
  const data = JSON.parse($('#fun-data').textContent), kind = $('#fun-data').parentElement.dataset.fun;
  const talk = $('.talk');
  let timers = [];
  const later = (f, ms) => timers.push(setTimeout(f, ms)), stop = () => { timers.forEach(clearTimeout); timers = []; };
  const place = () => {                                     // 말풍선을 머리 바로 위에. 춤출 때 올라오는 만큼 더 띄움
    const art = $('.soon .art'), d = $('.d', art);
    d.style.animation = 'none';
    const head = d.getBoundingClientRect(), box = art.getBoundingClientRect();
    d.style.animation = '';
    $('.pop', art).style.top = head.top - box.top - 12 - head.height * .1 + 'px';
  };
  const say = (t, wait) => { talk.textContent = t; talk.classList.toggle('wait', !!wait); talk.classList.remove('bump'); void talk.offsetWidth; talk.classList.add('bump'); };
  const hop = (e, h = 30) => { if (e && !calm) e.animate([{ transform: 'none' }, { transform: 'scale(1.1,.86)', offset: .2 }, { transform: `translateY(-${h}px) scale(.95,1.08)`, offset: .5 }, { transform: 'scale(1.08,.9)', offset: .82 }, { transform: 'none' }], { duration: 440, easing: 'ease-in-out' }); };
  const animal = $('.soon .j');

  const run = {
    bear() {
      const j = $('.mind .j'), send = $('#send'), sent = $('#sent');
      let n = $('.mind .keys .on')?.dataset.n;
      send.hidden = !n;
      send.onclick = async () => {                           // 휴대폰의 공유 창을 엶. 없으면 주소를 복사
        const url = new URL(`${$('.mind').dataset.up}mind/${n}/`, location.href).href;
        if (navigator.share) { try { await navigator.share({ url }); return; } catch (e) { if (e.name === 'AbortError') return; } }
        try { await navigator.clipboard.writeText(url); sent.textContent = '주소를 복사했어요. 카카오톡에 붙여 넣으세요.'; }
        catch { sent.textContent = url; }
      };
      $$('.mind .keys button').forEach(b => b.onclick = () => {
        stop(); $$('.mind .keys .on').forEach(x => x.classList.remove('on')); b.classList.add('on');
        say('번역하는 중…', true); send.hidden = true; sent.textContent = '';
        later(() => { say(b.dataset.t); hop(j); n = b.dataset.n; send.hidden = false; }, 650);
      });
    },

    frog() {
      const log = $('#log'), note = $('#note'), once = new Set();
      let seen = false, hide, idle, pets = 0, y = scrollY, top = 0;
      log.textContent = '';
      const write = t => {
        const li = document.createElement('li'), c = document.createElement('time'), d = new Date();
        c.textContent = [d.getHours(), d.getMinutes()].map(n => String(n).padStart(2, '0')).join(':');
        li.append(c, t); log.append(li); log.scrollTop = log.scrollHeight;
        if (seen) return;
        $('span', note).textContent = '[기록] ' + t; note.hidden = true; void note.offsetWidth; note.hidden = false;
        clearTimeout(hide); hide = setTimeout(() => note.hidden = true, 2800);
      };
      const first = k => { if (!once.has(k)) { once.add(k); write(data[k]); } };
      const rest = () => { clearTimeout(idle); idle = setTimeout(() => first('still'), 15000); };
      setTimeout(() => first('hello'), 900); rest();
      let at = Date.now(), from = y;
      addEventListener('scroll', () => {
        rest(); top = Math.max(top, scrollY);
        if (Date.now() - at > 700) { at = Date.now(); from = scrollY; }
        if (scrollY - from > innerHeight * 1.1) first('fast');
        if (once.has('fast') && top - scrollY > innerHeight * .7) first('back');
      }, { passive: true });
      const join = $('#join a.btn');
      if (join) {
        let look;
        new IntersectionObserver(e => { clearTimeout(look); if (e[0].isIntersecting) look = setTimeout(() => once.has('join') || first('look'), 6000); }, { threshold: 1 }).observe(join);
        join.addEventListener('click', () => first('join'));
      }
      new IntersectionObserver(e => { seen = e[0].isIntersecting; if (seen) { note.hidden = true; first('read'); } }, { threshold: .4 }).observe($('.paper'));
      document.addEventListener('visibilitychange', () => { if (!document.hidden) first('away'); });
      $('.pet').onclick = () => { hop($('.pet .j')); write(data.touch[Math.min(pets++, data.touch.length - 1)]); if (pets >= data.touch.length) pets = 2; };
    },

    rabbit() {
      let n = 0;
      const go = $('#go'), show = () => {
        stop(); say(data.ideas[n % data.ideas.length]); hop(animal, 34); go.textContent = '계속 듣는 중';
        later(() => say(data.middle), 2600);
        later(() => say('…', true), 4200);
        later(() => { say(data.forgot[n++ % data.forgot.length]); go.textContent = '다시 발표해 주세요'; }, 5400);
      };
      go.onclick = $('.soon .d').onclick = show;
    },

    cat() {
      const body = document.body, go = $('#go'), pop = $('.pop'), art = $('.soon .art');
      let n = 0, b = 0;
      const turn = on => { if (!calm) { animal.classList.remove('turn'); void animal.getBoundingClientRect(); animal.classList.add('turn'); } setTimeout(() => body.classList.toggle('turned', on), calm ? 0 : 150); };
      const nap = () => { stop(); later(() => { body.classList.add('asleep'); say(data.sleep); go.textContent = '고양이 깨우기'; later(() => say(data.idle), 9000); }, 6000); };
      const poke = () => {
        if (body.classList.contains('turned')) { say(data.back[b++ % data.back.length]); stop(); later(front, 5000); return; }
        if (body.classList.contains('asleep')) { body.classList.remove('asleep'); n = 0; }
        if (n < data.taps.length) { say(data.taps[n++]); go.textContent = '또 불러 보기'; nap(); return; }
        turn(true); say(data.back[0]); b = 1; go.textContent = '앞모습 부탁하기'; stop(); later(front, 6000);
      };
      const front = () => { turn(false); n = 0; say(data.taps[0]); go.textContent = '또 불러 보기'; nap(); };
      go.onclick = $('.soon .d').onclick = poke; go.textContent = '불러 보기'; nap();
    },

    penguin() {
      const ask = $('.ask'), end = $('.end'), qs = [...ask.children], done = new Set();
      const again = () => { done.clear(); qs.forEach(q => q.hidden = false); end.hidden = true; ask.hidden = false; say(data.hello); };
      qs.forEach(q => q.onclick = () => {
        stop(); done.add(q); q.hidden = true; say('…', true);
        later(() => { say(q.dataset.t); hop(animal, 16); if (done.size > 2) end.hidden = false; }, 700);
      });
      [...end.children].forEach(b => b.onclick = () => { stop(); say('두근두근…', true); end.hidden = true; ask.hidden = true; later(() => { say(data.end); hop(animal, 40); }, 1500); later(again, 6500); });
      $('.soon .d').onclick = () => { say('두근두근'); hop(animal, 16); };
    },
  };
  run[kind]();

  const face = $('.big .face');                              // 앱 페이지의 큰 얼굴
  if (face) {
    const pop = $('.talk-big'), art = $('.art.big');
    let n = 0, hide, back;
    const pipe = t => {
      pop.hidden = false; pop.textContent = t; pop.classList.toggle('long', t.length > 14);
      pop.style.top = Math.max(face.getBoundingClientRect().top - art.getBoundingClientRect().top - 12, pop.offsetHeight - 6) + 'px';
      pop.style.animation = 'none'; void pop.offsetWidth; pop.style.animation = '';
      clearTimeout(hide); hide = setTimeout(() => { pop.hidden = true; if (kind === 'frog') n = 0; }, 2000);
    };
    const poke = () => {
      if (kind === 'frog') { n = Math.min(n + 1, 4); pipe('기록기록' + ' 기록기록'.repeat(n - 1) + '!'); hop(face, 14); return; }
      if (face.classList.contains('peek')) return;
      if (n < 2) { pipe(data.peek[n++]); hop(face, 14); return; }
      n = 0; face.classList.add('peek'); pipe(data.peek[2]); clearTimeout(back);
      back = setTimeout(() => { face.classList.remove('peek'); pipe(data.peek[3]); }, 2300);
    };
    face.addEventListener('click', poke);
    if (!calm) setTimeout(() => { if (!n && scrollY < 100) { hop(face, 14); pipe(kind === 'frog' ? '기록기록!' : data.peek[0]); } }, 1800);   // 누를 수 있다고 한 번 알려 줌
  }
  if (animal) { place(); addEventListener('resize', place); document.fonts?.ready.then(place); }
})();
