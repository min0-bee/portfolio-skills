# portfolio-skills

[English](README.en.md)

개인적으로 포트폴리오를 만들 때 쓰려고 만든 Claude 스킬입니다. 서비스 기획 포트폴리오 제작에만 써 봤고, 다른 종류의 작업에는 사용해 본 적이 없습니다.

스킬은 이런 형식으로 만들어졌습니다.
- 포트폴리오를 16:9 장표로 만들고, 장마다 HTML로 그린 뒤 PDF 한 파일로 묶습니다.
- 페이지를 목적별 11개 유형(표지, 목차, 간지, 맥락, 구조, 판단 과정, 화면 설계, 정의, 검증, 마무리, 부록)으로 나누고, 유형마다 기본 레이아웃이 있습니다.
- 규칙은 세 단계입니다. 고정 규칙(폰트, 최소 11pt, 색, 여백)은 지키고, 기본값은 이유가 있으면 바꾸고, 나머지는 장마다 판단합니다.
- 다 만든 뒤에는 모든 장을 실제 크기로 열어 채움, 최소 글자 크기, 빈 공간, 첫 시선을 숫자로 재고 고칩니다.
- 지원 서류 전체 흐름(공고 분석, 경험 고르기, 윤문, 검수)을 반복하는 루프 스킬이 함께 들어 있습니다.

자유롭게 가져다 쓰셔도 됩니다 ([MIT License](LICENSE)).

![샘플 미리보기](samples/sample_en_preview.png)

## 샘플 (영어)

가상 인물로 만든 13장짜리 영어 샘플이에요. 전체 장은 [samples/README.md](samples/README.md), PDF는 [samples/sample_en.pdf](samples/sample_en.pdf)에서 볼 수 있어요.

| 간지 | 맥락 | 구조 |
|---|---|---|
| ![](samples/pages/03.jpg) | ![](samples/pages/04.jpg) | ![](samples/pages/05.jpg) |
| **판단 과정** | **화면 설계** | **검증·성과** |
| ![](samples/pages/06.jpg) | ![](samples/pages/07.jpg) | ![](samples/pages/11.jpg) |

## 들어 있는 것

| 경로 | 설명 |
|---|---|
| `skills/portfolio-deck-html/` | 포트폴리오 장표 스킬. 페이지 유형 11개, 규칙 3단계, UI 토큰, 자동 맞춤, 실제 크기 검수 |
| `skills/application-doc-loop/` | 지원 서류 루프 스킬. 공고 분석 → 경험 고르기 → 윤문 표 → 반영 → 검수 → 게시를 반복 |
| `templates/build_deck.py` | 내용 JSON을 넣으면 장마다 HTML을 만들고 PDF로 묶는 빌드 스크립트 |
| `samples/` | 가상 인물의 영어 샘플 덱 (내용 JSON, PDF, 장별 이미지) |
| `examples/prompts.md` | 상황별 프롬프트 예시 |

두 스킬은 이어져 있습니다. **application-doc-loop**가 지원 서류 전체를 맡고, 포트폴리오 장표 단계에서는 **portfolio-deck-html**의 규칙을 따릅니다. 둘 다 받는 것을 권합니다.

## 다운로드

**ZIP으로 받기**
1. 이 페이지 위쪽의 초록색 **Code** 버튼을 누릅니다.
2. **Download ZIP**을 누르고 압축을 풉니다.

**git으로 받기**
```bash
git clone https://github.com/min0-bee/portfolio-skills.git
```

## 설치

**Claude 앱 (claude.ai, 데스크톱)**
1. 스킬 폴더 하나(`skills/portfolio-deck-html`)를 폴더째 ZIP으로 압축합니다. ZIP 안 맨 위에 `portfolio-deck-html` 폴더가 있고 그 안에 `SKILL.md`가 있어야 합니다.
2. 설정의 스킬 메뉴에서 ZIP을 업로드합니다. 스킬 기능과 코드 실행·파일 생성이 켜져 있어야 합니다.
3. `skills/application-doc-loop`도 같은 방법으로 올립니다.

**Claude Code**
```bash
cp -r skills/portfolio-deck-html skills/application-doc-loop ~/.claude/skills/
```

설치한 뒤 새 대화에서 `/portfolio-deck-html`처럼 이름을 부르거나, "포트폴리오 장표 만들어 줘"라고 말하면 스킬이 불립니다.

## 빌드 템플릿 직접 돌리기 (선택)

스킬만 써도 Claude가 장표를 만듭니다. 템플릿은 직접 손으로 고치고 싶을 때 씁니다.

```bash
pip install playwright && playwright install chromium
# poppler-utils(pdfunite, pdfinfo)가 필요합니다. macOS: brew install poppler
python templates/build_deck.py samples/sample_en.json out/
# 인터넷 없이 폰트를 쓰려면 Pretendard woff2 폴더를 지정하세요
python templates/build_deck.py samples/sample_en.json out/ --font-dir path/to/pretendard/woff2
```

`samples/sample_en.json`을 복사해서 내용만 바꾸면 내 덱이 됩니다. 페이지 `type`은 `cover`, `toc_axes`, `toc_row`, `divider`, `cards3`, `structure`, `screen`, `definition`, `verify`, `closing`, `appendix` 중에서 고릅니다.

## 빠른 시작

새 대화에 이력서나 경력기술서를 첨부하고 아래처럼 시작하세요. 더 많은 예시는 [examples/prompts.md](examples/prompts.md)에 있습니다.

```
/portfolio-deck-html

첨부한 경력기술서로 포트폴리오 테스트본을 만들어 줘.
- 프로젝트 하나, 8장 안쪽
- 표지, 목차, 간지, 맥락, 구조, 판단 과정, 검증, 마무리가 한 장씩
- 성과는 '바뀐 것'으로, 수치는 문서에 있는 것만
- 만들기 전에 장 구성표를 먼저 보여 주고 내 답을 기다려
```

## 핵심 원칙

1. **성과는 바뀐 것으로 씁니다.** 만든 양(문서 장수, 데이터 건수)이 아니라 사업이 움직였는지, 없던 게 생겼는지, 제안이 채택됐는지로 씁니다.
2. **규칙은 세 단계입니다.** 고정 규칙은 어기지 않고, 기본값은 이유가 있으면 바꾸고, 판단할 것은 고르되 애매하면 두 안을 보여 줍니다.
3. **모든 장을 실제 크기로 검수합니다.** 썸네일로 판단하지 않습니다.
4. **모르는 건 묻습니다.** 문서에 없는 사실과 수치는 지어내지 않습니다.

## 샘플에 대해

`samples/`의 인물, 회사, 프로젝트, 수치는 모두 가상입니다. 화면 이미지도 샘플용으로 그린 가짜 화면입니다.

## 라이선스

[MIT](LICENSE). 출처 표시만 남기면 수정, 재배포, 상업적 사용 모두 자유입니다.
