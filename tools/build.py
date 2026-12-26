"""소개 페이지 만들기: `python3 tools/build.py` (저장소 맨 위에서). HTML 은 직접 고치지 않고 여기서 고친다."""
import re
import html as h
from pathlib import Path

import feedback
import fun
import notice
import stage
import tester
from story import NAMES, SOUND, chat_html

ROOT = Path(__file__).resolve().parent.parent / 'apps'   # 페이지는 모두 apps/ 안에 (주소가 /apps/ 라서)
SITE = 'https://focasey.github.io/apps'
CONTACT = 'Google Play 스토어의 개발자 연락처'
# 정식 출시 때 '' 로 바꾸면 검색에 나옴
NOINDEX = '<meta name="robots" content="noindex">'

APPS={
'translator':dict(name='foC 실시간번역',a='bear',bg='#dfe5ff',main='#3f5bdc',deep='#1c2a6e',tint='#eef1ff',
 line='영상 자막과 말소리를<br>바로 우리말로',one='영상 자막과 말소리를 바로 우리말로 번역해요',
 feats=[('자막번역','영상 위 자막에 상자를 맞추면 계속 읽어서 번역해요.','''<div class="tv"><i class="hill"></i><i class="sun"></i><b class="sub">See you tomorrow!</b><b class="win">내일 만나요!</b></div>'''),
  ('음성번역','자막이 없는 영상은 소리를 듣고 번역해요.','''<div class="tv voice"><i class="hill"></i><span class="wave">'''+''.join(f'<i style="height:{h}px"></i>' for h in [10,20,34,22,44,30,16,38,26,12,30,18,8])+'''</span><b class="win">만나서 반가워요.</b></div>'''),
  ('번역렌즈','카메라로 비추면 글자 자리에 번역과 발음이 떠요.','''<div class="tv lens"><span class="sign"><s>出口</s><em>출구<small>데구치</small></em></span></div>''')],
 priv='번역은 휴대폰 안에서 해요',pd='화면과 소리를 휴대폰 밖으로 보내지 않아요. 외부 AI 번역은 직접 고를 때만 써요.',
 miss=('가끔은 잘못 알아들어요','휴대폰 속 작은 AI가 읽고, 듣고, 번역해요. 흐린 자막이나 빠른 말, 시끄러운 소리에서는 잘못 읽거나 틀리게 번역할 수 있어요.','중요한 내용은 꼭 원문을 확인해 주세요.'),
 need='안드로이드 8 이상, 64비트 휴대폰',extra='넷플릭스처럼 캡처를 막는 앱에서는 번역되지 않아요.',pkg='com.foCasey.livetranslator'),
'notes':dict(name='foC 실시간노트',a='frog',bg='#d3f1e9',main='#0c7a6b',deep='#07473f',tint='#e9f8f4',
 cry='<p class="cry">개굴개굴 말고, 기록기록.</p>', line='회의를 녹음하고<br>받아 적고 번역까지',one='회의를 녹음하고 받아 적고 번역까지 해요',
 feats=[('녹음','한 번 누르면 녹음을 시작해요. 녹음은 휴대폰 안에만 저장돼요.','''<div class="tv note"><span class="rec"><i></i>녹음 중 12:04</span><span class="wave">'''+''.join(f'<i style="height:{h}px"></i>' for h in [12,26,40,20,48,34,18,42,28,14,36,22,10])+'''</span></div>'''),
  ('받아 적기','말하는 동안 글로 바뀌어요.','''<div class="tv note"><p>Let\'s move the meeting to Friday.</p><p>Friday works for me.</p><p class="now">I will send the</p></div>'''),
  ('번역','받아 적은 문장 아래에 우리말 번역이 나와요.','''<div class="tv note"><p>Let\'s move the meeting to Friday.<em>회의를 금요일로 옮기죠.</em></p><p>Friday works for me.<em>저는 금요일 괜찮아요.</em></p></div>''')],
 priv='녹음과 글은 휴대폰 안에만 있어요',pd='녹음, 받아 적기, 번역을 모두 휴대폰 안에서 해요. 인터넷은 주로 언어 팩과 AI 모델을 받을 때 써요. 구글 번역 도구가 오류 같은 사용 정보를 보낼 수 있지만, 녹음과 글은 들어가지 않아요.',
 miss=('가끔은 잘못 받아 적어요','휴대폰 속 작은 AI가 듣고, 적고, 번역해요. 소리가 작거나 여러 명이 한꺼번에 말하면 잘못 적거나 틀리게 번역할 수 있어요.','중요한 결정은 꼭 녹음을 다시 듣고 확인해 주세요.'),
 need='안드로이드 13 이상, 64비트 휴대폰',extra='녹음하기 전에 함께 있는 분들께 먼저 알려 주세요.',pkg='com.foCasey.livenotes')}

