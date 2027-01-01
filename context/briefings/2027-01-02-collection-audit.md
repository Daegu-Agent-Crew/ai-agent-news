# 2027-01-02 뉴스 수집 감사

- 작성자: 레노버
- 기준: 2027-01-02 08:00 KST / 2027-01-01 23:00 UTC
- 최근 24시간: 2026-12-31 23:00 UTC 이후. 주간 보충: 2026-12-25 23:00 UTC 이후부터 24시간 경계까지.
- 최종 신규 4건: 당일발표(최근 24시간 보도) 2건, 주간 보충 2건. 날짜는 기사 발행 시각으로 분류하며 제품 최초 발표일과 구분한다.
- 재실행 검사: 작업 시작 시 당일 record·명세·감사 없음. 기존 12월 기록과 URL/사건 중복 검색 완료. 당일 명세 합집합 4건.

## 출처별 경로와 후보

|출처|요청·파싱 상태|24시간 후보|24시간 밖 7일 보충 후보|
|---|---|---:|---:|
|MarkTechPost|web_fetch XML 및 공개 RSS 직접 XML 파싱 성공|2|8|
|TechCrunch|web_fetch XML 파싱 성공; 직접 읽기 실패(정확한 HTTP 상태 미보존), 성공 응답으로 비교|1|17|
|AI News|web_fetch 및 직접 읽기 HTTP 200이나 HTML로 전환, 기사 목록 파싱 실패|미확인|미확인|
|Google AI|web_fetch XML 및 공개 RSS 직접 XML 파싱 성공|0|3|
|HN|web_fetch XML 및 공개 RSS 직접 XML 파싱 성공; 제출 시각일 뿐 원문 발행일 아님|20|0|
|OpenAI|web_fetch XML 및 공개 RSS 직접 XML 파싱 성공|0|0|
|Mistral|공식 목록 HTML 링크·날짜 및 공식 /news/rss 대조 성공, 최신 12월 22일|0|0|
|Anthropic|web_fetch 목록 추출 불충분; 직접 HTML의 publishedOn 160개 확인, 최신 12월 22일|0|0|

후보 수는 관련성·중복 필터 전 기간 내 목록 항목 수다. HN 최근 피드 20건 모두 24시간 내여서 이 피드만으로 지난 7일 전체를 포괄하지 못한다. 주간 보충은 다른 지정 피드·공식 목록에서도 별도로 검토했다. Google의 기간 내 3건은 연말 회고·사용 팁이며 새 사건 우선순위에서 제외했다. Mistral 5의 본문은 읽었지만 RSS 12월 17일로 기간 밖이다.

## 본문 수집과 교차 확인

- MarkTechPost 기사 3개 web_fetch는 각각 403. 반복 요청하지 않고 공개 RSS content:encoded 전문을 직접 파싱했다.
- QwenCloud 공식 모델 페이지와 LSP 공식 프로젝트 본문에서 핵심 내용·수치 확인. 독립 재현 성공으로 표현하지 않았다.
- Sabi 공식 페이지는 날짜가 December 2026이며 본문 추출이 표제로 제한됨. MarkTechPost 보도일 1월 1일로 기록하고 교차 확인은 1로 유지.
- The Verge 발행 메타데이터 2027-01-01T16:56:47+00:00 확인. Anthropic Sift 공지는 web_fetch 연결 시간초과 후 공개 HTML 직접 읽기 성공. 전체 대화·API 요청/응답 제외 범위를 대조했다.
- AI News 피드는 정상 RSS로 확인되지 않았으므로 해당 소스에서 뉴스가 없다고 결론 내리지 않는다.

## 선정 및 게시

- 선정: Anthropic Sift 데이터 공유, Sabi Nimbus-1, Qwen-Audio-4, Latent Space Programming.
- 제외: 기존 SpannerCG·Qwen 이미지·TinyASR, 연말 회고·일반 사용 팁, 발행일 미확인 TRELLIS.3와 소셜 주장, 기간 밖 공식 발표.
- 최대 5건은 상한. 새 기사 4건을 근거 검증 후 기록. 위키: ../wiki/2027-01-02-agent-news.md.
- 이미지 생성 없음. 당일 합집합 명세만 작성. JSON 유효성, lint, 원격 게시·Pages 결과는 실행 결과로 별도 확인한다.


