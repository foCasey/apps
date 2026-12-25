# foC 앱 소개 페이지

foC 앱의 소개 · 설치 안내 · 개인정보처리방침. GitHub Pages 로 보여 준다: https://focasey.github.io/apps/

| 페이지 | 주소 |
|---|---|
| foC 실시간번역 | `/translator/` , `/translator/privacy/` |
| foC 실시간노트 | `/notes/` , `/notes/privacy/` |
| 공지사항 (두 앱에서 바로 열림. 주소를 바꾸지 않는다) | `/notice/` , `/notice/?app=notes` , `/notice/?app=translator` |
| 앱 구상 중 (토끼 · 고양이 · 펭귄) | `/rabbit/` , `/cat/` , `/penguin/` |

- **공개용 저장소다.** 앱 소스 · 키 · 연락처 · 개인 정보를 넣지 않는다.
- HTML 은 `tools/build.py` 가 만든다. 글과 참여 링크(`JOIN`)를 거기서 고치고 `python3 tools/build.py` 를 돌린다. 모양은 `assets/page.css`.
- 공지사항 한 건 더하기: `tools/notice.py` 의 `POSTS` 에 한 묶음을 더하고 `python3 tools/build.py`. Casey 가 확인한 것만 올린다.
- 구상 중인 앱이 정해지면 `build.py` 의 `SOON` 에서 빼고 `APPS` 에 넣는다.
- 개인정보처리방침을 고치면 앱 안의 글도 함께 맞춘다.
- 글꼴: [Pretendard](https://github.com/orioncactus/pretendard) (SIL Open Font License 1.1, 라이선스는 `assets/font/LICENSE.txt`)