# 아직 정해지지 않은 앱: 동물만 먼저 보여 줌. 앱이 정해지면 APPS 로 옮김
SOON = {
    'rabbit': dict(name='토끼', bg='#ffe1ea', main='#b8325f', deep='#6d1738', tint='#fff2f6'),
    'cat': dict(name='고양이', bg='#ffecd6', main='#a8520a', deep='#5f2d04', tint='#fff6ec'),
    'penguin': dict(name='펭귄', bg='#e9e2fb', main='#6440b8', deep='#371d73', tint='#f5f1fe'),
}
MLKIT = '번역{}에 쓰는 Google ML Kit이 기기 정보, 앱 정보, 성능과 오류 같은 사용 정보를 Google에 보낼 수 있습니다. {} 들어가지 않습니다.'
# 의견 보내기는 두 앱이 같은 방법(앱마다의 구글 설문지)이라 함께 씀
FEEDBACK = ['구글 설문지로 받습니다. 적은 글과 휴대폰 모델, 안드로이드 버전, 앱 버전이 Google에 저장되고 개발자가 읽습니다. 휴대폰 정보는 보내기 전에 지울 수 있습니다.',
            '한 사람이 한 건씩 보내도록 구글 로그인을 받지만, 이메일은 개발자에게 보이지 않습니다.']
