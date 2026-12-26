"""테스터 신청 페이지. 신청은 구글 설문지로 받고, 이 페이지는 아무것도 받거나 저장하지 않는다. 열고 닫기는 stage.py"""
import json

import stage

# 펭귄 면접관: 물음, [(누를 말, 펭귄의 대답, 다음 물음 번호 또는 'pass' / 'fail' / 'old')]
ASK = [
    ('이미 초대받으셨습니까?', [('네', '그럼 제 선배님이십니다. 신청 말고 바로 설치하러 가시죠', 'old'), ('아니요', '반갑습니다. 저도 처음이라 떨립니다', 1)]),
    ('안드로이드 휴대폰을 쓰십니까?', [('네', '저보다 준비가 잘되셨습니다', 2), ('아이폰이요', '아직 아이폰 앱이 없습니다. 이 면접은 제가 떨어진 걸로 하겠습니다', 'fail')]),
    ('안드로이드 13 이상입니까?', [('네', '훌륭합니다. 두 앱 모두 됩니다', 3), ('아니요', '괜찮습니다. 실시간번역은 8부터 됩니다', 3), ('모르겠어요', '솔직하셔서 좋습니다. 저도 모릅니다', 3)]),
    ('앱을 14일 동안 안 지우실 수 있습니까?', [('네', '합격입니다! 제가 늘 듣고 싶던 말입니다', 'pass'), ('까먹고 안 지울 것 같아요', '그게 제일 좋은 자세입니다. 합격입니다!', 'pass')]),
]


def apply():
    return f'<a class="btn" href="{stage.APPLY}">테스터 신청하기</a>'


def header(tag, h1, say, more, art):
    return f'<header><div class="t"><span class="tag">{tag}</span><h1>{h1}</h1><p class="say">{say}</p>{more}</div><div class="art" aria-hidden="true">{art}</div></header>\n'


def page(face, art, apps, gang):
    end = f'<a class="gang" href="../"><span>{gang}</span><b>어떤 앱인지 보기</b></a>\n'
    gets = ''.join(stage.store(apps[k], apps[k]['name'] + ' 받기') for k in stage.OPEN)
    if not stage.RECRUIT:
        if gets:
            return header('정식 버전이 나왔어요', '면접은<br>끝났습니다', '이제 그냥 받으시면 됩니다', gets, art) + end
        return header('테스터 모집', '면접장을<br>청소 중입니다', '지금은 테스터를 모집하지 않아요', '', art) + end
    invited = ' '.join(f'<a href="../{k}/#join">{apps[k]["name"][4:]} 설치</a>' for k in stage.STAGE)
    pick = ''.join(f'<a href="../{k}/" style="background:{apps[k]["bg"]}"><img src="../assets/{apps[k]["a"]}-192.png" alt=""><span><b>{apps[k]["name"]}</b>{apps[k]["one"]}<small>{apps[k]["need"]}</small></span></a>' for k in stage.RECRUIT)
    out = f'<section class="j now"><h2>이미 나온 앱</h2>{gets}</section>\n' if gets else ''
    return header('테스터 모집', '이번엔 제가<br>면접관입니다', 'foC 앱을 먼저 써 볼 분을 찾아요', f'{apply()}<p class="old">이미 초대받으셨나요?<span>{invited}</span></p>', art) + f'''<main>
<section class="j pick"><h2>이런 앱을 써 봐요</h2>{pick}</section>
<section class="fun ask" hidden><h2>10초 면접</h2><p>안 보셔도 신청할 수 있어요. 대답은 어디에도 남지 않아요.</p>
<div class="say-row"><svg viewBox="-128 -128 256 236" aria-hidden="true"><g class="j">{face}</g></svg><p class="talk" role="status"></p></div>
<div class="keys"></div></section>
{out}<section class="j"><h2>이렇게 진행돼요</h2><ol>
<li><b>신청하기</b><span>구글 설문지가 열려요. 써 보고 싶은 앱을 고르고 제출하면 끝이에요.</span><span class="tip"><b>설문지 위쪽의 이메일을 꼭 봐 주세요.</b> 휴대폰의 플레이 스토어에서 쓰는 계정이어야 해요. 회사나 학교 계정이면 “계정 전환”을 눌러 바꿔 주세요.</span></li>
<li><b>메일 기다리기</b><span>신청한 이메일로 결과를 알려 드려요. 며칠 걸릴 수 있어요. 그 전에는 설치되지 않아요.</span></li>
<li><b>설치하기</b><span>등록되면 메일에 적힌 방법대로 설치해 주세요. 처음 켤 때 AI 모델(앱마다 약 1.1GB)을 받으니 와이파이에서 해 주세요.</span></li>
<li><b>14일 동안 써 보기</b><span>매일 쓰지 않아도 괜찮아요. 지우지만 말아 주세요. 이상한 점은 알려 주시면 고칠게요.</span></li></ol>
{apply()}
<div class="undo"><h3>마음이 바뀌셨나요?</h3><p>같은 계정으로 설문지를 다시 열면 고치거나 철회할 수 있어요. 신청이 마감되어 설문지가 닫혔다면 받으신 메일에 답장해 주세요. 철회하셔도 이유를 묻거나 연락드리지 않아요.</p><p class="wink">“괜찮습니다. 저도 자주 떨어져 봐서 압니다.” 펭귄</p><a href="{stage.FORM}">신청 고치기 · 철회하기</a></div>
<dl><dt>받는 정보</dt><dd>구글 이메일, 신청 또는 철회, 써 보고 싶은 앱. 이름과 전화번호는 받지 않아요.</dd><dt>쓰는 곳</dt><dd>테스터로 등록하고 결과를 알려 드릴 때만 써요. 구글 설문지와 플레이 콘솔에 저장돼요.</dd><dt>지우는 때</dt><dd>테스트가 끝나면 지워요. 철회한 신청은 5일 안에, 등록되지 않은 신청은 결과를 알려 드린 뒤 5일 안에 지워요. 구글 백업에는 최대 6개월 남을 수 있어요.</dd><dt>신청할 수 있는 분</dt><dd>만 14세 이상, 안드로이드 휴대폰을 쓰는 분</dd></dl></section>
</main>
{end}<script type="application/json" id="ask-data">{json.dumps(ASK, ensure_ascii=False)}</script>
<script src="../assets/tester.js"></script>
'''
