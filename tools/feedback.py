"""의견 보내기: 앱에서 열면 구글 설문지로 바로 넘기는 페이지. 설문지를 바꾸면 FORM 과 질문 번호만 고친다.

- 앱이 여는 주소: /apps/feedback/?app=notes#휴대폰 정보   (앱: notes · translator)
- 휴대폰 정보는 # 뒤에 둔다. # 뒤는 페이지 서버로 가지 않고 설문지 칸에만 적힌다.
- 주소와 ?app= 은 앱에서 바로 열리므로 바꾸지 않는다.
"""
FORM = 'https://docs.google.com/forms/d/e/1FAIpQLSf6-iHUVU7Q8DQ0gFuXsfa1IRh9N0c5PgDzaoPg_861YzH-Ag/viewform'
APP = 'entry.1720886647'    # "어떤 앱인가요?" 선택지 글은 앱 이름(build.py 의 name)과 같아야 골라진다
INFO = 'entry.1139966272'   # "휴대폰과 앱 정보"


def page(face, apps, gang):
    svg = lambda k: f'<svg class="{k}" viewBox="-128 -128 256 236" aria-hidden="true">{face[k]}</svg>'
    names = ' '.join(f'data-{k}="{d["name"]}"' for k, d in apps.items())
    return f'''<header><div><h1>의견 보내기</h1><p>불편한 점이나 바라는 점을 들려주세요</p></div><div class="peep">{svg('bear')}{svg('frog')}</div></header>
<main>
<p id="none">아래 버튼을 누르면 구글 설문지가 열려요.<br>의견은 거기에 적어 주세요.</p>
<a class="btn" id="go" href="{FORM}" data-app="{APP}" data-info="{INFO}" {names}>의견 적으러 가기</a>
</main>
<a class="gang" href="../"><span>{gang}</span><b>다른 foC 앱 써 보기</b></a>
<script src="../assets/feedback.js"></script>
'''
