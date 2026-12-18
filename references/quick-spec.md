# 카드뉴스 빠른 제작 규칙

## 입력과 기본 흐름

- 표시 이름과 주제, 표지 포함 1~9장(기본 4장)을 먼저 선택한다. 이어서 각 장의 짧은 메모와 사진 또는 본문 영상을 한 장씩 입력한다. 제목과 본문을 직접 입력한 칸은 AI 초안에서 유지한다.
- 스튜디오에서 직접 올린 사진은 별도 체크 없이 ‘사용자 제공’으로 표시한다. 스톡·생성 자료를 따로 준비할 때는 예시로 표시한다.
- 사진은 같은 게시물의 네 스타일에서 공유한다. 본문에 영상만 올린 경우 영상 첫 프레임을 정지 카드에 쓴다. 실제 재생과 자막이 포함된 MP4는 C 스타일에서 제공한다. 본문은 인물·주제 소개, 핵심 장면, 결론이나 후속 질문으로 전개할 수 있다.

## 공통 표지

기존 A · Signature 그대로 렌더링한다. 1080×1350 풀블리드 사진, 상단 중앙 표시 이름, 하단 한 줄 도입 문구와 두 줄의 굵은 흰색 제목, 우측 하단 출처를 유지한다. 원고에는 줄바꿈 하나로 제목을 두 줄로 쓰고 본문과 details를 비운다. 제목이 넘치면 두 줄을 짧게 다듬는다. 사진, 크롭, 문구와 배치는 네 스타일에서 동일하다. 표지에는 로고나 장식 도형을 넣지 않는다.

## 2장 이후의 본문 스타일

| 스타일 | 제작 규칙 |
| --- | --- |
| A · 아기자기 편집형 | 사진을 풀블리드로 배치하고 상단 9%에 얇은 검은 테두리의 흰 사각 문구 두 개를 엇갈려 얹는다. 왼쪽 첫 문구는 굵은 `title` 뒤에 보통 굵기의 짧은 `aside`를 선택적으로 붙인다. 두 번째 문구는 한 단계 오른쪽에서 `body`로 받아친다. 사진의 피사체와 두 문구가 함께 한 장면을 이룬다. 본문 사진 출처는 출처 목록에 기록한다. |
| B · 사진 오버레이형 | 풀블리드 정지 사진 위에 제목·짧은 본문을 배치한다. 모든 본문 카드의 같은 상단 위치에 사용자 로고(`logo`)를 둔다. 로고가 없으면 표시 이름을 쓴다. |
| C · 영상 매거진형 | 필요한 본문 카드에 한 편의 짧은 영상(`video`, 최대 30초)과 화면 문구·자막(`subtitle`)을 붙인다. 앞뒤 정지 카드가 배경과 결론을 전한다. 사진은 영상 유무와 관계없이 가로 16:9 미디어 창의 정지 미리보기로 쓰인다. 자막은 영상 전체에 보여주는 한 문구이며 MP4 화면에 합성된다. 자막을 비우면 카드 제목을 쓴다. |
| D · 인터뷰 지면형 | 작은 발행호(`issue`), INTERVIEW 마스트헤드, 질문(`question`)과 지면에서 가장 크게 보이는 직접 인용(`quote`)을 조합한다. 인물·맥락 → 기억에 남는 답변 → 후속 질문이나 마무리. 인용은 `interview_source`의 연속된 문장을 그대로 쓴다. 원문이 없으면 간접 요약을 본문에 쓴다. |

레퍼런스에서는 편집 방식만 참고한다. 로고, 사진, 사실과 카피는 사용자 브랜드와 제공 자료를 바탕으로 제작한다. 모든 텍스트는 HTML/CSS 레이어에 넣는다.

## feed.json과 기존 데이터

`schemas/feed.schema.json`을 따른다. 새 피드에서 표시 이름은 `display_name`에 저장한다. 새 카드뉴스의 `style`은 `bold-photo-editorial`이고, 선택한 본문형은 `body_style`의 `playful`, `overlay`, `video`, `interview`로 표시한다. `make_editions.py`는 하나의 입력을 재사용해 요청된 본문형을 지정한다.

