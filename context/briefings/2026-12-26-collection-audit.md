# 2026-12-26 수집 감사 — 레노버

기준 시각: 2026-12-26 08:02 KST. 24시간과 7일을 별도 비교. 최종 당일발표 0건, 주간보충 1건.

## 요청 경로
모든 지정 출처에 web_fetch 요청 후 공개 RSS 직접 읽기를 비교했다. TechCrunch는 web_fetch에서 RSS 20항목을 확인했으나 직접 읽기는 403. AI News는 직접 응답 XML 파싱 실패. Mistral은 목록 추출은 됐으나 날짜가 없어 기간 내 건수 미확인. Anthropic은 모델 소개만 추출되어 날짜별 목록 추출 실패. OpenAI 직접 RSS 1492항목, Google 20항목, MarkTechPost 10항목, HN 20항목 파싱.

## 선정·제외
OpenAI EIM-1 후속 연구를 공식 발행일 및 본문 확인으로 선정. Jev 1.16은 본문 12월16일과 메타12월24일 충돌로 제외. HN 게시 시각은 원문 발행일이 아니므로 날짜 검증 없는 프로젝트는 미선정. HN 일반 개발·우주·인사 글은 관련성 제외. Google 연말 팁 및 OpenAI 금융 업데이트 등은 URL 중복 제외. TechCrunch 같은 EIM-1 사건 논평은 중복 사건으로 미선정. 나머지 미검증 후보는 선정하지 않았으며 아래 후보 목록은 수집 완료 건수가 아니다. 전체 후보 본문 검증은 완료하지 못했으므로 업계 뉴스 부재로 해석하지 않는다.

