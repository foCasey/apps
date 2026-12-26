"""공지사항 글. 한 건 더하기: POSTS 에 한 묶음을 더하고 `python3 tools/build.py`.

- 앱: 노트 · 번역 · 모두   - 종류: 새 기능 · 알려진 문제 · 안내   - 날짜: 2026-12-26 처럼
- 순서는 날짜로 저절로 맞춰짐(최신이 위). 같은 날이면 여기서 위에 적은 글이 위.
- 누구나 보는 페이지다. Casey 가 확인한 것만 올리고, 이름 · 연락처는 적지 않는다.
- 주소 /apps/notice/ 와 ?app=notes · ?app=translator 는 앱에서 바로 열리므로 바꾸지 않는다.
"""
import html as h
from datetime import date

POSTS = [
    # ('노트', '새 기능', '2026-12-26', '제목', '두세 줄로 적은 내용.'),
]

APP = {'노트': 'notes', '번역': 'translator', '모두': 'all'}
KIND = {'새 기능': 'new', '알려진 문제': 'bug', '안내': 'info'}


def posts():
    for n, p in enumerate(POSTS, 1):
        where = f'tools/notice.py 의 {n}번째 글'
        if len(p) != 5:
            raise SystemExit(f'{where}: 앱, 종류, 날짜, 제목, 내용 다섯 가지가 있어야 합니다')
        if p[0] not in APP or p[1] not in KIND:
            raise SystemExit(f'{where}: 앱은 {" · ".join(APP)}, 종류는 {" · ".join(KIND)} 가운데 하나여야 합니다')
        try:
            date.fromisoformat(p[2])
        except ValueError:
            raise SystemExit(f'{where}: 날짜는 2026-12-26 처럼 적어야 합니다')
    return sorted(POSTS, key=lambda p: p[2], reverse=True)


def page(face, gang):
    """face: 동물마다 얼굴 svg 조각. 스크립트가 꺼져 있으면 고르는 단추 없이 전체 글이 보임"""
    svg = lambda k, c='': f'<svg class="{c}" viewBox="-128 -128 256 236" aria-hidden="true">{face[k]}</svg>'
    icon = {'노트': svg('frog'), '번역': svg('bear'), '모두': ''}
    items = ''
    for app, kind, day, title, text in posts():
        y, m, d = day.split('-')
        items += (f'<li data-app="{APP[app]}"><p class="meta"><span class="app">{icon[app]}{app}</span><span class="kind {KIND[kind]}">{kind}</span>'
                  f'<time datetime="{day}">{y}. {int(m)}. {int(d)}.</time></p><h2>{h.escape(title)}</h2><p>{h.escape(text)}</p></li>\n')
    return f'''<header><div><h1>공지사항</h1><p>새 기능과 알려진 문제</p></div><div class="peep">{svg('bear', 'bear')}{svg('frog', 'frog')}</div></header>
<main>
<div class="pick" role="group" aria-label="앱 고르기" hidden><button type="button" data-app="">전체</button><button type="button" data-app="translator">실시간번역</button><button type="button" data-app="notes">실시간노트</button></div>
<ul id="posts">
{items}</ul>
<p id="none"{' hidden' if items else ''}>아직 올라온 공지가 없어요</p>
</main>
<a class="gang" href="../"><span>{gang}</span><b>다른 foC 앱 써 보기</b></a>
<script src="../assets/notice.js"></script>
'''
