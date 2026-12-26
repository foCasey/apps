# foC 앱 소개 페이지

foC 앱의 소개 · 설치 안내 · 개인정보처리방침. GitHub Pages 로 보여 준다: https://focasey.github.io/apps/

| 페이지 | 주소 |
|---|---|
| 첫 주소 (바로 `/apps/` 로 보냄) | `/` |
| foC 패밀리 (앱 소개 첫 페이지) | `/apps/` |
| foC 실시간번역 | `/apps/translator/` , `/apps/translator/privacy/` |
| foC 실시간노트 | `/apps/notes/` , `/apps/notes/privacy/` |
| 공지사항 (두 앱에서 바로 열림. 주소를 바꾸지 않는다) | `/apps/notice/` , `/apps/notice/?app=notes` , `/apps/notice/?app=translator` |
| 의견 보내기 (앱에서 열면 구글 설문지로 바로 넘김. 주소를 바꾸지 않는다) | `/apps/feedback/` , `/apps/feedback/?app=notes` , `/apps/feedback/?app=translator` |
| 테스터 모집 | `/apps/tester/` |
| 앱 구상 중 (토끼 · 고양이 · 펭귄) | `/apps/rabbit/` , `/apps/cat/` , `/apps/penguin/` |

- **공개용 저장소다.** 앱 소스 · 키 · 연락처 · 개인 정보를 넣지 않는다.
- 페이지는 모두 `apps/` 안에 있고, HTML 은 `tools/build.py` 가 만든다. 글은 거기서, 참여 링크(`JOIN`)는 `tools/stage.py` 에서 고치고 `python3 tools/build.py` 를 돌린다. 모양은 `apps/assets/page.css`.
- 공지사항 한 건 더하기: `tools/notice.py` 의 `POSTS` 에 한 묶음을 더하고 `python3 tools/build.py`. Casey 가 확인한 것만 올린다.
- 의견 설문지: 앱마다 하나. 바꾸거나 새 앱의 것을 더할 때는 `tools/feedback.py` 의 `FORM` 을 고치고 `python3 tools/build.py`(사본은 질문 번호가 같음). 받은 의견은 이 저장소에 넣지 않는다.
- 앱의 단계: `tools/stage.py` 의 `STAGE` 를 `초대만` · `모집` · `출시` 로 바꾸고 `python3 tools/build.py`. 버튼 · 설치 방법 · 신청 페이지가 함께 바뀐다. `모집` 은 `FORM`(구글 설문지 주소)이 있어야 하고, `출시` 는 로그인하지 않고 스토어 페이지가 열리는 것을 확인한 뒤에 바꾼다. 신청 내용은 이 저장소에 넣지 않는다.
- 구상 중인 앱이 정해지면 `build.py` 의 `SOON` 에서 빼고 `APPS` 에 넣는다.
- 개인정보처리방침은 이 저장소에만 둔다(앱은 페이지를 열기만 한다). 앱이 다루는 정보가 바뀌면 방침과 시행일을 먼저 고치고, 그 뒤에 앱을 올린다.
- 글꼴: [Pretendard](https://github.com/orioncactus/pretendard) (SIL Open Font License 1.1, 라이선스는 `apps/assets/font/LICENSE.txt`)
