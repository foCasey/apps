"""앱마다의 단계, 버튼, 설치 방법. 단계만 바꾸고 `python3 tools/build.py` 를 돌리면 버튼과 설명이 함께 바뀐다."""

# 초대만: 초대한 분만 테스트 | 모집: 테스터 신청도 받음 (FORM 필요) | 출시: 누구나 스토어에서 받음
# '출시' 는 로그인하지 않은 상태에서 스토어 페이지가 열리는 것을 확인한 뒤에만 바꾼다
STAGE = {'translator': '모집', 'notes': '모집'}
# 구글 설문지 주소. 고치기 · 철회하기 링크는 이대로 씀
FORM = 'https://docs.google.com/forms/d/e/1FAIpQLSdjC2zKGBLyk0B94ypiMrL9Ci04PDF2Bs8MJkfiI6WmCPpprQ/viewform'
# 신청 버튼: 첫 질문의 "네, 신청할게요"가 미리 골라짐. 설문지에서 그 선택지의 글을 바꾸면 여기도 바꾼다
APPLY = FORM + '?usp=pp_url&amp;entry.1738487997=%EB%84%A4,+%EC%8B%A0%EC%B2%AD%ED%95%A0%EA%B2%8C%EC%9A%94'
# 콘솔 > 내부 테스트 > 테스터 > 링크 복사. 비어 있으면 버튼 대신 "준비 중"이 나옴
JOIN = {
    'translator': 'https://play.google.com/apps/internaltest/4700053425135885062',
    'notes': 'https://play.google.com/apps/internaltest/4700174463776410113',
}

if bad := [s for s in STAGE.values() if s not in ('초대만', '모집', '출시')]:
    raise SystemExit(f'단계는 초대만 · 모집 · 출시 가운데 하나입니다: {bad}')
RECRUIT = [k for k, s in STAGE.items() if s == '모집']
OPEN = [k for k, s in STAGE.items() if s == '출시']
if RECRUIT and not FORM.startswith(('https://docs.google.com/forms/', 'https://forms.gle/')):
    raise SystemExit('모집하려면 stage.py 의 FORM 에 구글 설문지 주소가 있어야 합니다')

ROW = '<a href="tester/"><b>테스터 모집</b><span>펭귄이 면접 봐요</span></a>\n' if RECRUIT else ''


def store(d, text='플레이 스토어에서 받기'):
    return f'<a class="btn" href="https://play.google.com/store/apps/details?id={d["pkg"]}">{text}</a>'


def tag(k):
    return {'초대만': '<span class="tag">테스트 버전</span>', '모집': '<span class="tag">테스터 모집 중</span>', '출시': ''}[STAGE[k]]


def top(k, d):
    """맨 위 큰 버튼"""
    if k in RECRUIT:
        return '<a class="btn" href="../tester/">테스터 신청하기</a><p class="old">이미 초대받으셨나요?<span><a href="#join">설치 방법 보기</a></span></p>'
    return store(d) if k in OPEN else '<a class="btn" href="#join">테스트 참여하기</a>'


def install(k, d):
    """설치 방법"""
    wifi = '처음 켤 때 AI 모델(약 1.1GB)을 받으니 와이파이에서 해 주세요.'
    need = f'<dl><dt>필요한 휴대폰</dt><dd>{d["need"]}</dd>'
    if k in OPEN:
        return f'''<section class="j" id="join"><h2>받기</h2>
{store(d)}
{need}<dt>처음 켤 때</dt><dd>AI 모델(약 1.1GB)을 받으니 와이파이에서 해 주세요.</dd><dt>알아 두세요</dt><dd>{d['extra']}</dd></dl></section>'''
    first = ('<li><b>테스터 신청하기</b><span>이미 초대받으셨으면 <b class="in">2번부터</b> 하세요. 처음이면 <a href="../tester/">테스터 신청</a>을 먼저 해 주세요.</span></li>' if k in RECRUIT
             else '<li><b>이메일 알려 주기</b><span>플레이 스토어에서 쓰는 구글 계정을 초대한 분께 알려 주세요. 이미 알려 주셨으면 다음으로 가세요.</span></li>')
    join = f'<a class="btn" href="{JOIN[k]}">초대 수락하기</a>' if JOIN[k] else '<p class="btn off">참여 링크 준비 중</p>'
    return f'''<section class="j" id="join"><h2>설치 방법</h2><ol>
{first}
<li><b>초대 수락하기</b><span>아래 버튼을 누르고 같은 계정으로 로그인한 뒤 초대를 수락해 주세요. 초대받은 계정에서만 열려요.</span><span class="tip"><b>구글 계정이 여러 개라면</b> 플레이 스토어와 크롬이 같은 계정인지 봐 주세요. 다르면 “항목을 찾을 수 없습니다”가 나올 수 있어요.</span><span class="tip"><b>같은 계정인데도 안 되면</b> 하루쯤 뒤에 다시 해 보세요. 초대가 반영되는 데 시간이 걸릴 수 있어요.</span></li>
<li><b>플레이 스토어에서 설치하기</b><span>{wifi}</span></li></ol>
{join}
{need}<dt>스토어에 보이는 이름</dt><dd>검토 전에는 <span class="k">{d['pkg']}</span> 로 보일 수 있어요. 맞는 앱이에요.</dd><dt>알아 두세요</dt><dd>{d['extra']}</dd></dl></section>'''