PRIVACY = {
'translator': ('화면, 소리, 카메라 내용을 개발자에게 보내지 않습니다. 회원가입과 광고가 없습니다.', [
 ('화면 · 소리 · 카메라', ['번역 중 캡처한 화면, 영상 소리, 번역렌즈의 카메라 화면과 사용자가 고른 사진은 휴대폰 안에서만 글자로 바꾸고 번역합니다.',
   '이것들과 받아 적은 글자는 저장하거나 밖으로 보내지 않습니다. 단, 아래 2번의 외부 AI를 직접 고르면 글자가 그 회사로 전송됩니다.']),
 ('외부 AI 번역 엔진 (사용자가 고를 때만)', ['"번역 엔진"에서 DeepL, LG K-엑사원, 업스테이지 솔라, ChatGPT, Claude를 고르면, 자막 · 대사 글자(원문)가 그 회사 서버로 전송되어 번역됩니다.',
   '이때 정보 처리는 각 회사의 개인정보처리방침을 따릅니다.', '기본값인 "휴대폰 AI"와 "기본 번역"은 휴대폰 안에서만 동작합니다.']),
 ('휴대폰에 저장하는 정보', ['앱 설정, 용어집, 사용자가 입력한 API 키를 휴대폰 안에만 저장합니다.', 'API 키는 안드로이드 키 저장소로 암호화해 둡니다.', '앱을 지우면 함께 지워집니다.']),
 ('내려받기와 외부 서비스', ['처음 사용할 때 번역 · 음성 인식 모델과 언어 팩을 Hugging Face, Google 서버에서 내려받습니다. 이때 IP 주소 등 통신 정보가 전달될 수 있습니다.',
   MLKIT.format('과 글자 인식', '캡처한 화면과 번역한 글은')]),
 ('의견 보내기 (사용자가 보낼 때만)', FEEDBACK + ['자막, 소리, 번역한 글은 함께 보내지 않습니다.']),
 ('권한과 사용 목적', ['다른 앱 위에 표시: 영상 위에 번역 창을 띄우기 위해', '화면 공유(캡처): 자막 글자를 읽거나 영상 소리를 듣기 위해', '마이크(오디오 녹음): 영상에서 나오는 소리를 듣기 위해 (주변 소리를 녹음하지 않음)',
   '카메라: 번역렌즈에서 외국어 글자를 비춰 읽기 위해 (번역렌즈를 처음 쓸 때만 물어봄)', '사진 선택: 사용자가 고른 사진 한 장의 글자를 읽기 위해 (갤러리 전체에 접근하지 않음)', '알림: 번역 중 상태와 모델 받기 진행을 보여 주기 위해'])]),
'notes': ('녹음과 글을 개발자에게 보내지 않습니다. 회원가입과 광고가 없습니다.', [
 ('녹음과 글', ['마이크로 녹음한 소리를 휴대폰 안에서 글로 바꾸고 번역합니다.', '녹음, 받아 적은 글, 번역은 휴대폰 안의 앱 저장 공간에만 저장합니다.', '다른 사람의 말을 녹음할 때는 먼저 알리고 동의를 받아 주세요.']),
 ('참석자 나누기', ['말한 사람을 나누려고 녹음에서 목소리 특징을 계산합니다. 휴대폰 안에서만 하고, 목소리 특징은 저장하지 않습니다.',
   '어느 문장을 어느 참석자가 언제 말했는지와 사용자가 붙인 이름을 회의와 함께 휴대폰에 저장합니다. 회의를 삭제하면 함께 지워집니다.']),
 ('휴대폰에 저장하는 정보', ['앱 설정과 자주 쓰는 말을 휴대폰 안에만 저장합니다.',
   '사용자가 붙인 회의 제목을 회의와 함께 휴대폰 안에만 저장합니다. 회의를 삭제하면 함께 지워집니다.',
   '회의마다 녹음 상태를 살피는 기록(휴대폰 모델, 배터리, 온도, 소리 세기, 받아 적기와 번역 상태)을 함께 저장합니다. 개발자에게 보내지 않습니다.',
   '앱에서 회의를 삭제하면 녹음과 글, 이 기록이 함께 지워집니다. 앱을 지우면 모두 지워집니다.', '"다운로드 폴더로 저장"한 파일은 앱을 지워도 남으니 직접 지워야 합니다.']),
 ('내려받기와 외부 서비스', ['번역 모델과 언어 팩을 Hugging Face, Google 서버에서 받습니다. 이때 IP 주소 등 통신 정보가 전달될 수 있습니다.', MLKIT.format('', '녹음과 번역한 글은')]),
 ('의견 보내기 (사용자가 보낼 때만)', FEEDBACK + ['녹음, 받아 적은 글, 번역은 함께 보내지 않습니다.']),
 ('권한과 사용 목적', ['마이크: 녹음하고 받아 적기 위해', '알림: 녹음 상태와 내려받기 진행을 보여 주기 위해'])])}
PRIVACY_DATE = {'translator': '2026년 12월 26일', 'notes': '2026년 12월 26일'}   # 시행일. 그 앱의 방침을 고친 날


# 첫 페이지를 휴대폰 홈 화면에 추가할 때 쓰는 아이콘 (모서리는 휴대폰이 둥글림)
TOUCH = '\n<link rel="apple-touch-icon" href="assets/foc-touch-180.png">'


STORY = '\n<link rel="stylesheet" href="assets/story.css">'


