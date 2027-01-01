# Anthropic, Claude 제목·위치정보의 외부 전송 인정

## 메타데이터
- **원문 URL**: https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift
- **소스**: The Verge / Anthropic 도움말
- **발행일**: 2027-01-01
- **발행 시각**: 2027-01-01T16:56:47+00:00
- **수집일**: 2027-01-02
- **수집 구분**: 당일발표 (최근 24시간 보도)
- **수집자**: 레노버
- **카테고리**: industry
- **태그**: [Anthropic, Claude, 개인정보, Sift]
- **소스 권위**: major-media
- **교차 확인**: 2
- **중요도**: ⭐⭐⭐
- **신선도**: fresh

## 핵심 요약
> The Verge는 Anthropic이 Claude 대화·프로젝트·아티팩트 제목과 일부 위치정보를 사기 방지 업체 Sift에 잘못 보냈다고 보도했다. Anthropic은 공식 도움말에서 전체 대화와 API 요청·응답은 공유하지 않았으며, 관련 데이터 삭제를 진행한다고 밝혔다.

## 번역 (한국어)
The Verge의 1월 1일 보도에 따르면 Anthropic은 사기 계정 탐지를 위해 이용하는 Sift에 필요한 범위를 넘는 정보를 전달한 사실을 인정했다. 공식 도움말은 대화 제목뿐 아니라 프로젝트와 아티팩트 제목도 포함됐다고 설명한다. 제목은 자동 요약인 경우가 많지만 사용자의 입력 문구를 그대로 담을 수도 있다.

Anthropic이 밝힌 영향 범위에는 2024년 6월부터 2026년 12월까지의 Claude 웹·데스크톱이 포함된다. 모바일에서는 위치 접근을 허용한 일부 사용자의 정보가 공유됐을 가능성이 있다. 회사는 전체 대화나 API 요청·응답이 전달된 것은 아니라고 구분했다.

Anthropic은 Sift와 관련 데이터 삭제를 진행하고 다른 외부 업체와 공유하는 정보도 점검한다고 밝혔다. 공식 안내는 모바일 앱 업데이트와 웹 탭 새로고침·데스크톱 재시작을 권고한다. 삭제 완료와 모든 영향 범위의 확정까지 검증됐다는 뜻은 아니다.

## 왜 중요한가?
대화 본문이 아니어도 제목에는 업무나 개인 사정이 담길 수 있어요. AI 서비스의 개인정보 보호를 판단할 때 모델 학습 여부뿐 아니라 외부 업체로 어떤 정보가 전송되는지도 살펴야 해요.

## 심층 분석

### 기술 의미
분석: 제목과 URL 같은 부가정보도 민감정보가 될 수 있다. 따라서 본문을 제외하는 정책만으로 외부 전송 위험을 통제하기는 어렵다. 에이전트 운영에서는 사기 탐지·분석 도구로 보내는 필드를 최소화하고 실제 전송 경로를 점검할 필요가 있다.

### 업계 영향
분석: 기업 고객은 모델 제공자뿐 아니라 그 제공자의 외부 처리업체도 검토하게 될 수 있다. 다만 이번 공지의 영향 범위를 모든 Claude 배포 방식으로 확대해서는 안 된다. 계약상 삭제 의무와 실제 삭제 확인은 별도로 관리해야 한다.

### 관련 프로젝트
- [공식 자료](https://support.claude.com/en/articles/19350237-chat-titles-and-location-data-erroneously-shared-with-our-fraud-prevention-provider)

### 관련 뉴스
- [관련 아카이브](../records/2026-12-14-ai-hulud-agent-config-poisoning.md) — 관련 기술·운영 쟁점의 이전 기록.

## 원문 발췌
> Anthropic said it “unintentionally” sent Claude chat titles and location data to the third-party fraud prevention platform, Sift, for more than two years.
>
> We recently discovered that we unintentionally sent chat, project, and artifact titles to Sift, a vendor we use to detect fake accounts and fraud.
>
> Full conversations were not shared.
>
> API requests and responses were not shared.

## 수집 노트
- **선정 이유**: 서비스 운영의 개인정보 영향 범위를 근거와 함께 보존할 가치가 있어 선정했다.
- **제외 후보**: Grok 입력 소유권 주장은 소셜 게시물 기반으로 약관 원문과 발행일 검증이 부족해 제외.
- **검증 경로**: The Verge 발행 메타데이터와 Anthropic 도움말 본문을 대조했다. 도움말 web_fetch 연결 시간초과 후 공개 HTML 직접 읽기로 본문 확인. 공식 공지의 dateModified는 발행일로 쓰지 않았다. 인용 첫 문장은 The Verge, 나머지는 공식 도움말이다. HN 53점은 반응 가점 없음.
- **중요도 산정**: 기본 1 + major-media 1 + 독립 출처 2개에 따른 1 + 반응 0 = 3.
- **해석 범위**: 한국어 번역은 핵심 내용의 요약 번역이다. 기술 의미·업계 영향은 수집자의 분석이며 발표자의 검증 결과가 아니다.
