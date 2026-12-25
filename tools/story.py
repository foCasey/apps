"""foC 패밀리 이야기: 누르면 내는 소리와 단톡방. 대화를 바꾸려면 여기만 고친다."""
NAMES = {'frog': '개구리', 'rabbit': '토끼', 'bear': '곰', 'cat': '고양이', 'penguin': '펭귄'}
SOUND = {'frog': '기록', 'rabbit': '깜빡깜빡', 'bear': '뭐라곰?', 'cat': '왜옹', 'penguin': '두근두근'}
CHAT = [
    ('bear', 'What are you doing?'),
    ('frog', '기록기록'),
    ('bear', '뭐라곰?'),
    ('frog', '기록기록'),
    ('rabbit', '얘 개구리 맞아? 개굴개굴 해 봐'),
    ('frog', '기록기록'),
    ('rabbit', '개굴'),
    ('frog', '기록'),
    ('rabbit', '개굴!'),
    ('frog', '[기록] 21:14 토끼가 개구리 소리를 냄'),
    ('cat', '왜옹'),
    ('rabbit', '아무도 너 안 불렀어'),
    ('penguin', '두근두근'),
    ('rabbit', '넌 또 왜'),
    ('penguin', '혹시 제 전화인가 해서요'),
]


def chat_html(faces):
    """faces: 동물마다 얼굴 svg 조각. 스크립트가 꺼져 있어도 대화는 다 보임"""
    symbols = ''.join(f'<symbol id="f-{k}" viewBox="-128 -158 256 256">{v}</symbol>' for k, v in faces.items())
    rows, before = '', None
    for who, text in CHAT:
        face = '' if who == before else f'<svg class="av" aria-hidden="true"><use href="#f-{who}"/></svg><b>{NAMES[who]}</b>'
        log = ' log' if text.startswith('[') else ''
        rows += f'<li class="m {who}{log}">{face}<span>{text}</span></li>\n'
        before = who
    return f'''<svg width="0" height="0" style="position:absolute" aria-hidden="true">{symbols}</svg>
<section class="chat" id="talk" aria-label="foC 패밀리 단톡방"><div class="top"><b>foC 패밀리</b> 5<button type="button" id="again" hidden>다시 보기</button></div>
<ol id="chat">
{rows}</ol></section>
'''