def head(title, desc, url, up, og, colors='', icon='bear'):
    """[up] = 이 페이지에서 맨 위 폴더로 가는 상대 경로. 미리보기 그림 주소는 절대 주소여야 카카오톡이 읽음"""
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{NOINDEX}
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}/{url}">
<meta property="og:image" content="{SITE}/assets/og-{og}.png">
<meta property="og:image:width" content="1600">
<meta property="og:image:height" content="800">
<link rel="icon" href="{up}assets/{icon}-192.png">{TOUCH if icon == 'foc' else ''}
<link rel="stylesheet" href="{up}assets/font/pretendard.css">
<link rel="stylesheet" href="{up}assets/page.css">{STORY if icon == 'foc' else ''}
<style>:root{{{colors}}}</style>
</head>
<body>
'''


def art(animal):
    """아이콘에서 배경 네모와 오른쪽 위 foC 글자를 빼고 동물만"""
    svg = (ROOT / f'assets/{animal}.svg').read_text().replace(' width="1024" height="1024"', '')
    svg = re.sub(r'<path d="M0 0 H400 V400 H0 Z"[^>]*/>', '', svg, count=1)
    return svg[:svg.index('<g transform="translate(334 34)')] + '</svg>'


FACE = re.compile(r'<g transform="translate\(200 [\d.]+\) scale\([\d.]+\)">')


def dance(svg):
    """맨 앞 동물만 춤추게 감쌈 (움직임은 page.css 의 .d)"""
    i = FACE.search(svg).end()
    return svg[:i] + '<g class="d r">' + svg[i:].replace('</svg>', '</g></svg>')


def faces():
    """동물마다 얼굴만"""
    out = {}
    for k in SOUND:
        svg = art(k)
        body = svg[FACE.search(svg).end():].replace('</svg>', '')
        out[k] = body[:body.rindex('</g>')]
    return out


def family(face):
    """첫 페이지의 춤추는 다섯 친구 (누르면 소리를 냄). (동물, x, y, 크기, 기울이는 쪽), 뒤에 있는 친구부터"""
    out = ''
    for k, x, y, size, side in [('rabbit', 256, 128, .7, 'r'), ('cat', 544, 128, .7, 'l'), ('frog', 108, 176, .78, 'l'),
                                ('penguin', 692, 176, .78, 'r'), ('bear', 400, 172, .84, 'l')]:
        out += (f'<g class="f" role="button" tabindex="0" aria-label="{NAMES[k]} 소리 듣기" data-k="{k}" data-s="{SOUND[k]}" data-x="{x}" '
                f'transform="translate({x} {y}) scale({size})"><g class="j"><g class="d {side}">{face[k]}</g></g></g>')
    return f'<div class="stage"><svg viewBox="0 0 800 262" role="group" aria-label="춤추는 foC 다섯 친구">{out}</svg></div>'


FACES = faces()
FUN_CSS = '<link rel="stylesheet" href="../assets/fun.css">\n</head>'


def big(k):
    """앱 페이지의 큰 얼굴: 누르면 반응함"""
    svg = fun.bear_parts(art(k)) if k == 'bear' else art(k)
    return dance(svg).replace('<g class="d r">', '<g class="face">')


def home(path, text):
    """첫 페이지가 아닌 모든 페이지의 오른쪽 위에 첫 페이지로 가는 다섯 친구"""
    up = '../' * path.count('/')
    white = ' white' if 'class="doc"' in text or 'class="got"' in text else ''
    link = f'<nav class="back{white}"><a href="{up}"><span>{gang}</span><b>우리 집으로</b></a></nav>\n'
    return re.sub(r'(<body[^>]*>\n)', lambda m: m[1] + link, text, count=1)


def write(path, text):
    if path not in ('index.html', '../index.html'):
        text = home(path, text)
    f = ROOT / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text + '</body>\n</html>\n', encoding='utf-8')


gang = ''.join(f'<svg viewBox="-128 -128 256 236" aria-hidden="true">{FACES[x]}</svg>' for x in ('frog', 'rabbit', 'bear', 'cat', 'penguin'))
for k, d in APPS.items():
    colors = f"--bg:{d['bg']};--main:{d['main']};--deep:{d['deep']};--tint:{d['tint']}"
    feats = '\n'.join(f'<article>{p}<h3>{t}</h3><p>{x}</p></article>' for t, x, p in d['feats'])
    write(f'{k}/index.html', head(d['name'], d['one'], f'{k}/', '../', k, colors, d['a']).replace('</head>', STORY.strip().replace('assets/', '../assets/') + '\n' + FUN_CSS).replace('<body>', f'<body data-fun="{d["a"]}">') + f'''<header><div class="t">{stage.tag(k)}<p class="n">{d['name']}</p>{d.get('cry', '')}<h1>{d['line']}</h1>{stage.top(k, d)}</div><div class="art big" aria-hidden="true"><p class="pop talk-big" hidden></p>{big(d['a'])}</div></header>
