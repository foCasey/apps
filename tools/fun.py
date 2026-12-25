"""페이지마다 하나씩 있는 장난. 말을 바꾸려면 이 파일만 고친다 (움직임은 assets/fun.js)."""
import json

BEAR = [('거의 다 왔어', '이제 씻으려고'), ('언제 밥 한번 먹자', '안녕히 가세요'), ('편하게 말해 봐', '말하지 마'),
        ('네, 이해했습니다', '처음부터 다시요'), ('별일 아니야', '큰일 났어'), ('금방 끝나', '오늘은 안 끝나')]
BEAR_PEEK = ['뭐라곰?', '왜 자꾸 눌러', '…봤어?', '못 본 걸로 해 줘']   # 세 번째에 선글라스가 내려감
FROG = {
    'hello': '손님 오심', 'fast': '빠르게 내리심. 안 읽으신 듯', 'back': '다시 올라오심. 역시', 'look': '참여 버튼을 보기만 하심',
    'join': '드디어 누르심! 기록기록!', 'still': '가만히 계심. 저도 가만히 있음', 'away': '잠깐 나갔다 오심. 어디 다녀오셨는지는 안 물음',
    'read': '이 기록을 읽고 계심. 조금 민망함', 'touch': ['저를 누르심', '또 누르심', '기록기록', '기록기록기록기록', '팔이 아픔. 저 말고 손님이'],
}
RABBIT = {
    'ideas': ['냉장고를 열면 왜 열었는지 알려 주는 앱!', '장바구니에 담으면 "그거 집에 있잖아" 하는 앱!', '다이어트는 내일부터! 그 내일이 며칠째인지 세어 주는 앱!',
              '잃어버린 휴대폰을 그 휴대폰으로 찾는 앱!', '제가 방금 무슨 말을 했는지 알려 주는 앱!'],
    'middle': '그러니까 이게 뭐냐면…', 'forgot': ['뭐였지?', '나 왜 신났었지?', '근데 누구세요?', '이번엔 진짜야! …뭐가?'],
}
CAT = {'taps': ['왜옹', '일하는 중이야', '눈 감고 하는 일이야'], 'back': ['(등으로 대답함)', '(꼬리도 없음)'], 'sleep': '음냐… 회의 중…', 'idle': '아무것도 안 하고 계시네요. 잘하시는데요?'}
PENGUIN = {
    'hello': '안녕하십니까! 펭귄입니다!',
    'qa': [('단점이 뭔가요?', '새인데 못 납니다'), ('지각한 적은요?', '없습니다. 출근한 적이 없어서요'), ('복장이 단정하네요', '벗을 수가 없습니다'),
           ('특기는요?', '미끄러지기입니다. 면접에서도 자주 합니다')],
    'end': '두근두근… 내일 또 오겠습니다!',
}


def bear_parts(svg):
    """곰만: 선글라스를 따로 묶고, 그 아래에 밤새운 눈을 그려 둠"""
    i = svg.index('<path d="M-70 -34')
    j = svg.index('/>', i) + 2
    eyes = ''.join(f'<g transform="translate({x} -14)"><ellipse cy="7" rx="28" ry="23" fill="#3448b8"/><circle r="20" fill="#fff"/>'
                   '<path d="M-17 4 l7 -2 M-15 10 l6 -5 M17 4 l-7 -2 M15 10 l-6 -5" stroke="#e2606a" stroke-width="2" fill="none"/><circle cy="5" r="8" fill="#2b2233"/>'
                   '<path d="M-22 1 A22 22 0 0 1 22 1 Z" fill="#4f6bed"/><path d="M-22 1 H22" stroke="#2b2233" stroke-width="5" stroke-linecap="round"/></g>' for x in (-38, 38))
    return svg[:i] + f'<g class="tired">{eyes}</g>' + svg[j:].replace('</svg>', '') .replace('</g>', f'<g class="shade">{svg[i:j]}</g></g>', 1) + '</svg>'


def data(x, up='../'):
    return f'<script type="application/json" id="fun-data">{json.dumps(x, ensure_ascii=False)}</script>\n<script src="{up}assets/xmas.js"></script>\n<script src="{up}assets/fun.js"></script>\n'


