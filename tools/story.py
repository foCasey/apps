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
    ('frog', '[기록] {now} 토끼가 개구리 소리를 냄'),
    ('cat', '왜옹'),
    ('rabbit', '아무도 너 안 불렀어'),
    ('penguin', '두근두근'),
    ('rabbit', '넌 또 왜'),
    ('penguin', '혹시 제 전화인가 해서요'),
]

# 시간마다 다른 대화: 이름, 요일(0=일요일), 시작, 끝(24시를 넘기면 다음 날), 대화. 위에 있는 것이 먼저. 맞는 것이 없으면 CHAT
# {now} 는 보는 사람의 지금 시각, 'sys' 는 가운데 나오는 알림
TIMES = [
    ('mon', [1], 6, 11, [
        ('rabbit', '좋은 아침!'),
        ('rabbit', '다들 일어났어?'),
        ('frog', '[기록] {now} 아무도 대답 안 함'),
        ('cat', '안 일어났어'),
        ('rabbit', '대답했잖아'),
        ('cat', '잠꼬대야'),
        ('bear', '으으어어…'),
        ('rabbit', '이건 무슨 말이야?'),
        ('bear', '월요일이라는 뜻이야'),
        ('penguin', '저는 월요일이 좋습니다!'),
        ('frog', '[기록] {now} 펭귄 혼자 남음'),
        ('penguin', '출근할 데가 없어서요'),
    ]),
    ('weekend', [0, 6], 6, 11.5, [
        ('rabbit', '주말이다! 뭐 하지?'),
        ('cat', '아무것도'),
        ('rabbit', '그거 말고!'),
        ('cat', '그럼 누워 있기'),
        ('rabbit', '그게 그거잖아'),
        ('cat', '달라. 이건 계획한 거야'),
        ('frog', '[기록] {now} 고양이 주말 계획 달성'),
        ('bear', '같이 운동하러 갈 사람?'),
        ('frog', '[기록] {now} 모두 조용해짐'),
        ('bear', '다행이다. 나도 갈 생각 없었어'),
        ('penguin', '저는 벌써 운동복입니다!'),
        ('rabbit', '그거 원래 네 몸이잖아'),
    ]),
    ('lunch', range(7), 11.5, 13.5, [
        ('rabbit', '점심 뭐 먹을까?'),
        ('cat', '아무거나'),
        ('rabbit', '짜장면?'),
        ('cat', '그건 말고'),
        ('rabbit', '김밥?'),
        ('cat', '그것도 말고'),
        ('rabbit', '곰아, “아무거나”가 무슨 뜻이야?'),
        ('bear', '“맞혀 봐”'),
        ('frog', '[기록] {now} 아무거나 후보 37개 탈락'),
        ('penguin', '저는 면접 보고 먹었습니다!'),
        ('rabbit', '오, 붙었어?'),
        ('penguin', '아니요. 구내식당이 맛있었습니다'),
    ]),
    ('evening', range(7), 18, 22, [
        ('rabbit', '나 오늘 엄청난 앱을 발명했어!'),
        ('rabbit', '지금 몇 시인지 알려 주는 앱!'),
        ('cat', '시계잖아'),
        ('rabbit', '…'),
        ('frog', '[기록] {now} 토끼가 시계를 발명함'),
        ('rabbit', '지워 줘'),
        ('frog', '기록기록'),
        ('penguin', '다들 퇴근하셨습니까?'),
        ('cat', '나는 출근을 안 했어'),
        ('penguin', '저도요! 우리 똑같네요!'),
        ('cat', '나는 안 간 거고'),
        ('bear', '그다음 말은 번역 안 할게'),
    ]),
    ('night', range(7), 22, 26, [
        ('cat', '자?'),
        ('cat', '다 자는구나'),
        ('cat', '사실 나 너희 좋아해'),
        ('frog', '[기록] {now} 고양이가 우리를 좋아함'),
        ('cat', '안 잤어?!'),
        ('frog', '기록기록'),
        ('cat', '지워'),
        ('rabbit', '뭘 지워?'),
        ('penguin', '저도 좋아합니다!'),
        ('cat', '다 깨어 있었잖아'),
        ('bear', '번역하면 “많이 좋아해”야'),
        ('sys', '고양이 님이 나갔습니다'),
        ('sys', '고양이 님이 들어왔습니다'),
        ('cat', '방석 두고 갔어'),
    ]),
    ('dawn', range(7), 2, 6, [
        ('frog', '[기록] {now} 손님 오심. 아직 안 주무심'),
        ('cat', '왜 안 자?'),
        ('cat', '너 말이야. 화면 보는 너'),
        ('frog', '[기록] {now} 뒤를 돌아보심'),
        ('cat', '휴대폰 내려놔'),
        ('frog', '[기록] {now} 안 내려놓으심'),
        ('cat', '눈 감으면 재미있는 얘기 해 줄게'),
        ('frog', '[기록] {now} 눈 안 감으심'),
        ('bear', '음냐… 뭐라곰…'),
        ('frog', '[기록] {now} 곰 잠꼬대. 번역 불가'),
        ('cat', '우리도 잘 거야. 너도 자'),
        ('cat', '왜옹'),
    ]),
]


def rows(chat):
    out, before = '', None
    for who, text in chat:
        text = text.replace('{now}', '<time></time>')
        if who == 'sys':
            out += f'<li class="m sys"><span>{text}</span></li>\n'
        else:
            face = '' if who == before else f'<svg class="av" aria-hidden="true"><use href="#f-{who}"/></svg><b>{NAMES[who]}</b>'
            out += f'<li class="m {who}{" log" if text.startswith("[") else ""}">{face}<span>{text}</span></li>\n'
        before = who
    return out


def chat_html(faces):
    """faces: 동물마다 얼굴 svg 조각. 스크립트가 꺼져 있어도 대화는 다 보임"""
    symbols = ''.join(f'<symbol id="f-{k}" viewBox="-128 -158 256 256">{v}</symbol>' for k, v in faces.items())
    more = ''.join(f'<template data-days="{"".join(map(str, d))}" data-from="{a}" data-to="{b}">\n{rows(c)}</template>\n' for _, d, a, b, c in TIMES)
    return f'''<svg width="0" height="0" style="position:absolute" aria-hidden="true">{symbols}</svg>
<section class="chat" id="talk" aria-label="foC 패밀리 단톡방"><div class="top"><b>foC 패밀리</b> 5<button type="button" id="again" hidden>다시 보기</button></div>
<ol id="chat">
{rows(CHAT)}</ol><p id="next" hidden></p>
{more}</section>
'''