## 직접 RSS 후보 및 상태
```json
[
  {
    "source": "https://www.marktechpost.com/feed/",
    "status": "parsed",
    "items": 10,
    "candidates": [
      {
        "title": "Microsoft Releases Agensh 1.5: 16 Coding Agents Beat 1 at Lower Cost",
        "url": "https://www.marktechpost.com/2026/12/24/microsoft-agensh-1-5-multi-agent-harness/",
        "date": "Thu, 24 Dec 2026 13:59:18 +0000",
        "window": "7d",
        "duplicate": false
      },
      {
        "title": "Google Releases Gemini Helium: 1M Context at $1.50/$7.50",
        "url": "https://www.marktechpost.com/2026/12/23/google-gemini-helium-release/",
        "date": "Thu, 24 Dec 2026 06:45:15 +0000",
        "window": "7d",
        "duplicate": false
      },
      {
        "title": "OpenAI Releases GPT-6.2 Cyber: 82.7% on ExploitBench Plus",
        "url": "https://www.marktechpost.com/2026/12/23/openai-gpt-6-2-cyber-release/",
        "date": "Thu, 24 Dec 2026 06:13:54 +0000",
        "window": "7d",
        "duplicate": false
      },
      {
        "title": "Prime Intellect Releases INTELLECT-4, a 284B Open-Weight Agent Model",
        "url": "https://www.marktechpost.com/2026/12/20/prime-intellect-intellect-4-release/",
        "date": "Mon, 21 Dec 2026 04:24:45 +0000",
        "window": "7d",
        "duplicate": true
      },
      {
        "title": "Best AI Agent Frameworks in 2026: LangGraph, OpenAI Agents SDK, Pydantic AI, Mastra",
        "url": "https://www.marktechpost.com/2026/12/20/best-ai-agent-frameworks/",
        "date": "Sun, 20 Dec 2026 15:20:41 +0000",
        "window": "7d",
        "duplicate": false
      },
      {
        "title": "Google Research Unveils Model Specializer for Agentic LLM Fine-Tuning",
        "url": "https://www.marktechpost.com/2026/12/19/oogle-research-model-specializer-agentic-llm-fine-tuning/",
        "date": "Sun, 20 Dec 2026 06:17:58 +0000",
        "window": "7d",
        "duplicate": false
      },
      {
        "title": "Mixture of Experts Explained: Why a 1.1T Model Only Uses 55B Parameters",
        "url": "https://www.marktechpost.com/2026/12/19/mixture-of-experts-explained/",
        "date": "Sat, 19 Dec 2026 19:11:05 +0000",
        "window": "7d",
        "duplicate": false
      },
      {
        "title": "Inworld AI Releases Realtime STT-1.5: 58 ms Speech-to-Text at $0.10 an Hour",
        "url": "https://www.marktechpost.com/2026/12/19/inworld-realtime-stt-1-5-speech-to-text/",
        "date": "Sat, 19 Dec 2026 18:34:00 +0000",
        "window": "7d",
        "duplicate": false
      },
      {
        "title": "Liquid AI’s ParaTTT Trains 7.3× Faster Than TTT-MLP With Stronger Recall",
        "url": "https://www.marktechpost.com/2026/12/19/liquid-ai-parattt-parallel-test-time-training/",
        "date": "Sat, 19 Dec 2026 09:26:59 +0000",
        "window": "7d",
        "duplicate": false
      },
      {
        "title": "Meta Releases Muse Realtime Voice: Speech-to-Speech Model at $0.02 per Minute",
        "url": "https://www.marktechpost.com/2026/12/18/meta-muse-realtime-voice-speech-to-speech/",
        "date": "Sat, 19 Dec 2026 01:33:27 +0000",
        "window": "7d",
        "duplicate": false
      }
    ]
  },
  {
    "source": "https://techcrunch.com/category/artificial-intelligence/feed/",
    "status": "HTTP Error 403: Forbidden"
  },
  {
    "source": "https://www.artificialintelligence-news.com/feed/",
    "status": "syntax error: line 1, column 0"
  },
  {
    "source": "https://blog.google/technology/ai/rss/",
    "status": "parsed",
    "items": 20,
    "candidates": [
      {
        "title": "70 of our most helpful tips and prompts of 2026",
        "url": "https://blog.google/innovation-and-ai/technology/ai/google-ai-tips-2026/",
        "date": "Mon, 21 Dec 2026 16:00:00 +0000",
        "window": "7d",
        "duplicate": true
      }
    ]
  },
  {
    "source": "https://hnrss.org/newest?points=50",
    "status": "parsed",
    "items": 20,
    "candidates": [
      {
        "title": "/visualize (open-source skill to visualize anything)",
        "url": "https://aaryan1524.github.io/Visualize/",
        "date": "Fri, 25 Dec 2026 21:11:10 +0000",
        "window": "24h",
        "duplicate": false
      },
      {
        "title": "Daedlock/hyperbox: Hyper fast email client. Linux, macOS and Windows",
        "url": "https://github.com/daedlock/hyperbox",
        "date": "Fri, 25 Dec 2026 20:26:59 +0000",
        "window": "24h",
        "duplicate": false
      },
      {
        "title": "I Built a Ruby Compiler",
        "url": "https://mpov.timmorgan.org/i-built-a-ruby-compiler-part-2/",
        "date": "Fri, 25 Dec 2026 20:05:39 +0000",
        "window": "24h",
        "duplicate": false
      },
      {
        "title": "Anthropic employee confirms Opus 5.6's paranoia about rules and guardrails",
        "url": "https://twitter.com/_sholtodouglas/status/2136543791209455758",
        "date": "Fri, 25 Dec 2026 19:58:31 +0000",
        "window": "24h",
        "duplicate": false
      },
      {
        "title": "Hy4.1 Flash",
        "url": "https://github.com/Tencent-Hunyuan/Hy4.1-flash",
        "date": "Fri, 25 Dec 2026 19:50:33 +0000",
        "window": "24h",
        "duplicate": false
      },
      {
        "title": "Jev 1.16",
        "url": "https://typesafe.ai/blog/jev-1-16",
        "date": "Fri, 25 Dec 2026 19:15:02 +0000",
        "window": "24h",
        "duplicate": false
      },
      {
        "title": "Astronauts conduct Christmas Eve spacewalk to repair ISS",
        "url": "https://www.washingtonpost.com/world/2026/12/24/astronauts-conduct-christmas-eve-spacewalk-repair-iss/",
        "date": "Fri, 25 Dec 2026 18:32:19 +0000",
        "window": "24h",
        "duplicate": false
      },
      {
        "title": "Challenging projects every programmer should try (2019)",
        "url": "https://austinhenley.com/blog/challengingprojects.html",
        "date": "Fri, 25 Dec 2026 18:26:27 +0000",
        "window": "24h",
        "duplicate": false
      },
      {
        "title": "Freenet 1.0",
        "url": "https://freenet.org/about/news/freenet-1-0/",
        "date": "Fri, 25 Dec 2026 18:01:56 +0000",
        "window": "24h",
        "duplicate": false
      },
      {
        "title": "Is Your API Latin or Mandarin?",
        "url": "https://truelathe.com/blog/is-your-API-Latin-or-Mandarin",
        "date": "Fri, 25 Dec 2026 17:56:10 +0000",
        "window": "24h",
        "duplicate": false
      },
      {
        "title": "Show HN: Rogue – Edit open-weight language models without using a refusal vector",
        "url": "https://github.com/italianconcerto/roguelm",
        "date": "Fri, 25 Dec 2026 17:48:18 +0000",
        "window": "24h",
        "duplicate": false
      },
      {
        "title": "Show HN: Kiri – macOS text editor with SSH, GB files, and live Markdown preview",
        "url": "https://github.com/ErikHellman/kiri/",
        "date": "Fri, 25 Dec 2026 17:15:56 +0000",
        "window": "24h",
        "duplicate": false
      },
      {
        "title": "Show HN: Rejigged - New Designs from Technic sets you already own",
        "url": "https://rejigged.app/",
        "date": "Fri, 25 Dec 2026 16:49:28 +0000",
        "window": "24h",
        "duplicate": false
      },
      {
        "title": "I think I suffer from what I'd call AGI nihilism",
        "url": "https://twitter.com/nicbstme/status/2135928039590805633",
        "date": "Fri, 25 Dec 2026 16:47:52 +0000",
        "window": "24h",
        "duplicate": false
      },
      {
        "title": "Ask HN: Christmas HN Edition?",
        "url": "https://news.ycombinator.com/item?id=51050983",
        "date": "Fri, 25 Dec 2026 16:21:43 +0000",
        "window": "24h",
        "duplicate": false
      },
      {
        "title": "AI Is an Anti-Tool",
        "url": "https://jairajdevadiga.com/ai-is-an-anti-tool/",
        "date": "Fri, 25 Dec 2026 16:21:01 +0000",
        "window": "24h",
        "duplicate": false
      },
      {
        "title": "Inference Cooperative",
        "url": "https://docs.inference.coop/",
        "date": "Fri, 25 Dec 2026 15:49:54 +0000",
        "window": "24h",
        "duplicate": false
      },
      {
        "title": "Ask HN: Does Anthropic use opted-out Claude traces to build RL environments?",
        "url": "https://news.ycombinator.com/item?id=51050528",
        "date": "Fri, 25 Dec 2026 15:34:21 +0000",
        "window": "24h",
        "duplicate": false
      },
      {
        "title": "Ask HN: Cyberattacks and data breaches – what do you do?",
        "url": "https://news.ycombinator.com/item?id=51050386",
        "date": "Fri, 25 Dec 2026 15:19:36 +0000",
        "window": "24h",
        "duplicate": false
      },
      {
        "title": "The Grug Brained AI-Developer: An LLM Appendix (2025)",
        "url": "https://blog.remote-mcp.com/p/the-grug-brained-ai-developer-an-e3a",
        "date": "Fri, 25 Dec 2026 14:59:14 +0000",
        "window": "24h",
        "duplicate": false
      }
    ]
  },
  {
    "source": "https://mistral.ai/news/",
    "status": "not well-formed (invalid token): line 1, column 83"
  },
  {
    "source": "https://openai.com/news/rss.xml",
    "status": "parsed",
    "items": 1492,
    "candidates": [
      {
        "title": "Animating worlds",
        "url": "https://openai.com/index/animating-worlds",
        "date": "Wed, 23 Dec 2026 00:00:00 GMT",
        "window": "7d",
        "duplicate": true
      },
      {
        "title": "A Sonnet for Another Machine",
        "url": "https://openai.com/index/surprising-agent-behavior-in-eim1",
        "date": "Wed, 23 Dec 2026 00:00:00 GMT",
        "window": "7d",
        "duplicate": false
      },
      {
        "title": "The new ChatGPT for Financial Services gets smarter with GPT-6.3 Astra",
        "url": "https://openai.com/index/chatgpt-financial-services-updates",
        "date": "Tue, 22 Dec 2026 19:00:00 GMT",
        "window": "7d",
        "duplicate": true
      },
      {
        "title": "An update on OpenAI’s approach to safety cases",
        "url": "https://openai.com/index/openai-safety-cases-update",
        "date": "Tue, 22 Dec 2026 12:00:00 GMT",
        "window": "7d",
        "duplicate": true
      },
      {
        "title": "Opening an OpenAI Office in Canada",
        "url": "https://openai.com/index/opening-an-openai-office-in-canada",
        "date": "Tue, 22 Dec 2026 00:00:00 GMT",
        "window": "7d",
        "duplicate": false
      },
      {
        "title": "Introducing OpenAI Voyager",
        "url": "https://openai.com/index/voyager",
        "date": "Mon, 21 Dec 2026 14:00:00 GMT",
        "window": "7d",
        "duplicate": false
      },
      {
        "title": "GPT-Ada helps physicists make progress on decades-old problems",
        "url": "https://openai.com/index/gpt-ada-physics",
        "date": "Mon, 21 Dec 2026 06:00:00 GMT",
        "window": "7d",
        "duplicate": true
      },
      {
        "title": "The next generation of game development",
        "url": "https://openai.com/index/next-generation-game-development",
        "date": "Mon, 21 Dec 2026 05:44:00 GMT",
        "window": "7d",
        "duplicate": false
      },
      {
        "title": "Hebbia gets the right answer in 40% fewer steps with GPT-6.3",
        "url": "https://openai.com/business/customer-stories/hebbia-gpt-6-3-astra",
        "date": "Mon, 21 Dec 2026 00:00:00 GMT",
        "window": "7d",
        "duplicate": false
      },
      {
        "title": "Introducing GPT‑6.2 Cyber and cyber-critical models in Daybreak",
        "url": "https://openai.com/index/introducing-gpt-6-2-cyber",
        "date": "Mon, 21 Dec 2026 00:00:00 GMT",
        "window": "7d",
        "duplicate": false
      }
    ]
  },
  {
    "source": "https://www.anthropic.com/news",
    "status": "no items",
    "items": 0,
    "candidates": []
  }
]
```
