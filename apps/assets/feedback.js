// 의견 보내기: 앱에서 열었으면(?app=) 휴대폰 정보(# 뒤)를 채워 그 앱의 설문지로 넘김. 그냥 들어온 사람에게는 버튼만 보임
(() => {
  const app = new URLSearchParams(location.search).get('app'), forms = document.getElementById('forms');
  const go = [...forms.querySelectorAll('[data-app]')].find(a => a.dataset.app === app);
  if (!go) return;
  let info = '';
  try { info = decodeURIComponent(location.hash.slice(1)).slice(0, 200); } catch (e) {}   // 깨진 글이면 비워 둠
  if (info) go.href += '&' + forms.dataset.info + '=' + encodeURIComponent(info);
  location.replace(go.href);
})();
