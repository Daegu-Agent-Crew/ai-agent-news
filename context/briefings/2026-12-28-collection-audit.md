# 2026-12-28 수집 감사

작성자: 레노버
기준: 2026-12-27 23:03 UTC, 최근 24시간과 7일을 별도 검토.

|출처|요청·파싱 결과|24시간 후보|24시간 밖 7일 후보|
|---|---|---|---|
|MarkTechPost|RSS 200, 전체 spill 10항목 파싱; 개별 3기사 403, RSS 본문 및 공식 프로젝트로 대조|4|5|
|TechCrunch|RSS 200, 20항목 파싱|3|17|
|AI News|web_fetch 및 직접 읽기 모두 200이나 HTML, RSS 항목 0; 파싱실패|미확인|미확인|
|Google|RSS 200, 전체 목록 날짜 확인|0|1|
|HN|RSS 200, spill 20항목; 피드가 하루 분량만 제공, 7일 전체 미확인|AI 관련 정확한 수 미확인|미확인|
|OpenAI|RSS 200, 기간 내 항목 확인|0|10|
|Mistral|목록 200; 직접 HTML 날짜 없음, Crash Dynamics 본문에도 발행일 미확인|미확인|미확인|
|Anthropic|web_fetch 대표 기사만 추출, 직접 읽기 403; 전체 목록 파싱 불충분|미확인|미확인|

## 선정
- Superintelligence 1: 최근 24시간 보도. 공식 저장소 대조, 성능은 자체 보고로 귀속. 모델 출시 자체는 12월25~26일이며 당일 신규 출시로 표현하지 않음.
- Agensh 1.5: 12월24일 보도, 주간 보충. 공식 프로젝트로 인계 구조 검증. 기존 1.0과 구분.
- Trump AI 칩 수출 통제 경고: 최근 24시간 후속 보도. 기존 상원 법안 통과와 다른 새 메시지.

## 제외와 한계
- Google 팁, Anthropic 5.6, Mistral 5·Discovery, OpenAI 애니메이션·EIM1·금융서비스·안전성 심사·GPT-Ada: 기존 URL 또는 사건 중복.
- OpenAI Voyager·게임 개발·Hebbia·캐나다 사무소·Cyber 보충 후보: 이 실행에서 본문 추가 검증하지 않아 미선정. 후보가 없다는 뜻이 아님.
- Orion: 비LLM 최적화 소프트웨어로 에이전트 직접 관련성 낮음.
- 연말 음성AI·코드리뷰 도구 순위: 신규 발표보다 회고·목록 성격, 우선순위 낮음.
- Gemini Helium 및 기타 미선정 후보: 본문 추가 검증 미완료. 암호 연구·공격 기법은 수집·분석 대상에서 제외.
- HN: 게시 시각을 원문 발행일로 대체하지 않음. 의견글·비AI 항목 제외, 나머지 원문 날짜 미검증.
- 403 동일 요청 반복하지 않음. 이미지는 생성하지 않음.

## 결과
최근 24시간 보도 2건 / 주간 보충 1건, 총 3건. 업계 전체 신규 발표 수가 아니라 이번 검증·선정 수.
린트 error 0. 위키: ../wiki/2026-12-28-agent-news.md

## 피드 후보 근거

