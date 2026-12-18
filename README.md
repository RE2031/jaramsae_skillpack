# MARTI

브랜드, 매거진, 인터뷰 등 인스타그램 게시물을 만드는 로컬 스튜디오와 제작 스킬이다. 크림·버건디 작업 화면에서 표시 이름과 주제를 입력하고 공통 Signature 표지를 포함해 1~9장을 만든다. 상단 MARTI 로고를 누르면 새 게시물 입력 화면으로 이동한다.

## 실행

Python 3.10 이상과 한국어 글꼴을 준비한다. 저장소에서 다음을 실행한다.

```powershell
python -m pip install -r requirements.txt
python -m playwright install chromium
python -X utf8 app/server.py --port 8772
```

[스튜디오](http://127.0.0.1:8772/)에서 표시 이름, 주제와 장수를 정하고, 각 장에 사진·영상과 짧은 메모를 넣는다. 마지막 화면에서 본문 스타일을 선택한 뒤 AI 초안을 만들거나 직접 입력한 문구로 제작한다. **편집·저장**에서 문구와 사진 크롭을 수정하고 장 순서대로 저장한다.

제작 화면은 `http://127.0.0.1:8772/`에서 연다. `app/static/index.html`을 파일로 열면 제작 서버에 연결되지 않는다.

## AI 초안 만들기

같은 컴퓨터에서 Codex CLI에 로그인한 상태로 스튜디오를 실행한다. GPT 초안에 기존 Codex 인증을 사용하므로 스튜디오 화면에 API 키를 입력할 필요가 없다. 장별 입력을 마치고 마지막 화면에서 본문 스타일을 고른 뒤 **AI 초안 만들기**를 누른다. 제작 스킬의 규칙을 반영해 비어 있는 제목, 본문, 캡션을 채우고 편집 가능한 시안을 렌더링한다. 다시 작성할 칸은 비운 후 버튼을 누른다. 인터뷰 원문은 인터뷰 지면형을 골랐을 때 초안 요청에 포함된다. 사진과 영상은 기존 스튜디오에서 업로드하고, AI 초안 요청에는 텍스트만 사용한다.

| 본문 스타일 | 구성 |
| --- | --- |
| A · 아기자기 편집형 | 풀블리드 사진 위에 검은 테두리의 흰 사각 문구 두 개를 엇갈려 배치 |
| B · 사진 오버레이형 | 풀블리드 정지 사진과 상단 고정 브랜드 로고 또는 표시 이름 |
| C · 영상 매거진형 | 제목과 본문, 16:9 영상 창, 화면 위 자막. 영상이 없으면 같은 창에 사진 사용 |
| D · 인터뷰 지면형 | 작은 발행호와 INTERVIEW 마스트헤드, 인물 소개와 원문에 근거한 큰 직접 인용 |

네 스타일은 1080×1350 Signature 표지를 공유한다. 정지 카드는 PNG, 영상 카드는 화면 문구와 자막이 합성된 MP4로 저장한다.

총정리·체크리스트처럼 항목을 나열하는 게시물은 장별 **목록** 칸에 한 줄에 하나씩 적는다(최대 10줄, 번호 또는 체크 표시). 네 스타일 모두 목록을 지원한다. 로고 파일을 넣으면 **표지 상단**에서 표시 이름만, 로고만, 로고와 이름 중에 고를 수 있다.

## 스킬과 CLI

[메인 스킬](skills/instagram-feed-creator/SKILL.md)과 [빠른 제작 규칙](references/quick-spec.md)에 입력과 제작 기준이 있다.

```powershell
python -X utf8 scripts/make_editions.py output/work/feed.json --out output/four
python -X utf8 scripts/make_editions.py output/work/feed.json --out output/one --style video
python -X utf8 scripts/export_editor_selection.py selected.html --out output/selected
```

이전 피드 JSON은 `scripts/pipeline.py`로 열 수 있다. 렌더 결과는 `output/`에 저장된다.
