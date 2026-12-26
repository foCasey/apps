// 의견 보내기: 앱에서 열었으면(?app=) 앱 이름과 휴대폰 정보(# 뒤)를 채워 설문지로 넘김. 그냥 들어온 사람에게는 버튼만 보임
(() => {
  const go = document.getElementById('go'), d = go.dataset;
  const app = new URLSearchParams(location.search).get('app');
  const name = { notes: d.notes, translator: d.translator }[app];
  if (!name) return;
  let info = '';
  try { info = decodeURIComponent(location.hash.slice(1)).slice(0, 200); } catch (e) {}   // 깨진 글이면 비워 둠
  go.href += '?usp=pp_url&' + d.app + '=' + encodeURIComponent(name) + (info ? '&' + d.info + '=' + encodeURIComponent(info) : '');
  location.replace(go.href);
})();