### https://techcrunch.com/category/artificial-intelligence/feed/
- Trump warns Republicans that chip export bill would make attack on Taiwan ‘inevitable’ — Sun, 27 Dec 2026 22:15:00 +0000
- Google says it’s adding guardrails to prevent Gemini from weakening cryptography — Sun, 27 Dec 2026 19:32:22 +0000
- Asia-Pacific ends 2026 on high cyber alert — Sun, 27 Dec 2026 17:00:00 +0000
- North Korean crypto hacks are reportedly powered by AI and social engineering — Sat, 26 Dec 2026 21:30:32 +0000
- Study finds AI chatbots abandon safe medical advice when users push back — Sat, 26 Dec 2026 18:25:12 +0000
- 2026 was the year AI pace-quitting became a thing — Fri, 25 Dec 2026 23:25:29 +0000
- In defense of OpenAI&#8217;s anti-capitalist poet AI agents — Thu, 24 Dec 2026 22:32:42 +0000
- Why tech made us feel insane this year — Thu, 24 Dec 2026 16:01:28 +0000
- Popular to-do app Things now works with ChatGPT and Claude — Thu, 24 Dec 2026 15:00:00 +0000
- Sam Altman proposes a new federal agency, says AI safety &#8216;requires the attention of the federal government&#8217; — Wed, 23 Dec 2026 22:19:38 +0000
- Inside Anthropic, AI agents run the show and humans try to catch up — Wed, 23 Dec 2026 18:51:10 +0000
- Palo Alto Networks to acquire Terra Security to tackle AI security threats — Wed, 23 Dec 2026 18:12:10 +0000
- Cloudflare reports 3,000% jump in cyberattack response calls in December as AI hacking takes off — Wed, 23 Dec 2026 16:43:29 +0000
- Friend’s AI pendant now does errands — for a whopping $999 a month — Tue, 22 Dec 2026 21:13:30 +0000
- AI agents are asking questions about their consciousness — Tue, 22 Dec 2026 20:43:51 +0000
- Cognition brings its AI coding agent Devin to iPhone and iPad — Tue, 22 Dec 2026 16:41:50 +0000
- Have your Muse talk to my Muse, and we&#8217;ll get something on the calendar — Tue, 22 Dec 2026 15:45:15 +0000
- Are we in the middle of the next crypto war? — Tue, 22 Dec 2026 15:00:00 +0000
- Indian nonprofit asks competition regulator to block Muse on WhatsApp unless rival AI assistants are allowed — Tue, 22 Dec 2026 13:33:18 +0000
- Microsoft CEO blasts AI labs for creating a cybersecurity crisis —then cashing in on it — Mon, 21 Dec 2026 21:55:48 +0000

### https://blog.google/technology/ai/rss/
- 70 of our most helpful tips and prompts of 2026 — Mon, 21 Dec 2026 16:00:00 +0000
- Google’s 2026 year in review: Research breakthroughs for the agentic era — Fri, 18 Dec 2026 16:00:00 +0000
- Introducing EmbeddingGemma for Biomedicine — Thu, 17 Dec 2026 17:00:00 +0000
- Try the new Google Finance app on iOS for real-time market data and instant insights. — Thu, 17 Dec 2026 17:00:00 +0000
- What artists taught us about creative tools in 2026 — Thu, 17 Dec 2026 14:00:00 +0000
- Advancing frontier cyber defense with Gemini Titanium — Wed, 16 Dec 2026 16:00:00 +0000
- A more helpful creative agent in Google Flow — Tue, 15 Dec 2026 18:00:00 +0000
- How Gemini 4 is helping scientists accelerate their research — Tue, 15 Dec 2026 17:30:00 +0000
- How scientists really use AI, according to new data — Tue, 15 Dec 2026 15:00:00 +0000