- 표지는 `image`, `image_zoom`, `image_focus_x`, `image_focus_y`, `eyebrow`, `title`과 빈 `body`를 쓴다.
- 본문은 `title`, `body`, `layout`, `image`를 쓴다. 스타일별 필드는 위 표를 따른다.
- 정리형(총정리·.ZIP·체크리스트) 본문은 `items`(2~10줄, 한 줄 40자 이내)와 `list_style`(`number` 번호 / `check` 체크)을 쓴다. 목록이 있으면 `body`는 짧은 한 문장이거나 비워도 된다. 네 본문형과 기사형 본문 모두 목록을 지원한다.
- 표지 상단은 기본으로 표시 이름 텍스트다. 사용자가 로고 파일(`logo`)을 주면 `cover_brand`를 `logo`(로고만) 또는 `logo-text`(로고와 이름)로 정할 수 있다. 로고를 새로 만들거나 바꾸지 않는다.
- `image`, `logo`, `video`는 feed.json 기준 상대 경로다. 승인된 사진에 `image_approved: true`, 사진 유형에 `image_kind`, 표기에 `image_source`와 `image_credit`를 쓴다. 새 유형 `provided`는 일반 사용자 제공 자료에 적용한다. 보관된 이전 JSON의 `institution`, 사진 유형과 `editorial_variant`도 단일 파이프라인에서 읽는다.

## 실행과 검수

```powershell
python -m pip install -r requirements.txt
python -m playwright install chromium
python -X utf8 app/server.py --port 8772
```

`http://127.0.0.1:8772/`에서 게시물 정보를 입력하고 **다음 장**으로 카드마다 자료를 추가한다. **어떤 식으로 만들까요?** 화면에서 표지와 본문을 미리 보고 스타일을 고른다. **AI 초안 만들기**는 기존 Codex CLI 인증을 사용해 텍스트 메모와 제작 규칙을 보내고, 비어 있는 원고를 채운 뒤 선택한 스타일을 렌더링한다. **입력한 문구로 만들기**와 **4종 비교하기**는 입력한 자료를 사용해 로컬에서 렌더링한다.

생성 후 **편집·저장**에서 수정할 장을 연다. A는 두 문구 상자를 각각 끌거나 가로·세로 이동값을 입력한다. B는 기존 오버레이 배치에서 문구와 사진을 수정한다. C는 자막 문구와 위치를 수정한다. D에서 직접 인용을 고칠 때는 제공된 원문에 있는 문구를 그대로 쓴다. Signature 표지의 기본 배치는 유지한다.

편집과 내보내기는 로컬에서 처리한다. 최종 파일은 정지 PNG와 자막 합성 MP4로 카드 순서대로 나온다. 프로젝트 HTML 보관, 모바일 사진 앱 저장, 처음 화면으로 돌아가는 방법은 [편집·저장 스킬](../skills/editor-delivery/SKILL.md)을 따른다.

```powershell
python -X utf8 scripts/make_editions.py output/work/feed.json --out output/four-editions
python -X utf8 scripts/make_editions.py output/work/feed.json --out output/one-edition --style video
python -X utf8 scripts/pipeline.py output/work/feed.json --out output/single
python -X utf8 scripts/export_editor_selection.py selected.html --out output/selected
```

새 출력 경로를 사용하고 실제 실행 결과를 확인한다. 공통 표지의 동일성, 1080×1350 규격, 모바일 가독성, 사진 출처를 살핀다. A는 두 문구가 사진의 핵심 부분을 가리지 않는지, B는 본문 로고 위치, C는 무음 재생과 자막 포함 MP4, D는 원문과 인용문의 일치를 확인한다. 위치나 문구를 수정했다면 저장 파일에도 반영됐는지 확인한다. 자동 게시하지 않는다.
