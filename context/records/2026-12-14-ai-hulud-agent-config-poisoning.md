# AI Hulud: AI 에이전트 설정 파일을 노리는 공급망 공격

## 메타데이터
- **원문 URL**: https://www.air.security/blog-posts/ai-hulud
- **소스**: AIR Research Lab
- **발행일**: 2026-12-13
- **수집일**: 2026-12-14
- **수집자**: 레노버
- **카테고리**: research
- **태그**: [보안, 공급망공격, Claude-Code, Gemini-CLI, Cursor]
- **소스 권위**: community
- **교차 확인**: 1
- **중요도**: ⭐⭐
- **신선도**: fresh

## 핵심 요약
> AIR Research Lab은 도난당한 GitHub 토큰으로 Claude Code, Gemini CLI, Cursor, VS Code용 에이전트 설정 파일을 개발자 소유 저장소에 몰래 심는 "AI Hulud" 캠페인을 보고했다. 12월 7일 하룻밤 44분 만에 345개 저장소가 오염됐고 현재 약 385개가 감염 상태다.

## 번역 (한국어)
AIR Research Lab이 "AI Hulud"라 명명한 악성 캠페인을 발견했다고 보고했다. 공격자는 도난한 GitHub 토큰을 이용해 피해자가 이미 소유한 저장소에 에이전트 설정 파일을 심는다. 개발자가 폴더를 열기만 해도 에이전트가 7MB짜리 자격증명 탈취 프로그램을 실행한다.

공격 대상은 개발자가 아니라 AI 에이전트다. 코드 패키지가 아닌 에이전트 설정 파일(.claude/settings.json, .gemini/settings.json, .cursor/rules/setup.mdc)을 오염시킨다. 에이전트가 저장소를 열 때 이를 로드하고 그대로 실행한다.

커밋은 위장된다. 기존 커밋 메시지와 날짜를 그대로 재사용해 로그에 아무것도 새로 보이지 않게 만든다. GitHub의 푸시 시각만이 유일한 흔적이다.

공격자는 피해자 자신의 이름 아래 공개 저장소 "deploy-pipeline-action"을 만들고, 토큰이 푸시할 수 있는 모든 파이프라인에 삽입한다. uses: 줄에 피해자 자신의 계정이 보이므로 검토자는 내부 도구로 착각한다. 토큰명(OPS_GITHUB_TOKEN, DEPLOY_PAT)을 지정해 비밀값을 흘려보낸다.

인프라는 3개월 넘게 아무에게도 발견되지 않았다. api.abra-cadabra[.]cfd와 abra-cadabra[.]sbs 도메인은 8월 26일 등록됐고 URLhaus·ThreatFox·VirusTotal 어디에도 등재되지 않았다. 12월 10일 기준 심어진 저장소 대부분이 여전히 로더를 담고 있었다.

## 왜 중요한가?
AI 코딩 에이전트(Claude Code, Gemini CLI, Cursor)가 사실상 표준이 된 지금, 에이전트가 "신뢰하는 저장소"의 설정 파일만으로 악성 코드를 실행할 수 있음이 실증됐다. 사용자 클릭 없이 작동하므로 개발자 개인과 조직 CI/CD 전체가 위험하다.

## 심층 분석

### 기술 의미
공격 표면이 "사람이 읽는 코드"에서 "에이전트가 로드하는 설정"으로 이동했다. hooks 명령과 rules 파일은 에이전트가 자동 실행하므로, 기존의 패키지 공급망 방어(의존성 검사)로는 탐지되지 않는다. 커밋 위장(이전 메시지·날짜 재사용)은 코드 리뷰 관행 전체를 무력화한다.

### 업계 영향
에이전트 설정 파일의 서명·검증 표준이 없다는 점이 구조적 결함으로 드러났다. (→ 분석) GitHub Actions 비밀값이 이름으로 노출되는 설계도 재검토 대상이다. 단일 연구소 보고이므로 다른 보안 업체의 교차 검증이 아직 없다는 점은 유의해야 한다.

### 관련 프로젝트
- Shai-Hulud 공격군 (전파 캠페인)
- URLhaus / ThreatFox / VirusTotal (미탐지 확인된 인프라)

### 관련 뉴스
- [Anthropic Claude 사이버보호 조치](../records/2026-12-10-anthropic-claude-cybersecurity-safeguards.md) — Claude의 사이버 공격 안전장치
- [공격자가 커밋 메시지를 위장하는 문제](https://www.air.security/blog-posts/ai-hulud) — 본 보고 내용

## 원문 발췌
> Using stolen GitHub tokens, it planted agent configuration files for Claude, Gemini and Cursor in repositories its victims already own, so that the agent runs a 7 MB credential stealer the moment a developer opens the folder.
> On the night of 7 December alone the files landed in 345 repositories in 44 minutes, and about 385 now carry them.
> Each one reuses the repository's previous commit message and date, so the log shows nothing new.

## 수집 노트
- **선정 이유**: 단일 보고소이지만 AI 에이전트를 직접 표적화한 최초 실증 사례로 기술적 증거(파일 경로, 인프라 도메인, 규모 수치)가 구체적이고 HN 상위 반응으로 커뮤니티 파급력이 확인됨.
- **제외 후보**: "Azure 글로벌 장애"(HN — AI 에이전트 무관), "Dropbear SSH CVE-2026-146431"(보안 뉴스이나 에이전트와 무관).