<main>
<section class="f">
{feats}
</section>
<section class="p"><h2>{d['priv']}</h2><p>{d['pd']}</p></section>
<section class="miss"><svg viewBox="-128 -128 256 236" aria-hidden="true">{FACES[d['a']]}</svg><div><h2>{d['miss'][0]}</h2><p>{d['miss'][1]}</p><p><b>{d['miss'][2]}</b></p></div></section>
{stage.install(k, d)}
{getattr(fun, d['a'])(FACES[d['a']])}</main>
<a class="gang" href="../#talk"><span>{gang}</span><b>얘네 단톡방 구경하기</b></a>
<footer><a href="privacy/">개인정보처리방침</a><span>문의: {CONTACT}</span><span>foCasey</span></footer>
{fun.data(fun.FROG if d['a'] == 'frog' else {'peek': fun.BEAR_PEEK})}''')
    intro, parts = PRIVACY[k]
    parts = parts + [('어린이', ['앱은 어린이의 정보를 따로 수집하지 않습니다.']),
                     ('변경과 문의', ['이 방침이 바뀌면 이 페이지와 앱 업데이트로 알립니다.', f'문의: {CONTACT}'])]
    body = '\n'.join(f'<h2>{i}. {t}</h2>\n<ul>' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>' for i, (t, xs) in enumerate(parts, 1))
    title = f"{d['name']} 개인정보처리방침"
    write(f'{k}/privacy/index.html', head(title, d['priv'], f'{k}/privacy/', '../../', k, colors, d['a']) + f'''<main class="doc"><a href="../">{d['name']}</a>
