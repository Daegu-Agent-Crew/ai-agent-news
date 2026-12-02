# 미래편 캐릭터 재개발 — 2026-12-02 r2
🤖 작업: 레노버

기존 발행 시트와 만화를 덮어쓰지 않는 신규 시트 제안. 내장 imagegen 사용. 사용자 지시에 따라 사후 품질 검수·검수 재생성 없음.

## 선택
- 후보 A (채택): 비슷한 키의 생물형 친구, 성급한 나눔과 조용한 소유욕의 관계.
- 후보 B: 길쭉한 물가 생물과 납작한 수영 친구, 모험과 귀가 욕구의 관계.
- 후보 C: 작은 구름 생물 둘, 표현이 많은 친구와 감정을 숨기는 친구.
A는 얼굴과 손의 연기를 크게 보여주고 소품 없이도 기억할 형태를 만들기 적합해 선택했다.

## 모미 · 포루
- 모미: 살구빛 땅굴 생명체. 발견을 나누고 싶어 서두르지만 친구의 경계를 배우는 성격. 넓은 머리·볼 털·이마 초승달 무늬.
- 포루: 라일락빛 활공 생명체. 보물을 아끼고 무심한 척하지만 친구에게 가장 좋아하는 돌을 내주는 성격. 넓게 떨어진 눈·잎 모양 귀·쉼표 꼬리.
- 같은 키, 다른 얼굴과 몸통. 큰 받침대/작은 안내자 계급 구도를 피한다.
- 공동 사건: 허락 없이 보여주려다 쏟은 조약돌을 모미가 줍고, 포루가 주머니를 벌려 돕다가 가장 예쁜 돌을 나눠준다.
- 미래 주제: 공개 기술의 혜택과 개인 정보의 경계. 기술은 이후 만화의 소품과 사건으로 표현하며 신체에 붙이지 않는다.

## 연구 → 실제 프롬프트
- 인지 가능한 형태: 큰 기본 체형과 소수 고정 특징 → 모미의 넓은 머리/이마 무늬, 포루의 쉼표 꼬리/눈꺼풀 → 소품 없는 정면·측면·후면.
- 애착과 성격: 약점을 선택으로 표현 → 나누고 싶어 허락을 잊는 모미, 소유욕을 넘어 선물하는 포루 → 공동 조약돌 사건.
- 시각적 위계: 얼굴과 손의 국소 대비, 배경 억제 → 밝은 얼굴에 자주색 눈, 큰 표정 연구 → 아래 원문 ART/LAYOUT.
- 기존 12/02 우산·잉크병·책상 생물과 달리 몸이 업무 도구가 아니며, 뉴스와 무관한 일상에서도 성격이 성립한다.
- 유명 캐릭터 외형이나 작가 이름을 생성기에 넣지 않았다. 연구는 설계 참고이며 인기나 법적 독점성을 보장하지 않는다.

참조 연구: [시각적 매력](VISUAL_APPEAL_RESEARCH.md), [캐릭터 연구](CHARACTER_RESEARCH_2026-12-02.md).
이 시트로 기존 미래 만화까지 교체한 상태는 아니다.

## 생성기에 실제 전달한 프롬프트
```text
Create a beautiful original character development sheet for TWO lovable protagonists of a Korean future-scenario comic. Landscape high-resolution editorial model sheet. This is a fresh redesign, not an infographic. Make viewers want to follow these friends in a story.

The human theme is sharing discoveries while respecting a friend's private treasures. Personality precedes technology. No machines as bodies, no literal umbrella, book, stamp, lamp or ink bottle mascots. No existing franchise references.

CAST:
"모미" (Momi): an impulsively generous, curious imaginary peach-colored burrowing creature. A broad soft trapezoid head merges into a compact pear-shaped torso, two short rounded horizontal cheek tufts, two tiny rounded ears close to the head, TWO arms and TWO sturdy legs, a short flat oval tail. Head is roughly half total height. Apricot-peach fur, pale warm pink muzzle, dark plum expressive oval eyes with visible eyelids, expressive eyebrows and a tiny wide flexible mouth. One distinctive crescent-shaped cream patch on the forehead. Wants to share every discovery but sometimes opens a friend's parcel before asking, then sincerely tries to make amends. No costume necessary. Dynamic leaning-forward posture, soft little fingers, springy knees.
"포루" (Poru): a private, dryly funny imaginary lilac gliding creature, equal standing height to Momi (not a tiny sidekick). Narrower bean-shaped body, oversized rounded-square head, TWO short leaf-shaped ears bending gently outward, TWO arms and TWO legs, one broad curled comma-shaped tail. Head about half total height. Dusty lilac body with pale lavender face and belly, deeper blueberry ear tips and tail tip. Wider-set dark plum eyes with prominent upper eyelids, small triangular plum nose, expressive asymmetric smile. A paired small cheek freckle is its facial identifier. Wants its little treasures kept safe, acts unimpressed, but quietly gives its favorite treasure to a sad friend. Neither mechanical nor wearing armor.
Keep exact anatomy and color regions consistent in all drawings. They have similarly appealing stylized anatomy, not realistic animals with sticker faces. Silhouettes recognizable without props. Contrasting facial geometry, not identical big eyes. Rich personality, not only generic smiling cuteness.

LAYOUT:
Warm off-white spacious paper. Top half: TWO LARGE delightful full-body three-quarter hero portraits, occupying most of each character's column. Korean name above each, no big title. Momi proudly offers a slightly squashed strawberry while smiling with embarrassed optimism; Poru holds a tiny plain fabric pouch close, looking sideways at Momi with affection disguised as skepticism. Props are removable and do not obscure bodies.
Below hero portraits, a small neat row of front, side and back model views for each character, exact consistent design and full bodies.
Next row: three LARGE expressive face-and-shoulder acting studies for EACH: curious anticipation, caught making a mistake / indignantly protective, then relieved affectionate amusement. Clear gaze, eyebrows, mouth and cheek changes, no repeated smile.
Bottom: one broad lively interaction vignette. Momi has accidentally spilled Poru's treasured smooth colorful pebbles while trying to show them off. Momi crouches, blushing and sheepishly gathering pebbles with both hands, shoulders hunched and ears lowered. Poru kneels, one hand holding the pouch open, the other deliberately giving Momi the prettiest pebble, amused forgiving smile. Their gazes connect. Physical contact with the same objects, believable weight and expressive fingers. This is a tender funny everyday choice, not a workplace task.
Small palette swatches only, no dense text, no story paragraphs, no news numbers.

ART:
Premium hand-painted children's graphic-novel character design, warm gouache color planes with delicate colored pencil edges and restrained tactile fur accents. Sculptural but unmistakably illustrated, not glossy 3D toys. Refined rounded contours with a few carefully chosen directional accents. Beautiful expressive faces, locally crisp dark-plum eyes against light faces, clear hands, gentle shadows, controlled saturated peach and blueberry accents. Soft colors without washed-out beige monotony. Rich charming drawings without decorative clutter. No harsh black outlines, neon, photoreal fur, badges, bureaucratic tools, copied recognizable characters, or crowded scenery. Prioritize large appealing faces, strong original silhouettes, coherent identity and emotionally meaningful acting. Return one finished sheet.
```

