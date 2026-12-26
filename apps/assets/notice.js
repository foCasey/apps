// 공지사항: 앱을 고르면 그 앱의 글과 "모두" 글만 보여 줌. 처음 고른 앱은 주소의 ?app= 을 따름
(() => {
  const pick = document.querySelector('.pick'), keys = [...pick.children], posts = [...document.querySelectorAll('#posts li')];
  const show = app => {
    document.body.dataset.app = app;
    keys.forEach(b => b.setAttribute('aria-pressed', b.dataset.app === app));
    posts.forEach(p => { p.hidden = !!app && p.dataset.app !== app && p.dataset.app !== 'all'; });
    document.getElementById('none').hidden = posts.some(p => !p.hidden);
  };
  const want = new URLSearchParams(location.search).get('app') || '';
  show(keys.some(b => b.dataset.app === want) ? want : '');          // 모르는 앱 이름이면 전체
  pick.hidden = false;
  keys.forEach(b => b.addEventListener('click', () => {
    show(b.dataset.app);
    history.replaceState(null, '', b.dataset.app ? '?app=' + b.dataset.app : location.pathname);   // 새로 고쳐도 고른 앱 그대로
  }));
})();
