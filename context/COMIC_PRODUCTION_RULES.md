# 만화 제작 입력 규칙 — 2026-12-02 GitHub 검토 반영

적용: 뉴스·저녁 그림책의 장면 기획, 미래예측 순차 만화. 생성 전 입력 규칙이며 사후 품질 검수나 재생성 게이트가 아니다.

## 검토한 원본과 판단
- [CLE2 논문 만화](https://github.com/Daegu-Agent-Crew/creative-loop-engineering2/blob/5b250c50c1c2c1f14755eac96d8eb7852140917d/research/auto-trading-paper-daily/2026-12-02/comic.html): 대사와 근거 설명을 분리하고 모바일 1열 읽기를 제공한다. 그러나 `.bubble`이 `.art` 밖 `figcaption`에 있어 그림 안 말풍선은 아니다. 이를 완성된 말풍선 구현 사례로 소개하지 않는다.
- [패널 생성 플레이북](https://github.com/Daegu-Agent-Crew/creative-loop-engineering2/blob/5b250c50c1c2c1f14755eac96d8eb7852140917d/tasks/CLE2-7/three-body-comic-studio/docs/IMAGE-GENERATION-PLAYBOOK.md): 장면/목적/인물·감정/카메라/스타일/제약을 분리하는 입력 구조를 채택한다. A/B 이미지 생성·품질 재시도는 채택하지 않는다.
- [논문 만화 검사기](https://github.com/Daegu-Agent-Crew/creative-loop-engineering2/blob/5b250c50c1c2c1f14755eac96d8eb7852140917d/scripts/validate-paper-comic.mjs): 6컷·자산 존재 확인은 구조 검사일 뿐 외형·말풍선·가독성 검증이 아니다. 특정 숫자(55.34 등)와 '확신도'를 하드코딩한 검사를 일반 만화 제작에 복사하지 않는다.
- 확인한 기본 브랜치 HEAD: 위 커밋. 검토 시 열린 PR 목록에도 관련 개선 PR은 없었다. 미공개 작업 존재 여부는 알 수 없다.

## 1. 캐릭터 고정 범위
- 뉴스/저녁: 틈새 탐사대를 날짜에 걸쳐 유지한다.
- 미래편: 매일 새 팀을 개발하되 **그날의 모든 컷·시점·A/B 분기에서는 동일 시트**를 사용한다. 모미·포루를 향후 매일 고정하라는 의미가 아니다.
- 날짜별 기획에 캐릭터 ID, 시트 경로·버전, 고정 얼굴/체형/색, 실제 도구 참조 경로를 기록한다. 파일 경로나 해시는 입력 추적용이지 외형 일관성의 증명이 아니다.
- 새 원화는 허용한다. 새 장면 때문에 얼굴·신체를 재설계하지 않는다. 시트의 정면 포즈나 배경을 장면마다 복제하지 않는다.

## 2. 컷/구역별 입력 템플릿
날짜별 예측문 또는 뉴스 장면 파일에 다음 항목을 매 컷/구역 작성하고 **최종 이미지 프롬프트에도 전달**한다.

```text
panel_id:
time_badge: 현재/3개월/6개월/1년/5년 + 실제 달력 날짜 (미래편)
scene_and_goal: 장소와 인물이 원하는 것
cast_and_emotion: 캐릭터 ID, 감정과 직전 컷 대비 변화
visible_action_and_result: 무엇을 만지고 움직이며 어떤 결과가 생기는가
camera: 원경/중경/얼굴·손 클로즈업
speech: 화자 ID + 정확한 한국어 대사 (1~2개)
speech_space: 컷 내부 위치, 꼬리가 가리킬 화자, 읽는 순서
protected_space: 얼굴·손·핵심 행동을 덮지 않을 영역
narration: 변화 + 원인 + 조건/한계 (미래편 각 시점 필수)
evidence: 출처 URL/해당 표·그림 또는 record, 보도/해석/예측 구분
```

## 3. 말풍선과 정보 전달
- 대사는 **그림 컷 안의 실제 말풍선과 화자를 향한 꼬리**로 표현한다. 컷 아래 인용문, 별도 설명문, 간판만으로 대사를 대체하지 않는다.
- 대사에는 욕구·오해·선택·반응, 별도 해설 상자에는 근거·원인·조건을 넣는다. 설명을 캐릭터가 모두 낭독하지 않는다.
- 대사 1~2개, 각 2~3줄을 기획 출발점으로 삼되 의미를 지우거나 글자를 작게 줄여 맞추지 않는다. 긴 해설은 영역 확대 또는 컷 분리로 해결한다.
- 시간 배지→대사→해설 순서가 읽히도록 여백을 먼저 확보한다. 미래편의 네 시점 및 조건부 표시를 유지한다.
- 독립과 동시 발생 불가, 관측 0회와 미래 위험 0%, 낮은 오류율과 안전 보장 등을 같은 뜻으로 단순화하지 않는다. 근거 없는 확신도 %를 만들지 않는다.

## 4. 생성기에 넣는 공통 지시
```text
Use the actual attached character sheet for identity, not just written names.
Follow each panel's scene, goal, emotion, visible action and consequence, camera and exact copy.
Render dialogue INSIDE the illustrated panel as speech balloons with tails pointing to the correct speaker.
A quotation below the image is NOT a speech balloon. Keep narrator explanations separate from dialogue.
Reserve clear balloon and caption space in the composition before drawing. Do not cover faces, hands or causal actions.
Keep time badges, speaker order and conditional statements readable. Reduce decoration before reducing essential information.
Do not confuse fictional visual metaphors with source evidence or invent confidence percentages.
```

## 5. 현재 적용과 별도 조판의 경계
현재 출력은 참조 기반 PNG 생성이다. 위 규칙을 생성 입력에 적용한다. HTML/SVG 조판기가 구현됐다고 보고하지 않는다.
향후 편집 가능한 웹 만화를 구현할 때는 무문자 원화 + HTML 한국어 대사 + SVG 꼬리로 분리하고, 컷별 이미지와 정규화 좌표를 사용한다. 현재 2×3 배경 스프라이트를 임의 원화에 적용하지 않는다. 웹 읽기용 글자는 모바일 16px 이상을 시작 기준으로 한다(PNG에 CSS px 기준을 그대로 보장하지 않는다).
사용자 '검수 제외' 유지: 정기 육안/비전/OCR/QC_PASS/품질 재생성 추가 없음. 파일·업로드 확인과 입력 기록은 유지. 오늘 기존 그림책의 자동 재생성도 하지 않는다.