<h1>개인정보처리방침</h1><p>시행일: {PRIVACY_DATE[k]}</p>
<p>{d['name']}(이하 "앱")은 {intro}</p>
{body}
</main>
''')

# 친구에게 보내는 속마음: 말마다 주소와 미리보기 그림이 하나씩 (그림은 assets/og-mind-번호.png)
d = APPS['translator']
for n, (q, t) in enumerate(fun.BEAR, 1):
    colors = f"--bg:{d['bg']};--main:{d['main']};--deep:{d['deep']};--tint:{d['tint']}"
    page = head(f'“{q}”', f'곰의 속마음 번역: {t}', f'mind/{n}/', '../../', f'mind-{n}', colors, 'bear')
    page = page.replace('</head>', FUN_CSS.replace('../', '../../')).replace('<body>', '<body class="got" data-fun="bear">')
    write(f'mind/{n}/index.html', page + f'''<main>
{fun.bear(FACES['bear'], '../../', n)}<a class="real" href="../../translator/">곰의 진짜 일은 영상 번역이에요<b>foC 실시간번역 구경하기</b></a>
</main>
<a class="gang" href="../../#talk"><span>{gang}</span><b>얘네 단톡방 구경하기</b></a>
{fun.data({}, '../../')}''')

for k, d in SOON.items():
    colors = f"--bg:{d['bg']};--main:{d['main']};--deep:{d['deep']};--tint:{d['tint']}"
    x = fun.SOON_FUN[k]
    story = STORY.strip().replace('assets/', '../assets/') + '\n' + FUN_CSS
    page = head(f"foC {d['name']} · 앱 구상 중…", '어떤 앱이 될지 생각하고 있어요', f'{k}/', '../', k, colors, k)
    page = page.replace('</head>', story).replace('<body>', f'<body class="soon" data-fun="{k}">')
    drawing = dance(fun.cat_parts(art(k)) if k == 'cat' else art(k)).replace('<g class="d r">', '<g class="j"><g class="d r">').replace('</g></svg>', '</g></g></svg>')
    write(f'{k}/index.html', page + f'''<header><div class="t"><span class="tag">앱 구상 중…</span><h1>{x['h1']}</h1><p class="say">{x['say']}</p>{x['keys']}<a class="more" href="../">다른 foC 앱 보기</a></div><div class="art">{fun.bubble(x['first'])}{drawing}</div></header>
{fun.data(x['data'])}''')

# 테스터 신청: 열고 닫기는 tools/stage.py, 글은 tools/tester.py 에 있음
d = SOON['penguin']
colors = f"--bg:{d['bg']};--main:{d['main']};--deep:{d['deep']};--tint:{d['tint']}"
css = FUN_CSS.replace('\n</head>', '\n<link rel="stylesheet" href="../assets/tester.css">\n</head>')
write('tester/index.html', head('foC 앱 테스터 모집', 'foC 앱을 먼저 써 볼 분을 찾아요', 'tester/', '../', 'penguin', colors, 'penguin').replace('</head>', css)
      + tester.page(FACES['penguin'], dance(art('penguin')), APPS, gang))

# 공지사항: 글은 tools/notice.py 에 있음. 주소는 앱에서 바로 열리므로 바꾸지 않는다
write('notice/index.html', head('foC 공지사항', '새 기능과 알려진 문제를 알려 드려요', 'notice/', '../', 'family', icon='foc').replace('href="assets/', 'href="../assets/')
      .replace('story.css', 'notice.css').replace('<style>:root{}</style>\n', '') + notice.page(FACES, gang))

# 의견 보내기: 설문지 주소는 tools/feedback.py 에 있음. 주소는 앱에서 바로 열리므로 바꾸지 않는다
write('feedback/index.html', head('foC 앱 의견 보내기', '불편한 점이나 바라는 점을 들려주세요', 'feedback/', '../', 'family', '--main:#3f5bdc', icon='foc').replace('href="assets/', 'href="../assets/')
      .replace('story.css', 'notice.css') + feedback.page(FACES, APPS, gang))

links = '\n'.join(f'<a href="{k}/" style="background:{d["bg"]}"><img src="assets/{d["a"]}-192.png" alt=""><span><b>{d["name"]}</b>{d["one"]}</span></a>' for k, d in APPS.items())
soon = '\n'.join(f'<a href="{k}/" style="background:{d["bg"]};--c:{d["deep"]}"><img src="assets/{k}-192.png" alt=""><b>{d["name"]}</b></a>' for k, d in SOON.items())
write('index.html', head('foC 패밀리', '번역도 기록도 휴대폰 안에서 해요', '', '', 'family', icon='foc') + f'<div class="fam"><h1>foC 패밀리</h1><p>휴대폰 속 작은 친구들</p><p class="hint">한번 눌러 보세요</p>{family(FACES)}</div>\n<main class="home">\n{links}\n<nav class="board" aria-labelledby="news"><h2 id="news">소식</h2>\n<a href="notice/"><b>공지사항</b><span>새 기능과 알려진 문제</span></a>\n{stage.ROW}</nav>\n{chat_html(FACES)}<h2>앱 구상 중…</h2>\n<div class="trio">\n{soon}\n</div>\n</main>\n<script src="assets/xmas.js"></script>\n<script src="assets/story.js"></script>\n')

# 첫 주소(focasey.github.io)로 온 사람을 apps/ 로 보냄. 미리보기는 앱 소개 첫 페이지와 같음
write('../index.html', f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>foC 패밀리</title>
<meta name="description" content="번역도 기록도 휴대폰 안에서 해요">
{NOINDEX}
<meta http-equiv="refresh" content="0;url=apps/">
<meta property="og:type" content="website">
<meta property="og:title" content="foC 패밀리">
<meta property="og:description" content="번역도 기록도 휴대폰 안에서 해요">
<meta property="og:url" content="{SITE}/">
<meta property="og:image" content="{SITE}/assets/og-family.png">
<meta property="og:image:width" content="1600">
<meta property="og:image:height" content="800">
<link rel="icon" href="apps/assets/foc-192.png">
</head>
<body>
<p><a href="apps/">foC 앱 보러 가기</a></p>
''')
