"""의견 보내기: 앱에서 열면 그 앱의 구글 설문지로 바로 넘기는 페이지. 설문지는 앱마다 하나(한 사람이 앱마다 한 건씩 쓰게).

- 앱이 여는 주소: /apps/feedback/?app=notes#휴대폰 정보   (앱: FORM 의 이름)
- 휴대폰 정보는 # 뒤에 둔다. # 뒤는 페이지 서버로 가지 않고 설문지 칸에만 적힌다.
- 주소와 ?app= 은 앱에서 바로 열리므로 바꾸지 않는다.
- 새 앱: 설문지의 사본을 만들어 FORM 에 한 줄 더한다(사본은 질문 번호가 같음).
"""
from urllib.parse import quote

FORM = {
    'translator': 'https://docs.google.com/forms/d/e/1FAIpQLSf6-iHUVU7Q8DQ0gFuXsfa1IRh9N0c5PgDzaoPg_861YzH-Ag/viewform',
    'notes': 'https://docs.google.com/forms/d/e/1FAIpQLSfCCl3XjOL-v9DSb5-A_SU9Y5PX7YPi47rvuRmE-3UCXFbtJg/viewform',
}
APP = 'entry.1720886647'    # "어떤 앱인가요?" 선택지 글은 앱 이름(build.py 의 name)과 같아야 골라진다
INFO = 'entry.1139966272'   # "휴대폰과 앱 정보"


def page(face, apps, gang):
    svg = lambda k: f'<svg class="{k}" viewBox="-128 -128 256 236" aria-hidden="true">{face[k]}</svg>'
    keys = '\n'.join(f'<a class="btn" data-app="{k}" href="{url}?usp=pp_url&amp;{APP}={quote(apps[k]["name"])}" style="display:block;background:{apps[k]["main"]}">{apps[k]["name"]} 의견 적기</a>'
                     for k, url in FORM.items())
    return f'''<header><div><h1>의견 보내기</h1><p>불편한 점이나 바라는 점을 들려주세요</p></div><div class="peep">{svg('bear')}{svg('frog')}</div></header>
<main id="forms" data-info="{INFO}">
<p id="none" style="padding:32px 0 10px">어떤 앱인지 고르면 구글 설문지가 열려요.<br>의견은 거기에 적어 주세요.</p>
{keys}
</main>
<a class="gang" href="../"><span>{gang}</span><b>다른 foC 앱 써 보기</b></a>
<script src="../assets/feedback.js"></script>
'''