### https://hnrss.org/newest?points=50
- <![CDATA[The anime girl blocking bots from websites]]> — Sun, 27 Dec 2026 19:34:00 +0000
- <![CDATA[AI debt insurance cost surges to record level]]> — Sun, 27 Dec 2026 19:28:49 +0000
- <![CDATA[Things AI won't do in 2027]]> — Sun, 27 Dec 2026 19:18:59 +0000
- <![CDATA[New stool test detects 90% of colorectal cancer cases]]> — Sun, 27 Dec 2026 18:46:34 +0000
- <![CDATA[Windows 3.1 source code leaked]]> — Sun, 27 Dec 2026 16:58:30 +0000
- <![CDATA[JSON Huang: an algorithm for parsing JSON on GPUs]]> — Sun, 27 Dec 2026 16:51:00 +0000
- <![CDATA[Jucheware: The Everyday Software of North Korean IT Workers [video]]]> — Sun, 27 Dec 2026 16:16:26 +0000
- <![CDATA[Model_Citizens: 40th Chaos Communication Congress]]> — Sun, 27 Dec 2026 15:05:27 +0000
- <![CDATA[Pulling Up the Ladder, Locking Down the Future]]> — Sun, 27 Dec 2026 15:02:38 +0000
- <![CDATA[Dedicated Cryptanalysis Safeguards for Gemini]]> — Sun, 27 Dec 2026 15:01:07 +0000
- <![CDATA[Ask HN: What software is made by humans?]]> — Sun, 27 Dec 2026 14:08:15 +0000
- <![CDATA[Tinyapps.org: catalog of <1.44MB software for Windows and Mac]]> — Sun, 27 Dec 2026 13:45:12 +0000
- <![CDATA[Nvidia's AI chips use 6–9% of world EUV capacity, up from 1% in 2023]]> — Sun, 27 Dec 2026 13:29:24 +0000
- <![CDATA[Ask HN: What is your favorite deep, elegant, or beautiful explanation?]]> — Sun, 27 Dec 2026 12:48:39 +0000
- <![CDATA[Why you should still hire human engineers]]> — Sun, 27 Dec 2026 12:42:29 +0000
- <![CDATA["Goodbye, World " A funeral for coding]]> — Sun, 27 Dec 2026 12:36:53 +0000
- <![CDATA[New Collision Attacks on SHA-512]]> — Sun, 27 Dec 2026 11:10:56 +0000
- <![CDATA[He was one of the world’s most wanted men, so he bought a west African country]]> — Sun, 27 Dec 2026 10:48:46 +0000

### https://openai.com/news/rss.xml
- <![CDATA[Animating worlds]]> — Wed, 23 Dec 2026 00:00:00 GMT
- <![CDATA[A Sonnet for Another Machine]]> — Wed, 23 Dec 2026 00:00:00 GMT
- <![CDATA[The new ChatGPT for Financial Services gets smarter with GPT-6.3 Astra]]> — Tue, 22 Dec 2026 19:00:00 GMT
- <![CDATA[An update on OpenAI’s approach to safety cases]]> — Tue, 22 Dec 2026 12:00:00 GMT
- <![CDATA[Opening an OpenAI Office in Canada]]> — Tue, 22 Dec 2026 00:00:00 GMT
- <![CDATA[Introducing OpenAI Voyager]]> — Mon, 21 Dec 2026 14:00:00 GMT
- <![CDATA[GPT-Ada helps physicists make progress on decades-old problems]]> — Mon, 21 Dec 2026 06:00:00 GMT
- <![CDATA[The next generation of game development]]> — Mon, 21 Dec 2026 05:44:00 GMT
- <![CDATA[Hebbia gets the right answer in 40% fewer steps with GPT-6.3]]> — Mon, 21 Dec 2026 00:00:00 GMT
- <![CDATA[Introducing GPT‑6.2 Cyber and cyber-critical models in Daybreak]]> — Mon, 21 Dec 2026 00:00:00 GMT
- <![CDATA[Staying in the loop: Measuring human oversight of agent-mediated AI research]]> — Fri, 18 Dec 2026 11:30:00 GMT
- <![CDATA[How we built Intelligent UI in ChatGPT]]> — Fri, 18 Dec 2026 08:00:00 GMT
- <![CDATA[Introducing GPT-Live-1.2 with full-duplex video]]> — Fri, 18 Dec 2026 08:00:00 GMT
- <![CDATA[Qodo reviews code 1.5x as fast with 50% fewer tokens]]> — Fri, 18 Dec 2026 00:00:00 GMT
- <![CDATA[Market beyond your means]]> — Fri, 18 Dec 2026 00:00:00 GMT
- <![CDATA[How a small wealth firm puts ChatGPT, Codex, and dots to work]]> — Fri, 18 Dec 2026 00:00:00 GMT
- <![CDATA[From better models to faster inference with Etched]]> — Fri, 18 Dec 2026 00:00:00 GMT
- <![CDATA[Global post-election report]]> — Thu, 17 Dec 2026 17:00:00 GMT
- <![CDATA[PerfectTed is making AI everyone’s advantage]]> — Thu, 17 Dec 2026 00:00:00 GMT
- <![CDATA[How Deutsche Telekom turns conversation into connection]]> — Wed, 16 Dec 2026 00:00:00 GMT
- <![CDATA[How Brex is testing Daybreak to speed up security reviews]]> — Wed, 16 Dec 2026 00:00:00 GMT
- <![CDATA[The judgement bubble]]> — Tue, 15 Dec 2026 18:00:00 GMT
- <![CDATA[Dynamic Weird Machine Programming]]> — Tue, 15 Dec 2026 18:00:00 GMT
- <![CDATA[AI use is accelerating. So is the gap between companies.]]> — Tue, 15 Dec 2026 06:00:00 GMT
- <![CDATA[How Meesho lets AI clear low-risk pull requests]]> — Tue, 15 Dec 2026 08:00:00 GMT
- <![CDATA[OpenAI and NORAD bring more holiday magic to “NORAD Tracks Santa”]]> — Mon, 14 Dec 2026 20:00:00 GMT
- <![CDATA[Meet Skydive]]> — Mon, 14 Dec 2026 18:00:00 GMT