### MarkTechPost 기간 내 전체 목록

- Fri, 01 Jan 2027 13:30:39 +0000 · [Sabi Unveils Nimbus-1, a Non-Contact EEG Chip With 0.5 pF Input](https://www.marktechpost.com/2027/01/01/sabi-nimbus-1-non-contact-eeg-chip/) — 선정: 발행일과 본문 확인, 새 모델·연구 또는 개인정보 영향
- Fri, 01 Jan 2027 12:28:34 +0000 · [What Is a Distillation Attack? How It Works and Defenses](https://www.marktechpost.com/2027/01/01/what-is-a-distillation-attack/) — 미선정: 일반 해설·전망·회고 또는 상대적 우선순위가 낮음
- Thu, 31 Dec 2026 17:58:14 +0000 · [CMU’s Latent Space Programming Lifts MiniMax-H3 to 64.9% on Physics-IQ](https://www.marktechpost.com/2026/12/31/cmu-latent-space-programming-minimax-h3/) — 선정: 발행일과 본문 확인, 새 모델·연구 또는 개인정보 영향
- Thu, 31 Dec 2026 10:33:17 +0000 · [AI in 2027: What to Expect, and How We Got Here From 2020](https://www.marktechpost.com/2026/12/31/ai-in-2027/) — 미선정: 일반 해설·전망·회고 또는 상대적 우선순위가 낮음
- Thu, 31 Dec 2026 08:32:43 +0000 · [Alibaba Qwen Releases Qwen-Audio-4 Live, ASR and TTS Voice Models](https://www.marktechpost.com/2026/12/31/qwen-audio-4-live-asr-tts/) — 선정: 발행일과 본문 확인, 새 모델·연구 또는 개인정보 영향
- Wed, 30 Dec 2026 22:40:23 +0000 · [15 Best Agent Harnesses Compared: Same Model, Different Bill](https://www.marktechpost.com/2026/12/30/best-agent-harnesses-compared/) — 미선정: 일반 해설·전망·회고 또는 상대적 우선순위가 낮음
- Wed, 30 Dec 2026 18:15:29 +0000 · [Google Cloud Open-Sources SpannerCG, a Code Graph for Coding Agents](https://www.marktechpost.com/2026/12/30/google-cloud-spannercg-code-graph-ai-coding-agents/) — 제외: 기존 원문 URL/사건 중복
- Wed, 30 Dec 2026 10:56:04 +0000 · [What Is an Agent Harness? How It Works, What It Costs and Where It Fails](https://www.marktechpost.com/2026/12/30/what-is-an-agent-harness/) — 미선정: 일반 해설·전망·회고 또는 상대적 우선순위가 낮음
- Wed, 30 Dec 2026 10:43:15 +0000 · [Alibaba Qwen Releases Qwen-Image-3.5 for 100+ Round Image Editing](https://www.marktechpost.com/2026/12/30/alibaba-qwen-image-3-5-image-editing-model/) — 제외: 기존 원문 URL/사건 중복
- Tue, 29 Dec 2026 22:26:25 +0000 · [Telegram Releases TinyASR, a 34 MB Speech Recognition Model](https://www.marktechpost.com/2026/12/29/telegram-tinyasr-apache-2-on-device-speech-recognition/) — 제외: 기존 원문 URL/사건 중복

### TechCrunch 기간 내 전체 목록

- Fri, 01 Jan 2027 18:00:00 +0000 · [How to regain control of your feed if you’re sticking with social media](https://techcrunch.com/2027/01/01/social-medias-next-evolution-user-controlled-algorithms/) — 미선정: 일반 해설·전망·회고 또는 상대적 우선순위가 낮음
- Thu, 31 Dec 2026 19:27:58 +0000 · [AI is coming up with math that even experts find strange](https://techcrunch.com/2026/12/31/ai-is-coming-up-with-math-that-even-experts-find-strange/) — 미선정: 일반 해설·전망·회고 또는 상대적 우선순위가 낮음
- Thu, 31 Dec 2026 18:30:00 +0000 · [The AI graveyard: a running list of projects and startups that didn&#8217;t make it](https://techcrunch.com/2026/12/31/the-ai-graveyard-a-running-list-of-projects-and-startups-that-didnt-make-it/) — 미선정: 일반 해설·전망·회고 또는 상대적 우선순위가 낮음
- Wed, 30 Dec 2026 15:27:00 +0000 · [How to get the AI pop-ups in your Google Docs to go away](https://techcrunch.com/2026/12/30/how-to-turn-off-ai-in-your-google-docs/) — 미선정: 일반 해설·전망·회고 또는 상대적 우선순위가 낮음
- Wed, 30 Dec 2026 00:02:26 +0000 · [Meta has been selling a sunny story about AI, but in private, its chief AI officer painted a different picture](https://techcrunch.com/2026/12/29/meta-has-been-selling-a-sunny-story-about-ai-but-in-private-its-chief-ai-officer-painted-a-different-picture/) — 미선정: 일반 해설·전망·회고 또는 상대적 우선순위가 낮음
- Tue, 29 Dec 2026 23:23:56 +0000 · [We dug, we pestered, we published: our favorite scoops of 2026](https://techcrunch.com/2026/12/29/we-dug-we-pestered-we-published-our-favorite-scoops-of-2026/) — 미선정: 일반 해설·전망·회고 또는 상대적 우선순위가 낮음
- Tue, 29 Dec 2026 20:15:00 +0000 · [XPeng CEO says humanoid robots could become more profitable than its cars](https://techcrunch.com/2026/12/29/xpeng-ceo-says-humanoid-robots-could-become-more-profitable-than-its-cars/) — 제외: 기존 원문 URL/사건 중복
- Tue, 29 Dec 2026 16:05:00 +0000 · [Nvidia&#8217;s biggest startup bets since 2023, from AI labs to robots](https://techcrunch.com/2026/12/29/nvidias-ai-empire-a-look-at-its-top-startup-investments/) — 미선정: 일반 해설·전망·회고 또는 상대적 우선순위가 낮음
- Tue, 29 Dec 2026 15:45:00 +0000 · [AI will get cheaper to use, and pricier to build, in 2027](https://techcrunch.com/2026/12/29/ai-will-get-cheaper-to-use-and-pricier-to-build-in-2027/) — 제외: 기존 원문 URL/사건 중복
- Mon, 28 Dec 2026 22:30:28 +0000 · [AI&#8217;s gift to workers in 2027 could be more security holes to patch](https://techcrunch.com/2026/12/28/ais-gift-to-workers-in-2027-could-be-more-security-holes-to-patch/) — 제외: 기존 원문 URL/사건 중복
- Mon, 28 Dec 2026 21:27:00 +0000 · [Can a word-guessing game keep AI under control?](https://techcrunch.com/2026/12/28/openai-thinks-perplexity-could-help-put-a-speed-limit-on-ai-researchers-see-some-blind-spots/) — 미선정: 일반 해설·전망·회고 또는 상대적 우선순위가 낮음
- Mon, 28 Dec 2026 20:33:01 +0000 · [When OpenAI ships your roadmap: 5 lessons for AI founders in 2027](https://techcrunch.com/2026/12/28/when-openai-ships-your-roadmap-5-lessons-for-ai-founders-in-2027/) — 미선정: 일반 해설·전망·회고 또는 상대적 우선순위가 낮음
- Sun, 27 Dec 2026 22:15:00 +0000 · [Trump warns Republicans that chip export bill would make attack on Taiwan ‘inevitable’](https://techcrunch.com/2026/12/27/trump-warns-republicans-that-chip-export-bill-would-make-attack-on-taiwan-inevitable/) — 제외: 기존 원문 URL/사건 중복
- Sun, 27 Dec 2026 19:32:22 +0000 · [Google says it’s adding guardrails to prevent Gemini from weakening cryptography](https://techcrunch.com/2026/12/27/google-says-its-adding-guardrails-to-prevent-gemini-from-weakening-cryptography/) — 미선정: 일반 해설·전망·회고 또는 상대적 우선순위가 낮음
- Sun, 27 Dec 2026 17:00:00 +0000 · [Asia-Pacific ends 2026 on high cyber alert](https://techcrunch.com/2026/12/27/asia-pacific-ends-2026-on-high-cyber-alert/) — 미선정: 일반 해설·전망·회고 또는 상대적 우선순위가 낮음
- Sat, 26 Dec 2026 21:30:32 +0000 · [North Korean crypto hacks are reportedly powered by AI and social engineering](https://techcrunch.com/2026/12/26/north-korean-crypto-hacks-are-reportedly-powered-by-ai-and-social-engineering/) — 미선정: 일반 해설·전망·회고 또는 상대적 우선순위가 낮음
- Sat, 26 Dec 2026 18:25:12 +0000 · [Study finds AI chatbots abandon safe medical advice when users push back](https://techcrunch.com/2026/12/26/study-finds-ai-chatbots-abandon-safe-medical-advice-when-users-push-back/) — 제외: 기존 원문 URL/사건 중복
- Fri, 25 Dec 2026 23:25:29 +0000 · [2026 was the year AI pace-quitting became a thing](https://techcrunch.com/2026/12/25/2026-was-the-year-ai-pace-quitting-became-a-thing/) — 미선정: 일반 해설·전망·회고 또는 상대적 우선순위가 낮음

### Google AI 기간 내 전체 목록

- Tue, 29 Dec 2026 15:00:00 +0000 · [60 of our biggest announcements in 2026](https://blog.google/innovation-and-ai/technology/ai/google-announcements-recap-2026/) — 미선정: 일반 해설·전망·회고 또는 상대적 우선순위가 낮음
- Tue, 29 Dec 2026 15:00:00 +0000 · [The latest AI news we announced in December 2026](https://blog.google/innovation-and-ai/technology/ai/google-ai-updates-december-2026/) — 미선정: 일반 해설·전망·회고 또는 상대적 우선순위가 낮음
- Mon, 28 Dec 2026 16:00:00 +0000 · [6 ways to stick to your 2027 resolutions with Search](https://blog.google/products-and-platforms/products/search/new-years-resolutions-tips-2027/) — 미선정: 일반 해설·전망·회고 또는 상대적 우선순위가 낮음

### HN 기간 내 전체 목록

- Fri, 01 Jan 2027 20:54:03 +0000 · [Detecting speech without AI in just 18 KiB of C](https://arxiv.org/abs/2612.49265) — 제외: AI 관련성 낮음 또는 원문 발표일·본문의 추가 검증 부족
- Fri, 01 Jan 2027 20:14:16 +0000 · [The 1931 Joy of Cooking’s ePub is ready for your phone or e-reader](https://blog.archive.org/2027/01/01/the-1931-joy-of-cookings-epub-is-ready-for-your-phone-or-e-reader/) — 제외: AI 관련성 낮음 또는 원문 발표일·본문의 추가 검증 부족
- Fri, 01 Jan 2027 19:22:16 +0000 · [Tell HN: Cloudflare took our platform offline over one customer's phishing](https://news.ycombinator.com/item?id=51150910) — 제외: AI 관련성 낮음 또는 원문 발표일·본문의 추가 검증 부족
- Fri, 01 Jan 2027 18:48:35 +0000 · [Tell HN: Travis CI shutting down by July 2027](https://news.ycombinator.com/item?id=51150413) — 제외: AI 관련성 낮음 또는 원문 발표일·본문의 추가 검증 부족
- Fri, 01 Jan 2027 18:32:25 +0000 · [OoOpsie: watch a CPU run code out of order](https://ooopsie.dev/#program=sum-array) — 제외: AI 관련성 낮음 또는 원문 발표일·본문의 추가 검증 부족
- Fri, 01 Jan 2027 17:37:41 +0000 · [SpaceX takes ownership of all inputs to Grok](https://twitter.com/Senerman/status/2138786177440219534) — 제외: AI 관련성 낮음 또는 원문 발표일·본문의 추가 검증 부족
- Fri, 01 Jan 2027 17:20:37 +0000 · [Anthropic says it 'unintentionally' sent chat and location data to a third party](https://www.theverge.com/ai-artificial-intelligence/1063985/anthropic-claude-chat-location-data-sift) — 선정: 발행일과 본문 확인, 새 모델·연구 또는 개인정보 영향
- Fri, 01 Jan 2027 17:06:58 +0000 · [TRELLIS.3](https://microsoft.github.io/TRELLIS.3/) — 제외: 공식 기술 본문 확인, 실제 발행일 미확인; HN 제출일을 대체 사용하지 않음
- Fri, 01 Jan 2027 17:06:39 +0000 · [A list of disposable email domains](https://github.com/disposable-email-domains/disposable-email-domains) — 제외: AI 관련성 낮음 또는 원문 발표일·본문의 추가 검증 부족
- Fri, 01 Jan 2027 16:38:30 +0000 · [Newer Claude seems more willing to implement user tracking](https://www.lesswrong.com/posts/3YpwxujY8wJmrtRgo/newer-claude-seems-more-willing-to-implement-user-tracking) — 제외: AI 관련성 낮음 또는 원문 발표일·본문의 추가 검증 부족
- Fri, 01 Jan 2027 16:32:13 +0000 · [Chongqing on Cyberpunk 35mm](https://shellzine.net/chongqing-on-cyberpunk-35mm/) — 제외: AI 관련성 낮음 또는 원문 발표일·본문의 추가 검증 부족
- Fri, 01 Jan 2027 16:24:32 +0000 · [Crusader Kings III and AI Use](https://forum.paradoxplaza.com/forum/threads/crusader-kings-iii-and-ai-use.1954809/) — 제외: AI 관련성 낮음 또는 원문 발표일·본문의 추가 검증 부족
- Fri, 01 Jan 2027 16:00:09 +0000 · [Functor, Applicative, Monad](https://vitez.me/functor-applicative-monad) — 제외: AI 관련성 낮음 또는 원문 발표일·본문의 추가 검증 부족
- Fri, 01 Jan 2027 15:43:02 +0000 · [What if the bottleneck is software demand, not supply?](https://codemanship.wordpress.com/2027/01/01/what-if-the-bottleneck-is-software-demand-not-supply/) — 제외: AI 관련성 낮음 또는 원문 발표일·본문의 추가 검증 부족
- Fri, 01 Jan 2027 15:42:20 +0000 · [The frustrations of Show HN in the AI age](https://timjansen.id/p/feed/post/21) — 제외: AI 관련성 낮음 또는 원문 발표일·본문의 추가 검증 부족
- Fri, 01 Jan 2027 15:29:57 +0000 · [DINO.mp4: A tiny vision model compiled to H.264](https://github.com/dimentary/dino-mp4) — 제외: AI 관련성 낮음 또는 원문 발표일·본문의 추가 검증 부족
- Fri, 01 Jan 2027 15:11:12 +0000 · [We exposed customer account details on December 30](https://37signals.com/notice/2026-12-30/post-mortem) — 제외: AI 관련성 낮음 또는 원문 발표일·본문의 추가 검증 부족
- Fri, 01 Jan 2027 15:09:29 +0000 · [Public Domain Day 2027 in Literature](https://standardebooks.org/blog/public-domain-day-2027) — 제외: AI 관련성 낮음 또는 원문 발표일·본문의 추가 검증 부족
- Fri, 01 Jan 2027 15:04:49 +0000 · [Silicon Valley's obsession with AI looks a lot like religion (2024)](https://thereader.mitpress.mit.edu/silicon-valleys-obsession-with-ai-looks-a-lot-like-religion/) — 제외: 2024년 글 재등장, 원문 기간 밖
- Fri, 01 Jan 2027 13:29:19 +0000 · [Show HN: OoOpsie – Out-of-order pipeline simulator and interactive explorer](https://ooopsie.dev/) — 제외: AI 관련성 낮음 또는 원문 발표일·본문의 추가 검증 부족

### OpenAI 기간 내 전체 목록

