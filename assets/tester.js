// 펭귄 면접관. 물음과 대답은 tools/tester.py 에 있음. 대답은 어디에도 저장하거나 보내지 않음
(() => {
  const $ = q => document.querySelector(q), ask = JSON.parse($('#ask-data').textContent), box = $('.ask'), talk = $('.ask .talk'), keys = $('.ask .keys');
  const calm = matchMedia('(prefers-reduced-motion:reduce)').matches;
  const say = t => { talk.textContent = t; talk.classList.remove('bump'); void talk.offsetWidth; talk.classList.add('bump'); };
  const hop = () => calm || $('.ask .j').animate([{ transform: 'none' }, { transform: 'scale(1.1,.86)', offset: .2 }, { transform: 'translateY(-22px) scale(.95,1.08)', offset: .5 }, { transform: 'none' }], { duration: 440, easing: 'ease-in-out' });
  const put = (t, go) => { const b = document.createElement('button'); b.type = 'button'; b.textContent = t; b.onclick = go; keys.append(b); };
  const show = n => {
    say(ask[n][0]); keys.textContent = '';
    ask[n][1].forEach(([t, answer, next]) => put(t, () => {
      say(answer); hop(); keys.textContent = '';
      if (typeof next === 'number') { setTimeout(() => show(next), 1700); return; }
      const link = next === 'pass' && $('.t .btn').cloneNode(true);
      if (link) keys.append(link);
      if (next === 'old') document.querySelectorAll('.old a').forEach(a => keys.append(a.cloneNode(true)));
      put('면접 다시 보기', () => show(0));
    }));
  };
  box.hidden = false; show(0);
})();