def bear(face, up='../', got=None):
    """got: 친구가 보낸 말의 번호 (mind/번호/ 페이지). 번호가 곧 주소라서 BEAR 의 순서를 바꾸지 말고 뒤에만 더한다"""
    keys = ''.join(f'<button type="button" data-t="{t}" data-n="{n}"{" class=on" if n == got else ""}>“{q}”</button>' for n, (q, t) in enumerate(BEAR, 1))
    if got:
        top, talk = f'<h2>“{BEAR[got - 1][0]}”</h2><p>친구가 보낸 말이에요. 곰이 번역했어요.</p>', BEAR[got - 1][1]
    else:
        top, talk = '<h2>곰의 속마음 번역기</h2><p>말을 누르면 곰이 속마음까지 번역해요.</p>', '뭐라곰?'
    return f'''<section class="fun mind" data-up="{up}">{top}
<div class="say-row"><svg viewBox="-128 -128 256 236" aria-hidden="true"><g class="j">{face}</g></svg><p class="talk" role="status">{talk}</p></div>
<button type="button" id="send" hidden>친구에게 보내기</button><p id="sent" role="status"></p>
{'<h3>나도 하나 보내기</h3>' if got else ''}<div class="keys">{keys}</div><small>이 기능은 앱에 없습니다. 곰이 말렸습니다.</small></section>
'''


def frog(face):
    return f'''<section class="fun log"><h2>방금까지의 기록</h2><p>개구리가 옆에서 다 적고 있었어요.</p>
<div class="paper"><button type="button" class="pet" aria-label="개구리 누르기"><svg viewBox="-128 -128 256 236" aria-hidden="true"><g class="j">{face}</g></svg></button><ol id="log"><li>자바스크립트가 꺼져 있어 못 적음. 분함</li></ol></div>
<small>이 기록은 이 화면에만 나와요. 저장하거나 보내지 않아요.</small></section>
<div id="note" aria-hidden="true" hidden><svg viewBox="-128 -128 256 236">{face}</svg><span></span></div>
'''


def bubble(first):
    return f'<p class="pop talk" role="status">{first}</p>'


RABBIT_KEYS = '<div class="keys"><button type="button" id="go">새 앱 발표 듣기</button></div>'
CAT_KEYS = '<div class="keys"><button type="button" id="go">고양이 깨우기</button></div>'
PENGUIN_KEYS = ('<div class="keys ask">' + ''.join(f'<button type="button" data-t="{a}">{q}</button>' for q, a in PENGUIN['qa'])
                + '</div><div class="keys end" hidden><button type="button">합격</button><button type="button">불합격</button></div>')
SOON_FUN = {
    'rabbit': dict(h1='아이디어는<br>백 개나 있어요', say='기억나는 게 없을 뿐이에요.', keys=RABBIT_KEYS, first='이번엔 진짜야!', data=RABBIT),
    'cat': dict(h1='아무것도 안 하는<br>페이지예요', say='가만히 계시면 제대로 보시는 거예요.', keys=CAT_KEYS, first='왜옹', data=CAT),
    'penguin': dict(h1='면접을<br>봐 주세요', say='어떤 앱이 될지 모르지만 준비는 됐대요.', keys=PENGUIN_KEYS, first=PENGUIN['hello'], data=PENGUIN),
}


def cat_parts(svg):
    """고양이만: 눈과 입을 따로 묶어 뒤돌기와 잠자기를 할 수 있게"""
    i = svg.index('<path d="M-52 -8')
    j = svg.index('<path d="M-13 14', i)
    k = svg.index('</g>', j)
    nap = '<g class="nap" fill="none" stroke="#2b2233" stroke-width="8" stroke-linecap="round"><path d="M-54 -8 Q-38 8 -22 -8 M22 -8 Q38 8 54 -8"/></g>'
    return svg[:i] + '<g class="eyes">' + svg[i:j] + '</g>' + nap + '<g class="mouth">' + svg[j:k] + '</g>' + svg[k:]
