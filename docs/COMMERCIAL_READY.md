# 상업용 안전 학습 세트 (COMMERCIAL READY)

- **생성**: 2026-12-16 · `tools/build_commercial_safe.py` 자동 생성(카탈로그 375종 + eval_only 110종 기준)
- **결과**: 안전 **132종** · 조건부 **112종** · 제외 **131종**
- **안전 세트 확인 용량**: **161.6TB** (FineWeb 계열 제외 시 33.6TB)
- **한국어 포함 데이터(안전)**: 22종 / 조건부 58종
- **안전 항목 중 벤치마크 성격**: 5종 — 라이선스는 안전하지만 학습보다 **평가**에 쓰는 것이 맞는 항목(홀드아웃 열에 분할 표기)
- 목록은 손으로 쓰지 않았습니다. 판정 규칙(R1~R7)은 내부 카탈로그의 `meta.rules`에, 항목별 판정 근거는 각 레코드의 `reason`에 있습니다(공개본에는 요약 표와 `datasets_catalog.json`만 포함).

> **공개본 안내**: 이 표는 내부 스크립트로 카탈로그 375종에서 자동 판정한 결과입니다. 판정 규칙과 항목별 근거는 같은 폴더의 `datasets_catalog.json`(각 레코드)에 있고, 생성 스크립트 자체는 공개본에 포함하지 않았습니다. 법률 자문이 아닙니다.

> **이 문서의 뜻**: '안전'은 **즉시 사전학습·파인튜닝에 넣어도 라이선스 위반이 없는 것**을 말합니다. 학습 금지(벤치마크)·비상업(NC)·변형금지(ND)·카피레프트(GPL)·미확인은 제외했고, 조건이 남아 있는 것은 '조건부'로 분리했습니다. 법률 자문이 아니므로 상업 출시 전 원문 확인이 필요합니다.

## 1. 판정 요약

| 구분 | 수 | 확인 용량 | 뜻 |
|---|---|---|---|
| 안전 (SAFE) | 132 | 161.6TB | 상업 이용 가능 라이선스 + 학습 금지 문구 없음 |
| 조건부 (CONDITIONAL) | 112 | 31.1TB | 승인·출처표시 외 추가 조건, 집계 라이선스, 부분 NC 등 |
| 제외 (EXCLUDED) | 131 | — | 아래 사유별 |

**제외 사유별**

| 사유 코드 | 수 | 설명 |
|---|---|---|
| `EVAL_ONLY` | 63 | eval_only.json의 exclusive — 벤치마크·학습 금지 명시 |
| `UNKNOWN` | 29 | 라이선스 미확인 |
| `LICENSE_RESTRICTED` | 27 | NC·ND·비상업·연구용 조항 |
| `EVAL_ENVIRONMENT` | 8 | 평가 실행 환경(과제 정의) — 학습 데이터 아님 |
| `COPYLEFT` | 3 | GPL·AGPL 등 카피레프트 |
| `TRAINING_BANNED` | 1 | 카탈로그 training에 평가 전용·학습 금지 표기 |

## 2. 즉시 투입 가능 (SAFE)

### A. 언어·일반 지식 — 22종 (147.5TB)

| 데이터셋 | 언어 | 규모 | 행 | 라이선스 | 홀드아웃 | 비고 | 링크 |
|---|---|---|---|---|---|---|---|
| FineWeb | 영어(en) | 108.2TB | 52,453,695,892 | ODC-BY 1.0 | — | — | [링크](https://huggingface.co/datasets/HuggingFaceFW/fineweb) |
| HPLT v2.0 cleaned (웹 문서 5,272,038,036행 · 191개 언어 · 14.9TB, CC0) | 다국어 191종(카드) — 유럽·중앙아시아·아프리카 저자원 언어 다수 | 14.9TB | 5,272,038,036 | CC0-1.0 (HF 카드 태그) | — | — | [링크](https://hplt-project.org/datasets/v2.0) |
| FineWeb-Edu | 영어(en) | 10.4TB | 3,496,736,741 | ODC-BY 1.0 | — | — | [링크](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu) |
| FineWeb-2 (다국어, kor_Hang 포함) | 한국어 포함 1,000개 이상 언어 변종 | 9.4TB 전체 · 한국어(kor_Hang) 105.8GB | 60,904,429 | ODC-BY 1.0 | — | — | [링크](https://huggingface.co/datasets/HuggingFaceFW/fineweb-2) |
| Dolma (영어 사전학습 3조 토큰 — 7개 원천, v1.7 4.5TB, OLMo 학습 재현 코퍼스) | 영어(en) — 단일 언어 | 4.5TB | — | ODC-BY 1.0 (카드 'Licensing Information') | — | — | [링크](https://allenai.github.io/dolma/) |
| Wikipedia (Hugging Face 미러) + 공식 Wikimedia Dumps | 한국어, 영어 포함 300개 이상 | 71.8GB 전체 | 6,407,814 | CC BY-SA 3.0 / GFDL (이중 라이선스) | — | — | [링크](https://huggingface.co/datasets/wikimedia/wikipedia) |
| BABILong (bAbI 사실을 장문에 숨긴 추론-속-건초더미, 0k~1M) | 영어(en) | 28.2GB | 25,000 | Apache-2.0 (GitHub booydar/babilong) | holdout: 평가 config 22×20 | — | [링크](https://github.com/booydar/babilong) |
| Maywell 한국어 합성 지시 데이터 (과목별 42 config·441만 행) | 한국어(ko) | 6.8GB | 4,417,219 | Apache-2.0 (HF 카드 태그) | — | — | [링크](https://huggingface.co/datasets/maywell/korean_textbooks) |
| LongCite-45k (장문 QA + 문장 단위 인용 39,695행) | 영어(en)·중국어(zh) | 5.7GB | 39,695 | Apache-2.0 (HF 카드 태그) | — | — | [링크](https://huggingface.co/datasets/zai-org/LongCite-45k) |
| NarrativeQA (책·영화 대본 전체를 읽고 답하는 QA) | 영어(en) | 3.4GB | 28,668 | Apache-2.0 (HF 카드 태그) | — | — | [링크](https://github.com/google-deepmind/narrativeqa) |
| UltraChat 200k | 영어(en) | 1.6GB | 515,311 | MIT | — | — | [링크](https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k) |
| Tulu 3 SFT Mixture | 영어 중심 다국어(일부 한국어 포함) | 1.4GB | 939,343 | ODC-BY 1.0 | — | — | [링크](https://huggingface.co/datasets/allenai/tulu-3-sft-mixture) |
| open-korean-instructions (한국어 지시·멀티턴 통합) | 한국어(ko) | 780.2MB | 375,159 | MIT (HF 카드) | — | — | [링크](https://huggingface.co/datasets/heegyu/open-korean-instructions) |
| Glaive Function Calling v2 | 영어(en) | 271.2MB | 112,960 | Apache-2.0 (HF 카드) | — | — | [링크](https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2) |
| KULLM v2 (KU650K 포함 한국어 지시 데이터) | 한국어(ko) | 264.1MB | 152,630 | Apache-2.0 | — | — | [링크](https://huggingface.co/datasets/nlpai-lab/kullm-v2) |
| Global-MMLU (문화 문항 포함 MMLU 42개 언어 601,734행) | 42개 언어 — 한국어(ko) 포함 | 198.9MB | 601,734 | Apache-2.0 (HF 카드 태그) | holdout: test 14,042 × 42언어 (dev 285는 few-shot 전용) | — | [링크](https://huggingface.co/datasets/CohereLabs/Global-MMLU) |
| Aya Dataset (사람이 직접 쓴 다국어 지시 204,112건 — 65개 언어, 주석자 인구통계 포함) | 다국어 65종 — 스와힐리어(swh)·암하라어(amh)·타갈로그어(tl)·벵골어(ben)·우르두어(urd) 등 저자원 언어 다수 포함 | 138.3MB | 205,568 | Apache-2.0 (HF 카드 태그·카드 'License: Apache 2.0') | — | — | [링크](https://cohere.com/research/aya) |
| xLAM Function Calling 60K (APIGen) | 영어(en) | 97.7MB | — | CC BY 4.0 (HF 카드) | — | — | [링크](https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k) |
| Hermes Function Calling v1 | 영어(en) | 66.8MB | 11,578 | Apache-2.0 (HF 카드) | — | — | [링크](https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1) |
| KLUE (Korean Language Understanding Evaluation) | 한국어(ko) | 62.3MB | 205,608 | CC BY-SA 4.0 | holdout: dev·test | — | [링크](https://huggingface.co/datasets/klue/klue) |
| ToolACE (함수호출 대화 11,300건 · API 26,507종) | 영어(en)·중국어(zh) | 37.2MB | 11,300 | Apache-2.0 (HF 카드 태그) | — | — | [링크](https://huggingface.co/datasets/Team-ACE/ToolACE) |
| Gorilla OpenFunctions v1 학습 데이터 (함수호출 대화 12,125건) | 영어(en) — 카드에 언어 태그 없음, 도구 정의가 영어 API 문서 형식 | 9.4MB | 12,125 | Apache-2.0 (HF 카드 태그) | — | — | [링크](https://huggingface.co/datasets/Post-training-Data-Flywheel/gorilla-openfunctions-v1) |

### B. 음성·오디오 — 12종 (2.1TB)

| 데이터셋 | 언어 | 규모 | 행 | 라이선스 | 홀드아웃 | 비고 | 링크 |
|---|---|---|---|---|---|---|---|
| VoxPopuli (유럽의회 16개 언어 1,791시간 + 억양 영어 29시간) | 16개 언어(영·독·불·서·폴·이·루·헝·체·네·핀·크로·슬로바·슬로베·에스·리투) + 억양 영어 15종 | 673.3GB | 1,255,237 | CC0 1.0 (카드 Licensing 절: 'The dataset is distributet under CC0 license', 원 오디오는 European Parliament legal notice) | — | — | [링크](https://huggingface.co/datasets/facebook/voxpopuli) |
| FLEURS (Few-shot Learning Evaluation of Universal Representations of Speech) | 102개 언어 (한국어 ko_kr 포함) | 630.5GB 전체 · 한국어 2.1GB · 영어(미국) 2.2GB | 768,120 | CC BY 4.0 | — | — | [링크](https://huggingface.co/datasets/google/fleurs) |
| VoiceAssistant-400K (음성 질문→텍스트 답변 470,054턴 · 음성 입출력 비서 SFT) | 영어(en) — 전사·응답. 오디오는 영어 발화로 보이나 카드에 언어 표기가 없어 미확인 | 219.5GB | 470,054 | Apache-2.0 (HF 카드 태그) | — | — | [링크](https://huggingface.co/datasets/gpt-omni/VoiceAssistant-400K) |
| LibriTTS-R | 영어(en) | 202.6GB | 755,734 | CC BY 4.0 | — | — | [링크](https://huggingface.co/datasets/mythicinfinity/libritts_r) |
| LibriSpeech (ASR) | 영어(en) | 123.7GB | 584,734 | CC BY 4.0 | — | — | [링크](https://www.openslr.org/12/) |
| LibriTTS-R filtered (영어 TTS 358,503발화 · 98.6GB) | 영어(en) | 98.6GB | 358,503 | CC BY 4.0 (HF 카드 태그) | — | — | [링크](https://huggingface.co/datasets/parler-tts/libritts_r_filtered) |
| MLS (Multilingual LibriSpeech — 7개 언어 1.49M발화·97.1GB, 영어 config 없음) | 독일어·네덜란드어·프랑스어·이탈리아어·스페인어·포르투갈어·폴란드어 (de·nl·fr·it·es·pt·pl). **HF 스트리밍판에는 영어 config가 없다** — 공식 MLS의 영어 4.47만 시간은 OpenSLR 94에서 따로 받아야 한다. 한국어는 원래 없다 | 97.1GB | 1,489,998 | CC BY 4.0 (HF 카드 태그·OpenSLR 94) | — | — | [링크](https://www.openslr.org/94/) |
| AMI Meeting Corpus (회의 화자분리) | 영어(en) | 20.9GB | 338 | CC BY 4.0 (공식 사이트 원문 '모든 신호·전사·일부 주석을 CC BY 4.0으로 공개', HF 카드 동일) | — | — | [링크](https://groups.inf.ed.ac.uk/ami/corpus/) |
| VoxConverse | 영어(en) 중심 | 7.3GB | 448 | CC BY 4.0 | — | — | [링크](https://huggingface.co/datasets/diarizers-community/voxconverse) |
| Zeroth-Korean (openslr 40) | 한국어(ko) | 2.9GB | 22,720 | CC BY 4.0 | — | — | [링크](https://www.openslr.org/40/) |
| Mozilla Common Voice 17.0 | 한국어(ko), 영어(en) 포함 100개 이상 | 미확인 | — | CC0-1.0 (Mozilla Data Collective 데이터셋 표기) | — | — | [링크](https://commonvoice.mozilla.org/datasets) |
| Speech Commands (v2) | 영어(en) | 미확인 | 105,829 | CC BY 4.0 | — | — | [링크](https://huggingface.co/datasets/google/speech_commands) |

### C. 프로그래밍 — 13종 (450.9GB)

| 데이터셋 | 언어 | 규모 | 행 | 라이선스 | 홀드아웃 | 비고 | 링크 |
|---|---|---|---|---|---|---|---|
| WebSight (스크린샷 → HTML/CSS 코드) | 영어(en) 웹 문구 + HTML/CSS(및 Tailwind) | 317.2GB | 2,745,658 | CC BY 4.0 (카드 라이선스 절) | — | — | [링크](https://huggingface.co/datasets/HuggingFaceM4/WebSight) |
| xCodeEval (다국어 실행 기반 코드 벤치마크) | 영어(en) 문제문 + 코드 다국어 — 카드·GitHub README는 '17개 언어', arXiv 초록(v1)은 '11개 언어'로 표기가 갈림(버전 차이로 보이며 언어 목록은 미확인) | 105.6GB | — | CC BY 4.0 (HF 카드 태그) | holdout: test | — | [링크](https://github.com/ntunlp/xCodeEval) |
| OpenCodeReasoning | 영어 설명 + 다국어 코드 | 9.7GB | 735,255 | CC BY 4.0 | — | — | [링크](https://huggingface.co/datasets/nvidia/OpenCodeReasoning) |
| CodeContests (AlphaCode 경쟁 프로그래밍 문제·테스트) | 영어(en) 문제문 + 코드 4개 언어 계열(PYTHON2·CPP·PYTHON3·JAVA) | 7.6GB | 13,610 | CC BY 4.0 (HF 카드 태그·license 필드) | holdout: test 165 | — | [링크](https://github.com/deepmind/code_contests) |
| TACO (Topics in Algorithmic COde generation) | 영어 문제 + Python/C++/Java 해답 | 7.2GB | 26,443 | Apache-2.0 | — | — | [링크](https://huggingface.co/datasets/BAAI/TACO) |
| CommitPackFT | 다국어 코드 (Python, JS, Java, C++ 등) | 1.6GB | — | MIT (큐레이션 산출물) | — | — | [링크](https://huggingface.co/datasets/bigcode/commitpackft) |
| APPS (Automated Programming Progress Standard) | 영어 문제 + Python 정답 | 1.4GB | 10,000 | MIT | — | — | [링크](https://huggingface.co/datasets/codeparrot/apps) |
| SWE-smith (합성 버그 SWE 에이전트 학습 데이터) | 영어(en) 문제문 + Python | 277.8MB | 59,136 | MIT (HF 카드 태그 + GitHub LICENSE) | — | — | [링크](https://swesmith.com/) |
| Magicoder OSS-Instruct 75K | 영어 지시 + 다국어 코드 | 203.2MB | 75,197 | MIT | — | — | [링크](https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K) |
| Korean Code Reviews from GitHub (한국어 코드 리뷰 28,054건) | 한국어(ko)·코드(다언어) — 코드는 JS/TS 등, 리뷰 문장은 한국어 | 80.6MB | 28,054 | MIT (HF 카드 태그) | — | — | [링크](https://huggingface.co/datasets/ewhk9887/korean_code_reviews_from_github) |
| SWE-Gym (실제 이슈 기반 SWE 에이전트 학습 환경) | 영어(en) 문제문 + Python | 43.6MB | 2,438 | MIT (HF 카드 태그) | — | — | [링크](https://github.com/SWE-Gym/SWE-Gym) |
| sql-create-context (스키마 문맥 text-to-SQL) | 영어(en) 질의 + SQL | 21.8MB | 78,577 | CC BY 4.0 (HF 카드 태그) | — | — | [링크](https://huggingface.co/datasets/b-mc2/sql-create-context) |
| MBPP (Mostly Basic Python Problems) | 영어 + Python | 351.5KB | 1,401 | CC BY 4.0 | holdout: test | — | [링크](https://huggingface.co/datasets/google-research-datasets/mbpp) |

### D. 컴퓨터 조작 — 8종 (1.4TB)

| 데이터셋 | 언어 | 규모 | 행 | 라이선스 | 홀드아웃 | 비고 | 링크 |
|---|---|---|---|---|---|---|---|
| OS-Atlas-data (GUI grounding 사전학습 데이터) | 영어·중국어 혼합 UI (플랫폼별 상이) | 816.1GB | — | Apache-2.0 (HF 카드) | — | — | [링크](https://huggingface.co/datasets/OS-Copilot/OS-Atlas-data) |
| Android in the Wild (AITW — 안드로이드 조작 715k 에피소드 · 지시문 30k · 기기 8종) | 영어(en) — 지시문 | 493.6GB | — | CC BY 4.0 (HF 미러 카드 태그·공식 배포 표기) | holdout: unseen_* 4분할 | — | [링크](https://github.com/google-research/google-research/tree/master/android_in_the_wild) |
| GUI-Odyssey (앱 간 모바일 내비게이션) | 영어 지시 | 84.5GB | — | CC BY 4.0 (카드·LICENSE) | — | — | [링크](https://huggingface.co/datasets/OpenGVLab/GUI-Odyssey) |
| Computer Use Large (전문 소프트웨어 화면 녹화) | 영어 (앱 UI) | 10.1GB | 40,367 | CC BY 4.0 (HF 카드) | — | — | [링크](https://huggingface.co/datasets/markov-ai/computer-use-large) |
| GUI-World (GUI 다이나믹 이해 벤치마크·학습셋, 12,379건) | 영어(en) — 질문·답변 | 8.0GB | 12,379 | CC BY 4.0 (카드 라이선스 절 원문) | holdout: benchmark 1,823건 | — | [링크](https://gui-world.github.io/) |
| Mind2Web | 영어 웹사이트 | 6.7GB | 1,009 | CC BY 4.0 | — | — | [링크](https://huggingface.co/datasets/osunlp/Mind2Web) |
| AMEX-8K (안드로이드 GUI 다중주석 8,000건 서브셋) | 영어(en) — 주석·지시문 | 1.1GB | 8,000 | Apache-2.0 (HF 카드 태그) | — | — | [링크](https://huggingface.co/datasets/zonghanHZH/AMEX-8k) |
| OmniACT (데스크톱·웹 GUI 행동 데이터) | 영어 지시 | 417.7MB | — | MIT (HF 카드) | — | — | [링크](https://huggingface.co/datasets/Writer/omniact) |

### E. 수학 — 17종 (1.3TB)

| 데이터셋 | 언어 | 규모 | 행 | 라이선스 | 홀드아웃 | 비고 | 링크 |
|---|---|---|---|---|---|---|---|
| MegaMath (수학 사전학습 371.6B 토큰 · 215.1M 표본 — 웹 재추출·코드·합성 3축) | 영어(en) — 번역 코드 서브셋은 타 언어 코드 포함 | 1.12TB | — | ODC-BY 1.0 (HF 카드 태그) | — | — | [링크](https://huggingface.co/datasets/IFM/MegaMath) |
| FineMath | 영어 | 149.4GB | 48,283,984 | ODC-BY 1.0 | — | — | [링크](https://huggingface.co/datasets/HuggingFaceTB/finemath) |
| OpenMathReasoning | 영어 | 49.5GB | 5,678,317 | CC BY 4.0 | — | — | [링크](https://huggingface.co/datasets/nvidia/OpenMathReasoning) |
| OpenMathInstruct-2 (수학 문제-풀이 2,197만 쌍 — GSM8K·MATH 확장, Llama-3.1-405B 생성) | 영어(en) | 12.6GB | 21,972,791 | CC BY 4.0 (HF 카드 태그) | — | — | [링크](https://huggingface.co/datasets/nvidia/OpenMathInstruct-2) |
| OpenR1-Math-220k | 영어 | 8.4GB | 450,258 | Apache-2.0 | — | — | [링크](https://huggingface.co/datasets/open-r1/OpenR1-Math-220k) |
| DeepMath-103K (난도 5~9 고난도 수학 103,022문제·R1 풀이 3개) | 영어(en) | 2.1GB | 103,022 | MIT (HF 카드 태그·저장소) | — | — | [링크](https://github.com/zwhe99/DeepMath) |
| NuminaMath-CoT | 영어 중심 + 중국어·한국어 일부 | 1.2GB | — | Apache-2.0 | — | — | [링크](https://huggingface.co/datasets/AI-MO/NuminaMath-CoT) |
| Mathlib Tactics (Lean 4 전술 호출·목표 상태) | 영어 식별자 + Lean 4 문법 | 636.4MB | 2,019,937 | Apache-2.0 (HF 카드) | — | — | [링크](https://huggingface.co/datasets/mathlib-initiative/mathlib-tactics) |
| NuminaMath-1.5 (경시 수학 896,215문제·정답·문제유형 메타) | 영어(en) — 문제·풀이. 원천은 중국 K12·국제 경시 혼합 | 531.4MB | 896,215 | Apache-2.0 (HF 카드 태그·카드 'Licensing Information' 절) | — | — | [링크](https://projectnumina.ai) |
| NuminaMath 한국어 검증가능판 (539,149문제·MIT) | 한국어(ko) — 문제·풀이. original 필드에 영어 원문 병기 | 452.1MB | 539,149 | MIT (HF 카드 태그) | — | — | [링크](https://huggingface.co/datasets/OLAIR/numina_math_ko_verifiable_540k) |
| WebInstruct-verified (웹 원문 재수집 검증가능 추론 461,569건 — 수학·물리·화학·금융·인문) | 영어(en) | 87.8MB | 461,569 | Apache-2.0 (HF 카드 태그) | — | — | [링크](https://tiger-ai-lab.github.io/General-Reasoner/) |
| AQuA-RAT | 영어 | 52.0MB | 195,950 | Apache-2.0 | — | — | [링크](https://huggingface.co/datasets/deepmind/aqua_rat) |
| MATH (Hendrycks Competition Math) | 영어 | 7.9MB | — | MIT | holdout: test | — | [링크](https://huggingface.co/datasets/hendrycks/competition_math) |
| GSM8K (Grade School Math 8K) | 영어 | 5.9MB | 17,584 | MIT | holdout: test 1,319 | — | [링크](https://huggingface.co/datasets/openai/gsm8k) |
| PutnamBench (퍼트남 경시 형식화) | 영어 문제문 + 형식 언어 | 3.3MB | — | Apache-2.0 (Lean 4·Isabelle) / MIT (Coq) | — | — | [링크](https://trishullab.github.io/PutnamBench/) |
| ProofNet (학부 수학 형식화·증명) | 영어 (수학) | 779.7KB | — | MIT (HF 카드) | — | — | [링크](https://huggingface.co/datasets/hoskinson-center/proofnet) |
| DeepMind Mathematics Dataset | 영어 | 미확인 | — | Apache-2.0 (저장소 LICENSE) | — | — | [링크](https://github.com/google-deepmind/mathematics_dataset) |

### F. 과학·의학 — 11종 (5.6TB)

| 데이터셋 | 언어 | 규모 | 행 | 라이선스 | 홀드아웃 | 비고 | 링크 |
|---|---|---|---|---|---|---|---|
| PubChemQC B3LYP/6-31G*//PM6 (8,594만 분자 양자화학 물성) | 해당 없음 (분자 구조·수치 물성) | 4.8TB | — | CC BY 4.0 (HF 카드 태그) | — | — | [링크](https://huggingface.co/datasets/molssiai-hub/pubchemqc-b3lyp) |
| AeroZoo (3D 공력 CFD 시뮬레이션) | 해당 없음 (수치 시뮬레이션 데이터) | 378.9GB | — | CC BY 4.0 (데이터) / 일부 구성요소 Apache-2.0 (Zero-to-CAD 파생) | — | — | [링크](https://huggingface.co/datasets/nvidia/AeroZoo) |
| peS2o (Papers with Code 기반 오픈액세스 논문) | 영어 중심 | 307.7GB | — | ODC-BY 1.0 | — | — | [링크](https://huggingface.co/datasets/allenai/peS2o) |
| WxC-Bench (대기·지구과학 벤치마크) | 영어 (예보 텍스트 포함) | 95.3GB | — | MIT (카드) | — | 벤치마크·평가용 | [링크](https://huggingface.co/datasets/nasa-impact/WxC-Bench) |
| PubMedQA (생의학 논문 초록 기반 질의응답) | 영어(en) | 300.5MB | 273,518 | MIT (HF 카드 태그·원 저장소 일치) | holdout: pqa_labeled 1,000 | — | [링크](https://pubmedqa.github.io/) |
| MMLU (Massive Multitask Language Understanding) | 영어 | 103.7MB | 231,400 | MIT | holdout: test | — | [링크](https://huggingface.co/datasets/cais/mmlu) |
| MedMCQA (인도 의학 입시 19.3만 문항·21개 과목) | 영어(en) | 88.3MB | 193,155 | Apache-2.0 (HF 카드 태그) | holdout: test 6,150·validation 4,183 | — | [링크](https://medmcqa.github.io/) |
| AI2 Reasoning Challenge (ARC) | 영어 | 1.2MB | 7,787 | CC BY-SA 4.0 | holdout: test | — | [링크](https://huggingface.co/datasets/allenai/ai2_arc) |
| Transonic Wing Aerostructural Dataset | 해당 없음 (수치 데이터) | 739.9KB | 2,474 | CC BY 4.0 (HF 카드) | — | — | [링크](https://huggingface.co/datasets/computationaldesignlab/transonic-wing-aerostruct-dataset) |
| NASA Exoplanet Archive (확인된 외계행성 표) | 영어 (열 이름) | 409.3KB | 6,476 | CC BY 4.0 (HF 카드) | — | — | [링크](https://exoplanetarchive.ipac.caltech.edu/) |
| QASPER | 영어 | 미확인 | — | CC BY 4.0 | — | — | [링크](https://huggingface.co/datasets/allenai/qasper) |

### G. 사회·인문 — 8종 (1.9GB)

| 데이터셋 | 언어 | 규모 | 행 | 라이선스 | 홀드아웃 | 비고 | 링크 |
|---|---|---|---|---|---|---|---|
| CaseHOLD (판례 인용 추론 — 5지선다 53,000+ 문항 · 10-fold) | 영어(en) — 미국 연방·주 법원 판결문 | 1.2GB | — | Apache-2.0 (공식 저장소 reglab/casehold) | holdout: data/all test·val + fold_1~10 test | — | [링크](https://casehold.github.io/) |
| Civil Comments | 영어 | 422.1MB | 1,999,514 | CC0-1.0 | — | — | [링크](https://huggingface.co/datasets/google/civil_comments) |
| CUAD (계약서 조항 추출 — 510계약·13,000+ 라벨·41조항, CC BY 4.0) | 영어(en) — 미국 상업 계약서 | 159.2MB | 511 | CC BY 4.0 (HF 카드 태그·공식 페이지) | — | — | [링크](https://www.atticusprojectai.org/cuad) |
| KorNLI (한국어 자연어 추론) | 한국어(ko) | 77.2MB | 950,354 | CC BY-SA 4.0 (HF 카드) | — | — | [링크](https://huggingface.co/datasets/kakaobrain/kor_nli) |
| GoEmotions | 영어 | 28.3MB | 265,488 | Apache-2.0 | — | — | [링크](https://huggingface.co/datasets/google-research-datasets/go_emotions) |
| KoBEST (한국어 상식·추론 벤치마크) | 한국어(ko) | 12.7MB | 23,405 | CC BY-SA 4.0 (HF 카드) | holdout: dev·test | — | [링크](https://huggingface.co/datasets/skt/kobest_v1) |
| K-MHaS (한국어 다중라벨 혐오 발언) | 한국어(ko) | 9.5MB | 109,692 | CC BY-SA 4.0 (HF 카드) | — | — | [링크](https://huggingface.co/datasets/jeanlee/kmhas_korean_hate_speech) |
| KIPRISPlus 특허·실용 공개·등록공보 REST API (지식재산처) | 한국어(ko) | 미확인 — API라 파일 용량 개념이 없고, 전체 공보 건수도 페이지에 표기되지 않는다 | — | 공공데이터포털 이용허락범위 '제한 없음' · 비용 무료 · 업데이트 실시간 (data.go.kr 상세의 이용 조건·라이선스 정보) | — | — | [링크](https://www.data.go.kr/data/15065437/openapi.do) |

### H. 이미지·시각 — 13종 (1.7TB)

| 데이터셋 | 언어 | 규모 | 행 | 라이선스 | 홀드아웃 | 비고 | 링크 |
|---|---|---|---|---|---|---|---|
| Docmatix (문서 VQA 244만 이미지·950만 QA) | 영어(en) | 981.8GB | 2,548,360 | MIT (HF 카드 태그) | — | — | [링크](https://huggingface.co/datasets/HuggingFaceM4/Docmatix) |
| Amazon Berkeley Objects (ABO, 상품 3D·이미지·목록 617GB) | 영어(en) — 상품명·설명 | 617.3GB | 147,702 | CC BY 4.0 (HF 카드 태그·저장소 LICENSE-CC-BY-4.0.txt) | — | — | [링크](https://amazon-berkeley-objects.s3.amazonaws.com/index.html) |
| PD12M (퍼블릭 도메인 이미지-캡션 1,240만 쌍) | 영어(en) 캡션 | 40.4GB | 12,400,094 | CDLA-Permissive-2.0 (HF 카드 태그·License 절 일치) | — | — | [링크](https://huggingface.co/datasets/Spawning/PD12M) |
| DocLayNet | 영어 중심 | 28GiB | 80,863 | CDLA-Permissive-1.0 (저장소 LICENSE) | — | — | [링크](https://github.com/DS4SD/DocLayNet) |
| Google Scanned Objects (GSO, 실물 스캔 3D 1,030종·21.9GB) | 해당 없음 — 3D 기하·텍스처 | 21.9GB | — | CC BY 4.0 (저장소 LICENSE·HF 카드 태그) | — | — | [링크](https://fuel.gazebosim.org/1.0/GoogleResearch/collections) |
| DocVQA | 영어 문서 | 12.1GB | — | Apache-2.0 (HF 카드) | — | — | [링크](https://www.docvqa.org/) |
| DOCCI (사람이 쓴 장문 묘사 14,847장 · T2I/I2T 평가) | 영어(en) | 9.8GB | 14,847 | CC BY 4.0 (카드 front-matter·Licensing Information 절 일치) | holdout: test 5,000 + qual dev/test 100+100 | — | [링크](https://huggingface.co/datasets/google/docci) |
| CORD v2 (영수증 OCR·구조화 파싱 데이터셋) | 이미지 속 문자는 인도네시아어/영어 혼용, 주석 키는 영어 | 2.3GB | 1,000 | CC BY 4.0 (GitHub 저장소 라이선스·HF 카드 태그 일치) | — | — | [링크](https://github.com/clovaai/cord) |
| PixMo-Points (점 좌표 기반 객체 가리키기·계수) | 영어(en) | 668.6MB | 2,376,222 | ODC-BY 1.0 (HF 카드 태그·본문 일치) | — | — | [링크](https://huggingface.co/datasets/allenai/pixmo-points) |
| PlotQA (과학 플롯 도표 질의응답) | 영어(en) | 미확인 — 이미지(train/val/test)·주석·QA 파일이 각각 배포되고 합계가 공개되지 않는다 | — | 데이터 CC-BY-4.0, 코드 MIT (저장소 README 라이선스 절 원문) | — | — | [링크](https://iitmnlp.github.io/PlotQA/) |
| Cambrian-10M (멀티모달 지시 튜닝 978만 데이터) | 영어(en) | 미확인 — HF 저장소가 tar 분할 아카이브라 /size가 0으로 집계되고 공식 사이트에도 용량 표기가 없다 | 9,784,000 | Apache-2.0 (HF 카드 태그) | — | — | [링크](https://cambrian-mllm.github.io/) |
| Visual Genome | 영어 | 미확인 | — | CC BY 4.0 | — | — | [링크](https://huggingface.co/datasets/ranjaykrishna/visual_genome) |
| TextVQA | 영어 | 미확인 | — | CC BY 4.0 (HF 카드) | — | — | [링크](https://textvqa.org/) |

### I. 기타 전문 — 28종 (1.4TB)

| 데이터셋 | 언어 | 규모 | 행 | 라이선스 | 홀드아웃 | 비고 | 링크 |
|---|---|---|---|---|---|---|---|
| WebCode2M / Vision2UI (웹 디자인→코드 317만 건·1.1TB) | 영어(en)·코드(HTML/CSS) — 페이지 문구는 다국어 혼재 | 1.1TB | 3,171,024 | CC BY 4.0 (HF 카드 태그·Croissant 메타데이터) | — | — | [링크](https://huggingface.co/datasets/xcodemind/webcode2m) |
| Slakh2100 (Synthesized Lakh, 멀티트랙 MIDI+오디오) | 해당 없음 (심볼릭 음악 + 오디오) | 104.3GB | — | CC BY 4.0 (공식 사이트 명시) | — | — | [링크](http://www.slakh.com/) |
| DeepScoresV2 (음악 기호 객체 검출) | 해당 없음 | 81.67GB | — | CC BY 4.0 (Zenodo 레코드 메타데이터) | — | — | [링크](https://zenodo.org/records/4012193) |
| LIBERO (시뮬레이션 조작 1,693 에피소드 · 4개 스위트 40 태스크) | 영어(en) — 언어 지시·PDDL 서술 | 34.9GB | 273,465 | CC BY 4.0 (HF 카드 태그·공식 페이지) | — | — | [링크](https://libero-project.github.io/) |
| Web2Code (웹페이지 이해+코드 생성 118만 쌍·32GB) | 영어(en) — 지시문·QA | 31.5GB | 1,179,700 | MIT (HF 카드 태그) | — | — | [링크](https://mbzuai-llm.github.io/webpage2code/) |
| BridgeData V2 (WidowX 조작 60,096 궤적 · 24 환경 · 13 스킬) | 영어(en) — 언어 지시 | 28.5GB | 53,191 | 공식 페이지가 **CC BY 4.0**을 링크하고 저장소는 MIT(코드) | — | — | [링크](https://rail-berkeley.github.io/bridgedata/) |
| MusicBench (텍스트→음악 생성 데이터) | 영어(en) — 캡션·태그 | 17.1GB | 53,568 | CC BY-SA 3.0 (HF 카드) | — | — | [링크](https://huggingface.co/datasets/amaai-lab/MusicBench) |
| MIRACL (18개 언어 다국어 검색) | 다국어 18개 언어(한국어·영어·일본어·중국어 등 포함) | 16.19GB — topics·qrels 저장소 15.3MB + 코퍼스 16.2GB | — | Apache-2.0 (HF 카드 태그 | holdout: test-A·test-B | — | [링크](https://project-miracl.github.io/) |
| Mr. TyDi (11개 언어 단일언어 검색) | 11개 언어(한국어·영어·아랍어·벵골어·핀란드어·인도네시아어·일본어·러시아어·스와힐리어·텔루구어·태국어) | 9.82GB — 질의·판단 820MB + 코퍼스 9.0GB(34,207,722 패시지) | — | Apache-2.0 (HF 카드 태그 | holdout: test | — | [링크](https://github.com/castorini/mr.tydi) |
| robomimic v1.5 (시뮬 조작 시연 — 5태스크 × PH/MH/MG · HDF5 6.8GB) | 영어(en) — 태스크 이름·지시문. 관측은 비언어 | 6.8GB | — | MIT (HF 카드 태그·공식 저장소 ARISE-Initiative/robomimic MIT) | — | — | [링크](https://robomimic.github.io/) |
| Lakh MIDI Dataset v0.1 | 해당 없음 (심볼릭 음악 데이터) | 1.77GB | — | CC BY 4.0 (공식 페이지 명시) | — | — | [링크](https://colinraffel.com/projects/lmd/) |
| OLiMPiC 1.0 (피아노 악보 end-to-end OMR) | 해당 없음 | 1.7GB | 20,876 | CC BY-SA (공식 페이지·논문) / HF 미러 태그 cc-by-sa-4.0 | — | — | [링크](https://lindat.mff.cuni.cz/repository/items/76f2b6f2-55c3-4541-9ac5-4d56c7eb6391) |
| TAT-DQA (재무 문서 이미지 VQA) | 영어(en) | 1.51GB | — | CC BY 4.0 (HF 카드 태그·공식 페이지) | — | — | [링크](https://nextplusplus.github.io/TAT-DQA/) |
| GrandStaff (피아노 2단 보표 악보 OMR) | 해당 없음 (악보 이미지 + 심볼릭 표기열) | 530.2MB | 53,882 | MIT (HF 카드) | — | — | [링크](https://huggingface.co/datasets/PRAIG/grandstaff) |
| Descript 영상 편집 궤적 (전문 편집자 803단계) | 영어(en) | 388.8MB | 803 | CC BY 4.0 (HF 카드) | — | — | [링크](https://huggingface.co/datasets/contralabs/descript-video-editing-trajectories) |
| MuSiQue (단일홉 조합 다중홉 QA 22,355행) | 영어(en) | 271.5MB | 22,355 | CC BY 4.0 (원 저장소 StonyBrookNLP/musique LICENSE=CC-BY-4.0 확인. HF 미러 카드에는 라이선스 태그가 없다) | holdout: validation 2,417 (train 19,938만 학습) | — | [링크](https://huggingface.co/datasets/dgslibisey/MuSiQue) |
| Premiere Pro 영상 편집 컴퓨터-유즈 궤적 | 영어(en) | 182.3MB | 234 | CC BY 4.0 (HF 카드) | — | — | [링크](https://huggingface.co/datasets/contralabs/premiere-video-editing-trajectories) |
| PrimeVul (취약 함수 탐지 — 취약/패치 쌍 10,960 + 비취약 235,768, 140+ CWE) | 코드(C/C++) + 영어(주석·커밋 메시지) | 137.7MB | 246,728 | MIT (공식 저장소 DLVulDet/PrimeVul LICENSE) | holdout: test_paired 1,128·test_unpaired 25,911 | — | [링크](https://github.com/DLVulDet/PrimeVul) |
| Design2Code (웹 디자인 → 코드 변환) | 영어(en) — 페이지 텍스트·코드 | 104.9MB | 484 | ODC-BY (HF 카드) | — | — | [링크](https://huggingface.co/datasets/SALT-NLP/Design2Code) |
| TAT-QA (표+본문 혼합 금융 QA) | 영어(en) | 17.1MB | — | CC BY 4.0 (데이터 | — | — | [링크](https://nextplusplus.github.io/TAT-QA/) |
| WebWalkerQA (웹 탐색 QA 680문항 + silver 1.4만) | 영어(en)·중국어(zh) | 8.0MB | 14,259 | Apache-2.0 (HF 카드 태그) | holdout: main 680 (silver 13,579는 학습 가능) | — | [링크](https://huggingface.co/datasets/callanwu/WebWalkerQA) |
| Spider (text-to-SQL) | 영어 질문 + SQL | 957.2KB | 8,034 | CC BY-SA 4.0 | — | — | [링크](https://yale-lily.github.io/spider) |
| 행정안전부 정부 공문서 AI 학습데이터 (오픈API) | 한국어(ko) | 미확인 | — | 공공데이터포털 이용허락범위 '제한 없음' (무료, 개발단계 자동승인) | — | — | [링크](https://www.data.go.kr/data/15125451/openapi.do) |
| WikiSQL | 영어 | 미확인 | — | BSD-3-Clause | — | — | [링크](https://github.com/salesforce/WikiSQL) |
| WikiTableQuestions | 영어 | 미확인 | — | CC BY 4.0 | — | — | [링크](https://huggingface.co/datasets/stanfordnlp/wikitablequestions) |
| FinQA | 영어 | 미확인 | — | MIT (원 GitHub 저장소) | — | — | [링크](https://github.com/czyssrs/FinQA) |
| NSynth | 해당 없음 | 미확인 | — | CC BY 4.0 | — | — | [링크](https://magenta.tensorflow.org/datasets/nsynth) |
| SEC EDGAR (기업 공시) | 영어 | 미확인 | — | 미국 정부 공개 자료 (퍼블릭 도메인 성격) | — | — | [링크](https://www.sec.gov/search-filings/edgar-application-programming-interfaces) |

## 3. 조건부 (CONDITIONAL) — 조건을 코드로 강제한 뒤 투입

| 데이터셋 | 분야 | 조건(요약) | 라이선스 | 규모 | 링크 |
|---|---|---|---|---|---|
| BIRD-SQL (대규모 DB 기반 text-to-SQL 벤치마크) | C | 조건부 — CC BY-SA(동일조건변경허락)라 파생 데이터 배포 시 같은 라이선스 적용 | CC BY-SA 4.0 (공식 Mini-Dev HF 카드 태그) | 33.4GB | [링크](https://bird-bench.github.io/) |
| CommitChronicle (커밋 메시지 생성·완성 코퍼스) | C | 조건부 — 행별 license 필드로 permissive만 골라 쓰면 가능 | 'other' (HF 태그) | 14.4GB | [링크](https://github.com/JetBrains-Research/commit_message_generation) |
| AI Hub 행동 생성형 AI 학습 데이터 (PC/Mac GUI 화면 VQA) | D | 2차 저작물 영리 활용 가능, 원본 재배포 불가 | AI Hub 이용약관 | 약 7.01GB | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=71911) |
| AI Hub 공공행정문서 OCR (지자체 행정문서 90만 장) | H | 2차 저작물 영리 활용 가능, 원본 재배포 불가 | AI Hub 이용약관 | 미확인 | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=88) |
| AI Hub OCR 데이터(공공) — 지자체·외교사료관 61.5만 면 | H | 2차 저작물 영리 활용 가능, 원본 재배포 불가 | AI Hub 이용약관 | 미확인 | [링크](https://aihub.or.kr/aihubdata/data/view.do?dataSetSn=71299) |
| AI Hub 다양한 형태의 한글 문자 OCR (117만 장) | H | 2차 저작물 영리 활용 가능, 원본 재배포 불가 | AI Hub 이용약관 | 미확인 | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=91) |
| AI Hub 행정 문서 대상 기계독해 데이터 (HWP·PDF 원문 41만 QA) | I | 2차 저작물 영리 활용 가능, 원본 재배포 불가 | AI Hub 이용약관 | 미확인 | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=569) |
| AI Hub 문서요약 텍스트 (원문 40만·요약 80만) | I | 2차 저작물 영리 활용 가능, 원본 재배포 불가 | AI Hub 이용약관 | 미확인 | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=97) |
| AI Hub 멀티모달 정보검색 데이터 (HWP 원본 94.8% · 7.5만 면) | I | 2차 저작물 영리 활용 가능, 원본 재배포 불가 | AI Hub 이용약관 | 미확인 | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=71813) |
| AI Hub 국가기록물 초거대 AI 말뭉치 (3억 토큰·5만 QA) | I | 2차 저작물 영리 활용 가능, 원본 재배포 불가 | AI Hub 이용약관 | 미확인 | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=71788) |
| MoleculeNet (분자·재료 특성 예측 벤치마크 스위트) | F | 조건부 — 서브셋 단위로 원 출처 조건을 확인해야 한다. DeepChem 자체 라이선스는 MIT | 데이터셋별 상이 | 미확인 — 서브셋별 CSV로 나뉘어 배포되고 전체 합계가 공개되지 않음 | [링크](https://deepchem.readthedocs.io/en/latest/api_reference/moleculenet.html) |
| ScienceQA (초등·중등 과학 도해 멀티모달 QA) | F | 조건부 — CC BY-SA는 상업 이용 가능하나 파생물에 동일조건이 붙는다 | 데이터 CC BY-SA 4.0 (HF 카드 태그) / 저장소 코드 MIT (GitHub API license.spdx_id) | 626.1MB | [링크](https://scienceqa.github.io/) |
| NVIDIA OpenScience (과학 추론 합성 SFT 데이터) | F | 조건부 — CC BY 4.0이지만 Qwen2.5 파생물 학습 시 Qwen 라이선스 재배포 조건이 따라붙는다 | CC BY 4.0 (카드 라이선스 절 원문) | 81.1GB | [링크](https://huggingface.co/datasets/nvidia/OpenScience) |
| AlphaFold Protein Structure Database (단백질 구조 예측 2.6억 건) | F | 조건부 — 대부분 CC BY 4.0으로 상업 가능. Kinome 부분은 비상업 | CC BY 4.0 | 미확인 — 사이트에 전체 용량 표기가 없고 proteome별 tar로 나뉘어 배포된다 | [링크](https://alphafold.ebi.ac.uk/) |
| AI Hub 대기오염 배출원 공간 분포 데이터 (위성영상·굴뚝 탐지) | F | 조건부 — AI Hub 개방 데이터 정책 범위 안에서 가능하나 원본 재배포·국외 반출은 제한 | AI Hub 이용약관 | 미확인 — 승인 후에만 파일 목록이 공개된다 | [링크](https://aihub.or.kr/aihubdata/data/view.do?currMenu=115&topMenu=100&aihubDataSe=data&dataSetSn=71805) |
| SROIE (ICDAR 2019 스캔 영수증 정보추출) | H | 미확인 — 공식 조건을 확인하지 못했다. HF 태그(CC BY 4.0)만 근거 | CC BY 4.0 (HF 미러 카드 태그) | 509.7MB | [링크](https://rrc.cvc.uab.es/?ch=13) |
| AI2D (초등 과학 도해 이해·객관식) | H | 조건부 — CC BY-SA라 상업 이용은 가능하나 파생물에 동일조건이 붙는다 | CC BY-SA (AWS Open Data Registry 표기) | 537.7MB | [링크](https://registry.opendata.aws/allenai-diagrams/) |
| PixMo-Docs (합성 차트·표·도표·문서 QA) | H | 조건부 — ODC-BY는 상업 가능하나 생성물에 대한 Anthropic/OpenAI 이용약관이 함께 적용된다 | ODC-BY 1.0 | 54.6GB | [링크](https://huggingface.co/datasets/allenai/pixmo-docs) |
| The Cauldron (Idefics2 비전-언어 지시 튜닝 50종 묶음) | H | 조건부 — 하위 50종 중 비상업(NC) 데이터가 섞여 있어 그대로 상업 학습에 쓰면 안 된다 | 데이터셋별 상이 | 152.5GB | [링크](https://huggingface.co/datasets/HuggingFaceM4/the_cauldron) |
| FineVision (1,730만 이미지·2,430만 샘플 VL 통합 코퍼스) | H | 조건부 — NC 하위셋 제외 필요 | 하위 데이터셋별 상이 | 397.4GB | [링크](https://huggingface.co/spaces/HuggingFaceM4/FineVision) |
| AI Hub 시각화 자료 질의응답 데이터 (한국어 표·그래프·다이어그램 QA) | H | 조건부 — AI Hub 개방 정책 범위 내 | AI Hub 이용약관 | 미확인 — 승인 후에만 파일 목록이 공개된다 | [링크](https://aihub.or.kr/aihubdata/data/view.do?currMenu=115&topMenu=100&aihubDataSe=data&dataSetSn=71812) |
| AI Hub 수식·도형·낙서기호 OCR 데이터 (한국어 수학 손글씨) | H | 조건부 — AI Hub 개방 정책 범위 내 | AI Hub 이용약관 | 미확인 — 승인 후에만 파일 목록이 공개된다 | [링크](https://aihub.or.kr/aihubdata/data/view.do?currMenu=115&topMenu=100&aihubDataSe=data&dataSetSn=479) |
| AI Hub 한국어 철자·문법·과교정 검증 데이터 | A | 조건부 — AI Hub 개방 정책 범위 내 | AI Hub 이용약관 | 미확인 — 승인 후에만 파일 목록이 공개된다 | [링크](https://aihub.or.kr/aihubdata/data/view.do?currMenu=115&topMenu=100&aihubDataSe=data&dataSetSn=71477) |
| AI Hub 한국어 인터페이스별 고빈도 오류 교정 데이터 | A | 조건부 — AI Hub 개방 정책 범위 내 | AI Hub 이용약관 | 미확인 — 승인 후에만 파일 목록이 공개된다 | [링크](https://aihub.or.kr/aihubdata/data/view.do?currMenu=115&topMenu=100&aihubDataSe=data&dataSetSn=71560) |
| Korean Pretrain Code (한국어 GitHub 코드 코퍼스 21.5만 문서) | C | 조건부 — 원 저장소(GitHub)별 라이선스에 따라야 한다. 상업 재배포는 저장소 단위 필터 없이는 불가 | 'other' | 3.6GB | [링크](https://huggingface.co/datasets/pathcosmos/korean-pretrain-code) |
| AI Hub 금융 합성 데이터 (카드·은행·CB·통신 결합) | G | 조건부 — AI Hub 개방 정책 범위 내 | AI Hub 이용약관 | 미확인 — 승인 후에만 파일 목록이 공개된다 | [링크](https://aihub.or.kr/aihubdata/data/view.do?currMenu=115&topMenu=100&aihubDataSe=data&dataSetSn=71792) |
| AI Hub 금융·법률 문서 기계독해 데이터 (40만 QA) | G | 조건부 — AI Hub 개방 정책 범위 내 | AI Hub 이용약관 | 미확인 — 승인 후에만 파일 목록이 공개된다 | [링크](https://aihub.or.kr/aihubdata/data/view.do?currMenu=115&topMenu=100&aihubDataSe=data&dataSetSn=71610) |
| SeeClick (GUI grounding 사전학습 데이터 + ScreenSpot 벤치마크) | D | 조건부 — 코드·웹 크롤분은 Apache-2.0 경로로 쓸 수 있으나, 모바일 데이터의 원천인 RICO는 연구 목적 배포라 상업 학습 근거가 없다 | 코드 Apache-2.0 (GitHub API license.spdx_id) / 데이터는 원 출처 조건 | 미확인 — 웹 스크린샷 130GB + 모바일(RICO 계열)·일반(LLaVA-Instruct-150K) 데이터의 합계가 공개되지 않음 | [링크](https://github.com/njucckevin/SeeClick) |
| Aguvis Stage1+Stage2 (GUI 에이전트 통합 사전학습·궤적 팩, 348GB) | D | 조건부 — 저장소 태그는 Apache-2.0이나 구성 데이터(SeeClick·RICO·OmniAct·AITW)의 원 조건이 각각 다르다 | Apache-2.0 (HF 카드 태그, 두 저장소 모두) | 348.1GB | [링크](https://aguvis-project.github.io/) |
| AI Hub 에이전트 행위 능력 데이터 — Tool Calling 멀티턴 10만 건 | D | 미확인 — 이용정책 확인 필요 | AI Hub 이용정책 | 미확인 — 승인 후 파일 목록 공개 | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=520&topMenu=100&aihubDataSe=wblextrldata&dataSetSn=71896) |
| COIN (YouTube 절차 영상 11,827편·180과제) | I | 불가 추정 — 기관 대표 서명 기반 연구 라이선스 | COIN 라이선스 계약서 서명 필요(사이트 'Please ask your advisor or the representative of your organization to sign this license agreement') | 미확인 — 영상은 YouTube에서 받고 주석 JSON만 배포된다. 476시간 분량(사이트 통계) | [링크](https://coin-dataset.github.io/) |
| CrossTask (과제 간 공유로 배우는 절차 영상 83과제) | I | 조건부 — 코드는 BSD-3, 데이터는 원 영상 권리에 따른다 | 코드 BSD-3-Clause (GitHub DmZhukov/CrossTask) | 미확인 — 특징 파일 약 30GB는 README 표기, 영상·주석 합계는 공개되지 않음 | [링크](https://github.com/DmZhukov/CrossTask) |
| Ego4D (1인칭 일상 영상 3,670시간) | I | 불가 추정 — 연구 목적 라이선스 계약을 체결해야 하며 상업 이용 조항은 별도 협의 | Ego4D 라이선스 계약 | 5TB 이상 | [링크](https://ego4d-data.org/) |
| ConvFinQA (재무 표 대화형 수치 추론 12,594턴) | I | 조건부 — 코드는 MIT, 데이터는 FinQA 파생으로 원 조건 확인 필요 | 코드 MIT (GitHub czyssrs/ConvFinQA) | 188.2MB | [링크](https://github.com/czyssrs/ConvFinQA) |
| AI Hub 과정 중심 평가 데이터 (교육 AI 채점 1,000건) | I | 미확인 | AI Hub 이용정책 | 미확인 — 승인 후 파일 목록 공개 | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=520&topMenu=100&aihubDataSe=wblextrldata&dataSetSn=71885) |
| AI Hub 의료 AI 학습 데이터 — 노쇠 멀티모달 VQA 237,380건 | F | 미확인 — 이용정책 확인 필요(의료·개인정보 성격이라 별도 제한 가능) | AI Hub 이용정책 | 29.44GB | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=520&topMenu=100&aihubDataSe=wblextrldata&dataSetSn=71909) |
| AI Hub 문서 이해 기반 시각요소 생성 데이터 (차트 생성·CoT 10,000건) | H | 미확인 | AI Hub 이용정책 | 미확인 — 승인 후 파일 목록 공개(원천 10,000건 + 라벨 json 10,000건·jpg 10,000건) | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=520&topMenu=100&aihubDataSe=wblextrldata&dataSetSn=71957) |
| TabFact (위키 표 사실 검증 11.8만 문장·16,573표) | I | 조건부 — 코드·주석은 MIT, 표 원문은 위키백과 CC BY-SA 파생이라 동일조건·출처 표시가 필요하다 | 저장소 MIT (GitHub API license.spdx_id) | 약 792.8MB | [링크](https://tabfact.github.io/) |
| Objaverse-XL (3D 객체 1,085만 건 메타데이터·ODC-By) | H | 조건부 — ODC-By는 출처 표시로 상업 이용이 가능하지만, 개별 객체의 라이선스 필드를 반드시 함께 따라야 한다 | ODC-By 1.0 (HF 카드 태그) | 4.5GB | [링크](https://objaverse.allenai.org/) |
| Objaverse 1.0 (3D 객체 798,759개 GLB·8.9TB) | H | 조건부 — ODC-By + 객체별 라이선스(CC0·CC BY·CC BY-NC 혼재). NC 객체를 걸러야 상업 학습이 가능하다 | ODC-By 1.0 (HF 카드 태그) | 8.9TB | [링크](https://objaverse.allenai.org/) |
| AI Hub 국가중점기술 대응 특허 데이터 (61.98만 건) | G | 미확인 — AI Hub 이용정책의 상업 이용 조항 확인 필요 | AI Hub 이용정책 | 미확인 — 승인 후 파일 목록이 공개되어 총 용량을 확인할 수 없다 | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=115&topMenu=100&dataSetSn=71739) |
| AI Hub 지식재산권법 LLM 사전학습·Instruction Tuning 데이터 (10.07만 건) | G | 미확인 — 이용정책 확인 필요 | AI Hub 이용정책 | 미확인 — 승인 후 파일 목록 공개 | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=115&topMenu=100&dataSetSn=71843) |
| AI Hub 특허 분야 자동분류 데이터 (KSIC 564분류·56.4만 특허) | G | 미확인 — 이용정책 확인 필요 | AI Hub 이용정책 | 미확인 — 승인 후 파일 목록 공개 | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=115&topMenu=100&dataSetSn=547) |
| AI Hub 법률/규정 텍스트 분석 데이터 고도화 — 상황별 판례 (원문 25.2만·QA 9.1만) | G | 미확인 — 이용정책 확인 필요 | AI Hub 이용정책 | 미확인 — 승인 후 파일 목록 공개 | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=115&topMenu=100&dataSetSn=71723) |
| AI Hub 지식재산권 유사 상표 이미지 데이터 (50.27만 장·16.7GB) | H | 미확인 — 이용정책 확인 필요(상표 이미지는 권리자 권리가 별도로 존재) | AI Hub 이용정책 | 약 16.7GB | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=115&topMenu=100&dataSetSn=71764) |
| MusicCaps (음악 캡션 5,521건 — 오디오 미포함, YouTube ID만) | B | 조건부 — 주석은 CC BY-SA 4.0(동일조건). 오디오를 상업 학습에 쓰려면 YouTube 약관·업로더 권리를 따로 확인해야 한다 | CC BY-SA 4.0 (HF 카드 태그·Kaggle 메타데이터) | 2.9MB | [링크](https://huggingface.co/datasets/google/MusicCaps) |
| Free Music Archive (FMA full — 10.6만 트랙·8,104시간, 트랙별 CC) | B | 조건부 — 트랙별 allow_commercial_use 필드를 필터로 써야 한다. 카드의 라이선스별 재생시간 표를 합산하면 **NC 계열이 8,104시간의 90.31%**이고, CC-BY 계열… | HF 태그는 집계값 'cc'. 실제로는 트랙마다 CC-BY 1.0~4.0·CC-BY-NC 계열·CC-BY-ND 계열·CC-BY-SA 계열·CC0·CC-Sampling+·FMA Sound Recording Common Law·Free Art License 등 33종이 붙어 있고, 카드 'Total Duration by License' 표로 비중이 공개돼 있다 | 523.8GB | [링크](https://freemusicarchive.org/) |
| FMA Commercial 16kHz Full (상업 이용 가능 트랙 8,802·531시간·10.5GB) | B | 조건부 — '상업 이용 가능'만 추린 팩이지만 Free Art License(카피레프트)·FMA Sound Recording Common Law(조항 불명확)·CC-Sampling+(샘플링 목… | HF 카드 태그는 cc-by-4.0이지만 **내용은 트랙별 라이선스 10종의 묶음**이다(CC-BY 1.0~4.0·CC0·CC-Sampling+ 1.0·FMA Sound Recording Common Law·Free Art License·Public Domain Mark). 태그를 단일 라이선스로 읽으면 안 된다 | 10.5GB | [링크](https://huggingface.co/datasets/benjamin-paine/free-music-archive-commercial-16khz-full) |
| AudioSet (10초 소리 클립 2,084,320개·527라벨, 오디오는 YouTube) | B | 조건부 — 온톨로지·라벨은 CC BY 4.0으로 상업 이용 가능하지만, 오디오 재사용은 YouTube 약관과 업로더 권리가 별도로 걸린다. 사내 실험은 가능하나 상업 배포 모델의 학습 근거로 … | CC BY 4.0 (HF 카드 태그·공식 어노테이션 라이선스) | 2.44TB | [링크](https://research.google.com/audioset/) |
| Open X-Embodiment (실로봇 궤적 100만+ · 22개 로봇 · 527 스킬, 55개 서브셋) | I | 조건부 — 집계 태그만 보고 상업 이용을 단정하면 안 된다. 구성 데이터셋별 조건을 확인하고 허용분만 필터해야 한다 | HF 카드 태그는 **CC BY 4.0(집계값)**. 실제로는 60개 구성 데이터셋이 각자 라이선스를 갖고 있고(로봇 제조사·대학별), 공식 페이지는 구성별 조건 표를 외부 시트로 안내한다 | 699.0GB | [링크](https://robotics-transformer-x.github.io/) |
| DROID (분산 수집 실로봇 조작 95,658 에피소드 · 350시간 · 564 장면) | I | 조건부 — HF 카드 apache-2.0 표기만 있고 원 배포 약관·LICENSE 파일을 확인하지 못했다. 상업 이용 전 원문 확인 필요 | HF 카드 태그 apache-2.0 | 14.3GB | [링크](https://droid-dataset.github.io/) |
| KorQuAD 1.0 (한국어 기계독해 66,181 QA — 위키백과 문단) | A | 조건부 — ND라 원문 그대로만 쓸 수 있고, 변형한 학습데이터 재배포는 제한된다. 모델 학습 자체는 가능하나 '변형물 배포' 해석에 주의 | HF 카드 태그는 **CC BY-ND 4.0**이나 공식 페이지는 **CC BY-ND 2.0 KR**을 명시한다 | 12.7MB | [링크](https://korquad.github.io/KorQuad%201.0/) |
| KorQuAD 2.1 (한국어 장문 기계독해 102,960 QA · 위키 47,957문서 · 표·HTML 포함) | A | 조건부 — ND. 원문 그대로 사용·모델 학습은 가능하나 변형물 배포에 제약 | HF 카드 태그는 CC BY-ND 4.0 / 공식 페이지는 **CC BY-ND 2.0 KR** | 1.37GB | [링크](https://korquad.github.io/) |
| Emilia (다국어 야외 음성 215.6k시간 — Emilia 101.7k + Emilia-YODAS 113.9k, 한국어 7.5k시간) | B | 조건부 — Emilia 본체(101.7k시간)는 CC BY-NC 4.0, Emilia-YODAS(113.9k시간)만 CC BY 4.0. 상업 경로는 YODAS 부분(영어 92.2k·한국어 7.… | **두 라이선스가 섞여 있다** | 7.17TB | [링크](https://huggingface.co/datasets/Amphion/Emilia-Dataset) |
| GigaSpeech (영어 음성 10,000시간 — 오디오북·팟캐스트·YouTube, XL~XS 6규모) | B | 불가 — 태그(Apache-2.0)와 달리 약관이 비상업·연구·교육용만 허용한다. 상업 이용은 별도 허가 필요 | **HF 카드 태그는 apache-2.0이나 gated 약관은 정반대다** | 3.04TB | [링크](https://github.com/SpeechColab/GigaSpeech) |
| SpokenWOZ (실제 전화 통화 목적지향 대화 5,700건 · 203,074턴 · 249시간 · 8도메인) | B | 불가 — CC BY-NC 4.0(비상업). 상업 이용은 별도 허가 필요 | CC BY-NC 4.0 (공식 배포 페이지·DAMO-ConvAI README) | 15.4GB | [링크](https://spokenwoz.github.io/) |
| SLURP (음성 언어이해 — 실제 녹음 16,521건 · 합성 19,711건 · 18도메인) | B | 조건부 — 텍스트만 쓰면 상업 가능(CC BY 4.0), **오디오를 쓰면 비상업**(CC BY-NC 4.0) | **두 라이선스가 나뉜다** | 6.8GB | [링크](https://github.com/pswietojanski/slurp) |
| DailyTalk (일상 대화 음성 2,541건 — 대화 맥락을 조건으로 하는 TTS용) | B | 조건부 — CC BY-SA 4.0은 상업 이용 자체를 막지 않지만 **동일조건(SA)** 이라 파생 데이터·모델 배포 해석에 주의가 필요하다. '학술용'이라는 문구가 함께 있어 상업 경로에서는… | CC BY-SA 4.0 | 미확인 — Google Drive 폴더로만 배포돼 바이트 수를 API로 확인할 수 없다(파일 목록·용량 표기가 공개돼 있지 않음) | [링크](https://github.com/keonlee9420/DailyTalk) |
| PixMo-Cap (아주 긴 캡션 717,042건 — 사람이 60~90초간 말한 설명을 Claude로 정리) | H | 가능(조건부) — 데이터는 ODC-BY이나 LLM(Claude) 생성 캡션에 Anthropic 상업 약관이 걸린다. 상업 배포 전 두 조건을 함께 확인해야 한다 | ODC-BY 1.0 (카드 'License' 절) | 1.1GB | [링크](https://huggingface.co/datasets/allenai/pixmo-cap) |
| LLaVA-Instruct-150K (GPT-4 생성 멀티모달 지시 15만 건 — 대화·상세설명·복합추론 3종) | H | 조건부 — CC BY 4.0이지만 GPT-4 생성물이라 OpenAI 약관(당시 기준 재사용 제한)이 함께 걸린다. 상업 배포 전 약관 확인 필요 | CC BY 4.0 (HF 카드 태그·카드 'License: Creative Commons Attribution 4.0 International') + 'OpenAI 이용약관을 준수해야 한다'는 조건 | 1.62GB | [링크](https://llava-vl.github.io/) |
| Aya Collection (다국어 지시 513,758,189건 — 44개 데이터셋 템플릿·101개 언어 번역) | A | 조건부 — 카드는 Apache-2.0이나 **원천 44개 데이터셋 각자의 조건이 함께 걸린다**(카드도 원천별 라이선스를 따르라고 안내). 통째로 상업 이용하면 일부 원천에서 위반 | Apache-2.0 (HF 카드 태그) | 155.4GB | [링크](https://cohere.com/research/aya) |
| PixelProse (Gemini 재작성 장문 캡션 1,690만 쌍) | H | 조건부 — 캡션은 CC BY 4.0, 이미지는 원 배포처 조건을 따로 확인해야 한다. 캡션이 Gemini 1.0 Pro Vision 생성물이라 Google 약관도 함께 적용된다 | CC BY 4.0 (HF 카드 태그) | 20.6GB | [링크](https://huggingface.co/datasets/tomg-group-umd/pixelprose) |
| CoSyn-400K (코드 렌더링 합성 문서·차트·표 QA 40.8만 건) | H | 조건부 — ODC-BY는 상업 이용 가능하나 생성물에 Anthropic·OpenAI 약관이 따라붙는다 | ODC-BY 1.0 (카드 License 절·태그) | 67.8GB | [링크](https://huggingface.co/datasets/allenai/CoSyn-400K) |
| OBELICS (인터리브 이미지-텍스트 웹 문서 1억 4,105만 건) | H | 조건부 — 필터링·구성(큐레이션)에 CC BY 4.0, 원문 문서·이미지는 각 사이트 조건을 따른다 | CC BY 4.0 (HF 카드 태그) | 738.1GB | [링크](https://huggingface.co/datasets/HuggingFaceM4/OBELICS) |
| LLaVA-OneVision-Data (멀티모달 SFT 89 config·393만 행) | H | 조건부 — 태그는 Apache-2.0이나 원천에 비상업·재배포 제한 데이터가 섞여 있어 그대로 상업 학습에 쓰면 안 된다 | Apache-2.0 (HF 카드 태그) | 255.5GB | [링크](https://huggingface.co/datasets/lmms-lab/LLaVA-OneVision-Data) |
| Fine-T2I (합성 615만 + 실사 16.8만 T2I 파인튜닝 쌍) | H | 조건부 — 합성분은 Apache-2.0, 실사분은 Pexels/Pixabay/Unsplash 라이선스(상업 허용·원 저작물 재판매 제한)를 따른다 | Apache-2.0 (HF 카드 태그). 실사 168,424장은 Pexels·Pixabay·Unsplash에서 모은 것이라 각 사이트 라이선스가 별도로 적용된다 | 2.33TB | [링크](https://huggingface.co/datasets/ma-xu/fine-t2i) |
| Korean Webtext Edu (한국어 교육가치 선별 웹 코퍼스 8.5GB) | A | 조건부 — 파생물은 MIT, 원본 웹문서는 원 사이트 조건을 따른다 | MIT (HF 카드 태그) | 8.5GB | [링크](https://huggingface.co/datasets/eliceai/korean-webtext-edu) |
| Korean Pretrain Corpus (한국어 6원천 통합 1억 2,886만 행) | A | 조건부 — 원천별 조건 준수 필요. 코드 부분은 저장소 라이선스 필터 없이는 상업 재배포 불가 | 'other' / license_name 'source-specific-licenses-see-scope'. LICENSE-SCOPE.md: FineWeb2·FineWeb-Edu·OpenWebMath는 ODC-By 1.0 + Common Crawl 약관, HPLT2는 CC0 패키징, Wikipedia는 문서별 저작자 표시 + Wikimedia 약관, GitHub 코드는 저장소별(MIT·Apache-2.0·BSD·CC0·Unlicense·ISC). 카드가 '모든 원문의 무제한 상업 재배포를 주장하지 않는다'고 명시한다 | 247.8GB | [링크](https://huggingface.co/datasets/pathcosmos/korean-pretrain-corpus) |
| Orca-Math 한국어 (문장제 193,789문항 · 영문 병기) | E | 조건부 — 상업 이용은 가능하나 배포물에 CC BY-SA 4.0 동일조건이 적용된다 | CC BY-SA 4.0 (HF 카드 태그) | 171.4MB | [링크](https://huggingface.co/datasets/kuotient/orca-math-word-problems-193k-korean) |
| Korean DeepMath with Difficulty (난도·주제 결합 101,874행) | E | 조건부 — 태그는 MIT이나 업스트림 Korean-DeepMath에 라이선스 표기가 없어 보수적으로 취급해야 한다 | MIT (HF 카드 태그) | 37.0MB | [링크](https://huggingface.co/datasets/Seungjun/Korean-DeepMath-with-Difficulty) |
| TinyStories-Korean (한국어 동화 1,539만 행) | A | 조건부 — 번역물은 MIT 표기이나 원본 TinyStories의 조건은 카드에 표기되지 않았다 | MIT (HF 카드 태그) | 3.1GB | [링크](https://huggingface.co/datasets/g0ster/TinyStories-Korean) |
| Korean Instruction Mix (한국어 지시 7종 가중 혼합) | A | 조건부 — CC BY-SA 4.0 동일조건. 구성별 원 조건은 카드가 인용 목록으로 밝힌다 | CC BY-SA 4.0 (HF 카드 태그) | 708.5MB | [링크](https://huggingface.co/datasets/devngho/korean-instruction-mix) |
| FSD50K (소리 이벤트 51,197클립 · 200클래스) | B | 조건부 — 클립 단위로 CC BY-NC를 걸러내야 상업 학습이 성립한다. '데이터셋 라이선스 하나'로 처리하면 위반이다 | CC BY 4.0 | 34.5GB | [링크](https://huggingface.co/datasets/Fhrozen/FSD50k) |
| CC0 Music Captioned (기악곡 9,015곡 + 설명) | B | 조건부 — 원곡이 CC0라고 주장하지만 이 데이터셋 자체의 라이선스 표기가 없어 배포 조건은 불명이다 | 표기 없음 | 294.0GB | [링크](https://huggingface.co/datasets/mrfakename/cc0-music-captioned) |
| LAION Captioned AI Music Snippets (Suno 스니펫 22,200개 + 캡션) | B | 조건부 — Apache 태그는 큐레이션에 붙은 것이고 Suno 생성물의 상업 이용 조건은 Suno 약관을 따로 확인해야 한다 | Apache-2.0 (HF 카드 태그) | 664.0GB | [링크](https://huggingface.co/datasets/laion/captioned-ai-music-snippets) |
| HotpotQA (다중홉 QA 203,109행 — distractor·fullwiki) | I | 가능 (CC BY-SA 4.0 — 상업 이용은 허용되나 2차 저작물 재배포 시 동일조건 유지) | CC BY-SA 4.0 (HF 카드 태그) | 746.6MB | [링크](https://huggingface.co/datasets/hotpotqa/hotpot_qa) |
| AI Hub 교과 단계별 교과 데이터 (텍스트 56.2만 문장 · 이미지 31.1만 장) | A | 미확인 — 이용정책 확인 필요(교과서 저작권을 구매한 2차 저작물이라 재배포 조건을 별도 확인해야 한다) | AI Hub 이용정책 | 미확인 — 승인 후 파일 목록 공개(AI Hub 정책) | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=71855) |
| AI Hub 국어 교과 지문형 문제 데이터 (10,270세트) | A | 미확인 — 이용정책 확인 필요 | AI Hub 이용정책 | 미확인 — 승인 후 파일 목록 공개 | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=71857) |
| AI Hub 수학 교과 문제-풀이과정 데이터 (20,319세트) | E | 미확인 — 이용정책 확인 필요 | AI Hub 이용정책 | 미확인 — 승인 후 파일 목록 공개 | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=71859) |
| AI Hub 동아시아 고전 스토리 데이터 (한·중·일 891작품 · 14,197단락) | G | 미확인 — 이용정책 확인 필요 | AI Hub 이용정책 | 미확인 — 승인 후 파일 목록 공개 | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=71836) |
| AI Hub 학생 핵심역량 분석 교육 데이터 (수업기록 140,359건) | G | 미확인 — 이용정책 확인 필요. 학생 관찰 기록이라 개인정보 처리 조건 확인이 선행돼야 한다 | AI Hub 이용정책 | 미확인 — 승인 후 파일 목록 공개 | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=584) |
| AI Hub 초거대 언어모델 신뢰성 벤치마크 (평가 33,000 · 학습 50,000) | A | 미확인 — 이용정책 확인 필요 | AI Hub 이용정책 | 미확인 — 승인 후 파일 목록 공개 | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=71760) |
| AI Hub 서술형 글쓰기 평가 데이터 (원천 4만 · 평가 8만 · 피드백 4만) | I | 미확인 — 이용정책 확인 필요(학생 글이라 개인정보 조건 확인 선행) | AI Hub 이용정책 | 미확인 — 승인 후 파일 목록 공개 | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=71818) |
| People's Speech | B | 가능하나 클립별 라이선스가 달라 개별 확인 필요 | CC BY 2.0 / 2.5 / 3.0 / 4.0 및 CC BY-SA 3.0 / 4.0 혼합 | 2.1TB | [링크](https://huggingface.co/datasets/MLCommons/peoples_speech) |
| AI Hub 한국어 음성 (KsponSpeech) | B | 2차 저작물(모델·서비스)은 영리 활용 가능, 데이터셋 자체 판매·상업 이용은 수행기관 협의 필요 | AI Hub 이용약관 (개방 데이터) | 123GB | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?aihubDataSe=data&currMenu=115&dataSetSn=123&topMenu=100) |
| The Stack v2 | C | 코드별 라이선스에 따름 — copyleft 코드 포함, 필터링 필요 | 원본 저장소별 라이선스 + BigCode Terms of Use (HF 태그 'other') | 131.7GB | [링크](https://huggingface.co/datasets/bigcode/the-stack-v2) |
| arXiv (메타데이터·전문 일괄 배포) | F | 논문별 라이선스 확인 필요 — 기본 라이선스는 재배포 불가 | 논문별 라이선스 (arXiv 기본 라이선스는 배포 권한 위임 아님) | 미확인 | [링크](https://info.arxiv.org/help/bulk_data.html) |
| PubMed Central Open Access Subset | F | 논문별 라이선스에 따름 — NC 논문 제외 필요 | 논문별 CC 라이선스 (CC BY, CC BY-NC 등 혼합) | 미확인 | [링크](https://www.ncbi.nlm.nih.gov/pmc/tools/openftlist/) |
| GLUE | G | 태스크별 원 라이선스 확인 필요 | 태스크별 상이 (HF 태그 'other') | 162.2MB | [링크](https://huggingface.co/datasets/nyu-mll/glue) |
| MultiNLI | G | 가능 (출처 표시) | CC BY 3.0 / CC BY-SA 3.0 / MIT 등 혼합 | 224.0MB | [링크](https://huggingface.co/datasets/nyu-mll/multi_nli) |
| AI Hub 판결서 익명처리 데이터 | G | 2차 저작물 영리 활용 가능, 원본 재배포 불가 | AI Hub 이용약관 | 미확인 | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?aihubDataSe=data&currMenu=115&dataSetSn=71968&topMenu=100) |
| AI Hub OCR 데이터(옛한글) | G | 2차 저작물 영리 활용 가능, 원본 재배포 불가 | AI Hub 이용약관 | 미확인 | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=71295) |
| AI Hub 대용량 손글씨 OCR 데이터 | H | 2차 저작물 영리 활용 가능 | AI Hub 이용약관 | 미확인 | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?dataSetSn=605) |
| AI Hub OCR 데이터(금융 및 물류) | H | 2차 저작물 영리 활용 가능 | AI Hub 이용약관 | 미확인 | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?aihubDataSe=data&currMenu=&dataSetSn=71301&topMenu=) |
| MS MARCO | I | 명시적 라이선스 없음 — 상업 이용 전 문의 필요 | 라이선스 부여 없음 (무상 제공, MSR 약관) | 2.3GB | [링크](https://microsoft.github.io/msmarco/) |
| 모두의 말뭉치 (국립국어원) | A | 제한적 — 영리 행위 금지 조항, 상업 활용은 별도 확인·승인 필요 | 국립국어원 말뭉치 이용 약정 (CC 라이선스 아님) | 미확인 | [링크](https://corpus.korean.go.kr/) |
| AI Hub 한국어 멀티세션 대화 | A | 2차 저작물 영리 활용 가능, 원본 재배포 불가 | AI Hub 이용약관 | 미확인 | [링크](https://www.aihub.or.kr/aihubdata/data/view.do?currMenu=115&dataSetSn=71630&topMenu=100) |
| AI Hub 생성형AI 일상대화 한국어 멀티세션 데이터 | A | 2차 저작물 영리 활용 가능, 원본 재배포 불가 | AI Hub 이용약관 | 미확인 | [링크](https://aihub.or.kr/aihubdata/data/view.do?dataSetSn=71678) |
| AI Hub 감성 대화 말뭉치 | B | 2차 저작물 영리 활용 가능, 원본 재배포 불가 | AI Hub 이용약관 | 미확인 | [링크](https://aihub.or.kr/aihubdata/data/view.do?aihubDataSe=data&currMenu=&dataSetSn=86&topMenu=) |
| LeanDojo Benchmark 4 (mathlib4 추출 정리·전제) | E | 미확인 (원본 Zenodo 약관 확인 필요) | CC BY 2.0 (HF 미러 태그) / 원본 Zenodo 약관 별도 확인 필요 | 215.8MB | [링크](https://github.com/lean-dojo/LeanDojo) |
| NASA Technical Reports Server (NTRS) | F | 문서별 판단 필요 (정부 이용 허용 판정 레코드 다수) | 레코드별 상이 (API copyright.determinationType 예: GOV_PUBLIC_USE_PERMITTED) | 미확인 | [링크](https://ntrs.nasa.gov/) |
| KoAlpaca v1.1a (한국어 지시·답변 SFT) | A | 주의 — 저장소는 Apache-2.0이나 파생 원천 데이터의 비상업 조건이 번역물에 승계될 수 있음 | Apache-2.0 (KoAlpaca GitHub 저장소) / HF 카드에 라이선스 태그 없음 | 12.9MB | [링크](https://huggingface.co/datasets/beomi/KoAlpaca-v1.1a) |
| ko_wikidata_QA (한국어 위키데이터 기반 QA) | A | 모델 학습 후 상업 이용 가능 / 데이터 원본 재판매·직접 상업 이용 불가 | HF 카드에 라이선스 태그 없음 | 144.2MB | [링크](https://huggingface.co/datasets/Maywell/ko_wikidata_QA) |
| AI Hub 감성 및 발화 스타일별 음성합성 데이터 | B | 모델 학습·서비스 가능, 데이터 원본 재배포 불가 (AI Hub 약관) | AI Hub 이용약관 (개방 데이터, 내국인 신청·승인 필요) | 미확인 | [링크](https://aihub.or.kr/aihubdata/data/view.do?dataSetSn=466) |
| AI Hub 다화자 음성합성 데이터 | B | 모델 학습·서비스 가능, 데이터 원본 재배포 불가 | AI Hub 이용약관 (개방 데이터, 내국인 신청·승인 필요) | 미확인 | [링크](https://aihub.or.kr/aihubdata/data/view.do?dataSetSn=542) |
| AI Hub 화자 인식용 음성 데이터 | B | 모델 학습·서비스 가능, 데이터 원본 재배포 불가 | AI Hub 이용약관 (개방 데이터, 내국인 신청·승인 필요) | 미확인 | [링크](https://aihub.or.kr/aihubdata/data/view.do?dataSetSn=537) |
| AI Hub 한국어 방언 발화 (경상도) | B | 모델 학습·서비스 가능, 데이터 원본 재배포 불가 | AI Hub 이용약관 (개방 데이터, 내국인 신청·승인 필요) | 미확인 | [링크](https://aihub.or.kr/aihubdata/data/view.do?dataSetSn=119) |
| 대한민국 판례 데이터셋 (국가법령정보센터 Open API 전체) | G | 조건부 (OpenRAIL 사용제한 조항 및 원천 공공데이터 이용조건 확인 필요) | OpenRAIL (HF 카드 태그) | 528.9MB | [링크](https://huggingface.co/datasets/joonhok-exo-ai/korean_law_open_data_precedents) |
| 법제처 국가법령정보 공동활용 OPEN API | G | 조건부 (공공데이터 개방 취지상 활용 가능, 원문 조건 확인 필요) | 공공데이터의 제공 및 이용활성화에 관한 법률에 따른 개방(법제처). 화면에 공공누리 유형 표기는 없어 출처 표시 후 이용하는 것이 안전 | 미확인 | [링크](https://open.law.go.kr/LSO/openApi/guideResult.do) |
| AI Hub 다화자 가창 데이터 | I | 모델 학습·서비스 가능, 데이터 원본 재배포 불가 | AI Hub 이용약관 (개방 데이터, 내국인 신청·승인 필요) | 미확인 | [링크](https://aihub.or.kr/aihubdata/data/view.do?dataSetSn=465) |
| FeTaQA (표 → 자유서술 답변 생성) | I | 조건부 — 원본 CC BY-SA(동일조건변경허락) 조건을 따라야 함 | HF 미러 카드 mit / 원본 GitHub Yale-LILY/FeTaQA는 CC-BY-SA-4.0 (GitHub API) | 19.6MB | [링크](https://github.com/Yale-LILY/FeTaQA) |
| AI Hub 주요 영역별 회의 음성인식 데이터 | B | 모델 학습·서비스 가능, 데이터 원본 재배포 불가 | AI Hub 이용약관 (개방 데이터, 내국인 신청·승인 필요) | 미확인 | [링크](https://aihub.or.kr/aihubdata/data/view.do?dataSetSn=464) |

조건부의 대표 유형과 대응 방법

| 유형 | 예 | 대응 |
|---|---|---|
| 승인·신청 기반 (AI Hub·모두의 말뭉치·정부 포털) | AI Hub 전 항목, KIPRISPlus, DART | 승인 후 이용정책의 상업 조항을 문서로 확인하고 `commercial` 필드를 실측값으로 교체 |
| 집계 라이선스 (하위·파일별 조건) | FMA(트랙별 33종)·Objaverse(객체별)·Cauldron·FineVision·Aguvis | 파일/객체 단위 라이선스 필드로 NC·ND를 **코드로 제거**한 뒤 사용 |
| 출처 표시 외 추가 조건 (SA·ODbL 등) | Wikipedia·TabFact·MusicCaps·BeIR 일부 | 동일조건 공개 의무를 배포물에 반영 |
| 부분 비상업 | AlphaFold DB(Kinome)·korean-pretrain-code(저장소별) | 비상업 부분만 제외 |
| 코드/데이터 라이선스 분리 | NL2Bash·CommitChronicle·korean-pretrain-code | 데이터 조건만 따르고 코드는 별도 관리 |

## 4. 제외 (EXCLUDED) — 학습 코퍼스에 넣지 않는다

| 사유 | 데이터셋 | 분야 | 근거 |
|---|---|---|---|
| UNKNOWN | CulturaX | A | 라이선스 미확인 |
| EVAL_ONLY | KMMLU (Korean Massive Multitask Language Understanding) | A | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| LICENSE_RESTRICTED | 나무위키 추출 코퍼스 (namuwiki-extracted) | A | license_category 연구용(비상업) |
| EVAL_ONLY | BigCodeBench (실무 라이브러리 호출 코드 생성 벤치마크) | C | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | LiveCodeBench (출제 시점 분리 경쟁 프로그래밍 벤치마크) | C | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | SWE-bench Multilingual (9개 언어 저장소 이슈 해결) | C | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | Spider 2.0-Lite (엔터프라이즈 text-to-SQL 워크플로) | C | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | CRUXEval (코드 실행 추론 벤치마크) | C | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | Commit0 (라이브러리 처음부터 구현 벤치마크) | C | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | DebugBench (버그 수정 능력 벤치마크) | C | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | ClassEval (클래스 단위 코드 생성 벤치마크) | C | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| UNKNOWN | QM9 (분자 양자화학 물성 데이터셋) | F | 라이선스 미확인 |
| EVAL_ONLY | ChemBench (화학·재료 LLM 평가 벤치마크) | F | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| UNKNOWN | BioASQ (생의학 의미검색·질의응답 챌린지 데이터) | F | 라이선스 미확인 |
| UNKNOWN | DART 전자공시 OpenAPI (한국 기업 공시 원문·재무제표) | G | 라이선스 미확인 |
| LICENSE_RESTRICTED | UGround-V1-Data (GUI 시각 grounding 1.3M 스크린샷·1,000만 요소) | D | license_category NC |
| UNKNOWN | ShowUI-desktop-8K (PC GUI grounding 7,496건) | D | 라이선스 미확인 |
| UNKNOWN | ShowUI-web (웹 GUI grounding 21,988건) | D | 라이선스 미확인 |
| UNKNOWN | AndroidControl (안드로이드 화면-행동 궤적 15,283 에피소드) | D | 라이선스 미확인 |
| EVAL_ONLY | τ-bench (도구·사용자 상호작용 에이전트 벤치마크, 165과제) | D | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | SWE-bench Verified (사람 검증 500 이슈) | D | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | Mind2Web 2 (장기 웹 탐색 130과제, Agent-as-a-Judge) | D | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | AI Hub 벤치마크 데이터 — 한국어 에이전트·SWE·도구호출 평가 (ko-arena-hard·ko-BFCL·ko-tau2) | D | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | LongBench (장문 이해 21과제·4,750문항) | A | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | LongBench v2 (장문 심층 추론 503문항) | A | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | ∞Bench (InfiniteBench, 10만+ 토큰 장문 12과제) | A | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| UNKNOWN | ProofWriter (자연어 논리 추론 845,496건) | A | 라이선스 미확인 |
| EVAL_ONLY | FOLIO (1차 논리 기반 자연어 추론 1,204건) | A | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | MuSR (상식 다단계 추론 756문항) | A | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | AI Hub 한국어 다중 문맥 이해 벤치마크 (4K~128K, 2,766건) | A | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| UNKNOWN | ActivityNet Captions (장편 영상 구간 캡셔닝 19,811편) | I | 라이선스 미확인 |
| UNKNOWN | YouCook2 (요리 절차 영상·단계 문장 4,650건) | I | 라이선스 미확인 |
| LICENSE_RESTRICTED | TabMWP (표+문장 수리 추론, 원본 38,431문제) | I | license_category NC |
| EVAL_ONLY | SheetCopilot (스프레드시트 조작 벤치마크 221과제·28워크북) | I | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| LICENSE_RESTRICTED | ShapeNetCore v2 (3D CAD 55카테고리·약 5.1만 모델, 비상업) | H | license_category 연구용(비상업) |
| LICENSE_RESTRICTED | AudioCaps (10초 오디오 캡션 51,812건·AudioSet 파생) | B | license_category NC |
| LICENSE_RESTRICTED | Clotho v2 (오디오 캡션 5,929클립·클립당 5캡션, 비상업) | B | license_category NC |
| LICENSE_RESTRICTED | NuminaMath-CoT 한국어 번역판 (859,494행·CC BY-NC) | E | license_category NC |
| EVAL_ONLY | Omni-MATH (경시 수학 4,428문제·33개 세부분야·10난도, 평가 전용) | E | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | MedQA (USMLE 4지선다 11,451문항) | F | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | GPQA (대학원 수준 Google-proof 448문항, Diamond 198) | F | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | MedExpQA (스페인 MIR 기반 다국어 의학 QA 622문항×4개 언어) | F | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | CyberSecEval 2 (취약 코드 생성 평가 — autocomplete·instruct 8개 언어 1,916문항씩) | I | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | SecBench (사이버보안 벤치마크 — 공개 3,000문항, 원 셋 4.7만 문항·중/영) | I | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | CTIBench (사이버 위협 인텔리전스 6과제 — CVE→CWE 매핑·CVSS 점수·위협 행위자 귀속) | I | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | CyberMetric (사이버보안 지식 4규모 — 80·500·2,000·10,000문항) | I | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| UNKNOWN | AgiBot World Beta (실로봇 100만+ 궤적 · 2,976시간 · 100대 로봇, 32.7TB·gated) | I | 라이선스 미확인 |
| EVAL_ONLY | LegalBench (영어 법률 추론 162태스크 · 91,750행, 40개 기여자) | G | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| UNKNOWN | KoFinQA (한국어 금융 QA 2,789건 — FinQA 영어·한국어·혼용 3판) | I | 라이선스 미확인 |
| LICENSE_RESTRICTED | Financial PhraseBank (금융 감성 4,846문장 — 주석 일치율 4단계) | I | license_category NC |
| LICENSE_RESTRICTED | Seamless Interaction (대면 상호작용 4,000시간+ · 참가자 4,000명+ · 영상·음성·표정·몸짓 동시 수집) | B | license_category NC |
| UNKNOWN | Spoken-SQuAD (음성 기계독해 — SQuAD 문단을 TTS로 읽힌 42,462문항 + WER 변형 2종) | B | 라이선스 미확인 |
| EVAL_ONLY | OSWorld-G (GUI grounding 564표본 — 텍스트 매칭·요소 인식·레이아웃·정밀 조작·거절 5축) | D | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | UI-Vision (데스크톱 GUI 주석 5,790건 · 앱 83종 — 요소·레이아웃·행동 3과제) | D | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| COPYLEFT | WaveUI (UI 요소 검출·grounding 79,412건 — 출처 3종 혼합, 라이선스 출처별) | D | 카피레프트(GPL 계열) — 데이터만 분리해 상업 이용할 근거 없음 |
| UNKNOWN | Rico (안드로이드 UI 72,219화면 · 앱 9,772종 — 뷰계층·레이아웃 벡터·상호작용 궤적) | D | 라이선스 미확인 |
| EVAL_ONLY | MMMU (대학 수준 다분야 멀티모달 11,550문항 — 6대분야·30과목·183세부·이미지 30종) | H | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| LICENSE_RESTRICTED | ShareGPT4V (캡션 1,348,926건 — GPT4-Vision 10.2만 + ShareCaptioner 124.7만) | H | license_category NC |
| EVAL_ONLY | ChartQAPro (차트 QA 1,948문항 · 차트 1,341개 · 출처 157곳 — 객관식·대화·가정·답불가 혼합) | H | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | MathVista (시각 맥락 수학 추론 6,141문항 — 31개 데이터셋 통합·7개 추론능력·3개 신규셋) | H | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | BLINK (핵심 시각 지각 3,807문항 — 고전 CV 14과제 재구성, 사람 95.70% vs GPT-4V 51.26%) | H | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | SciEval (과학 연구능력 4차원 평가 27,533문항 — 객관식+주관식+동적 하위셋) | F | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| LICENSE_RESTRICTED | MegaScience (과학 추론 SFT 1,253,230건 — NaturalReasoning·Nemotron-Science·TextbookReasoning 선별 혼합) | F | license_category NC |
| LICENSE_RESTRICTED | TextbookReasoning (대학 교재 12,000권 기반 과학 추론 651,840문항 — 7개 분야) | F | license_category NC |
| LICENSE_RESTRICTED | JourneyDB (Midjourney 생성 이미지 443만 장 + 프롬프트·VQA) | H | license_category NC |
| EVAL_ONLY | T2I-CompBench 프롬프트 (속성·관계 정합성 평가 9,900개) | H | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| LICENSE_RESTRICTED | Korean Olympiad TDCS 3K (올림피아드 수학 균형 3,300문항) | E | license_category NC |
| LICENSE_RESTRICTED | WavCaps (오디오 캡션 403,050클립 · 연구 전용) | B | license_category NC |
| LICENSE_RESTRICTED | MagicHub 한국어 대화 음성 (7쌍 화자 22대화 · 5.22시간) | B | license_category NC |
| EVAL_ONLY | FRAMES (RAG 사실성·검색·추론 평가 824문항) | I | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | SimpleQA Verified (짧은 사실 질의 1,000문항) | I | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | GAIA (도구를 쓰는 범용 비서 벤치마크 · 3단계 · gated) | D | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | MGSM (다국어 초등 문장제 250문항 × 11언어) | A | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | MMMLU (MMLU 14개 언어 번역판 196,588문항) | A | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | FLORES+ (195개 언어권 병렬 번역 평가셋) | A | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | Belebele (122개 언어 독해 4지선다 109,800문항) | A | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | WMT24++ (55개 언어쌍 번역 평가 54,890문장) | A | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | OpenAI MRCR (장문 다중 니들 2,400표본 · 최대 100만 토큰) | A | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| TRAINING_BANNED | 조선왕조실록 (국사편찬위원회 원문·국역 열람 서비스) | G | 카탈로그 training: '불가(현 상태) — 열람·검색만 제공되고 학습용 코퍼스 배포가 없다' |
| LICENSE_RESTRICTED | ESC-50 (Environmental Sound Classification) | B | license_category 연구용(비상업) |
| EVAL_ONLY | SWE-bench | C | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | HumanEval | C | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ENVIRONMENT | OSWorld (Ubuntu VM 실행 환경·과제) | D | 평가 실행 환경·과제 정의 — 학습 데이터가 아니다 |
| EVAL_ENVIRONMENT | OSWorld v2 Tasks | D | 평가 실행 환경·과제 정의 — 학습 데이터가 아니다 |
| EVAL_ONLY | ScreenSpot-v2 | D | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | ScreenSpot-Pro | D | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| LICENSE_RESTRICTED | SciQ | F | license_category 연구용(비상업) |
| LICENSE_RESTRICTED | OpenStax 교과서 | F | license_category 연구용(비상업) |
| LICENSE_RESTRICTED | PKU-SafeRLHF | G | license_category 연구용(비상업) |
| UNKNOWN | LAION-2B (영어 서브셋) | H | 라이선스 미확인 |
| UNKNOWN | Conceptual Captions (CC3M/CC12M) | H | 라이선스 미확인 |
| UNKNOWN | COCO 2017 (객체 검출·캡셔닝) | H | 라이선스 미확인 |
| UNKNOWN | Open Images V7 | H | 라이선스 미확인 |
| COPYLEFT | ChartQA | H | 카피레프트(GPL 계열) — 데이터만 분리해 상업 이용할 근거 없음 |
| LICENSE_RESTRICTED | MAESTRO (MIDI and Audio) | I | license_category 연구용(비상업) |
| UNKNOWN | Kinetics 400/600/700 | I | 라이선스 미확인 |
| EVAL_ENVIRONMENT | WebArena (자체 호스팅 웹 환경·과제) | D | 평가 실행 환경·과제 정의 — 학습 데이터가 아니다 |
| EVAL_ENVIRONMENT | VisualWebArena (멀티모달 웹 과제) | D | 평가 실행 환경·과제 정의 — 학습 데이터가 아니다 |
| EVAL_ENVIRONMENT | WorkArena (+WorkArena++) | D | 평가 실행 환경·과제 정의 — 학습 데이터가 아니다 |
| LICENSE_RESTRICTED | WebLINX (대화형 웹 내비게이션 데모) | D | license_category 연구용(비상업) |
| EVAL_ENVIRONMENT | Terminal-Bench (터미널 과제·실행 환경) | D | 평가 실행 환경·과제 정의 — 학습 데이터가 아니다 |
| COPYLEFT | NL2Bash (자연어→Bash 명령 코퍼스) | D | 카피레프트(GPL 계열) — 데이터만 분리해 상업 이용할 근거 없음 |
| EVAL_ENVIRONMENT | AndroidWorld (Android 조작 환경·과제) | D | 평가 실행 환경·과제 정의 — 학습 데이터가 아니다 |
| EVAL_ENVIRONMENT | Windows Agent Arena (WAA) | D | 평가 실행 환경·과제 정의 — 학습 데이터가 아니다 |
| EVAL_ONLY | OlympiadBench (경시 수학·물리) | E | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | TheoremQA (정리 기반 STEM QA) | E | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| UNKNOWN | MiniF2F (경시 수학 형식 증명 벤치마크) | E | 라이선스 미확인 |
| UNKNOWN | NASA PCoE 데이터 저장소 (C-MAPSS 터보팬 등) | F | 라이선스 미확인 |
| EVAL_ONLY | Berkeley Function Calling Leaderboard (BFCL) | A | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | KUDGE (한국어 LLM 판정·보상모델 메타평가) | A | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| LICENSE_RESTRICTED | KSS (Korean Single Speaker Speech Dataset) | B | license_category 연구용(비상업) |
| LICENSE_RESTRICTED | ClovaCall (한국어 콜센터 목적지향 대화 음성) | B | license_category 연구용(비상업) |
| UNKNOWN | K-EmoCon (대화 중 연속 감정 멀티모달) | B | 라이선스 미확인 |
| EVAL_ONLY | KoBBQ (한국어 사회 편향 평가) | G | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | HAE-RAE Bench 1.1 (한국 문화·맥락 이해 평가) | G | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| LICENSE_RESTRICTED | Open Korean Historical Corpus (한국사·고전 통합 코퍼스) | G | license_category 연구용(비상업) |
| UNKNOWN | InfographicVQA (인포그래픽 문서 VQA) | H | 라이선스 미확인 |
| LICENSE_RESTRICTED | MTG-Jamendo Dataset (음악 오토태깅) | I | license_category 연구용(비상업) |
| LICENSE_RESTRICTED | CreativePSD (레이어 구조·도구 호출 궤적 디자인 데이터) | I | license_category 연구용(비상업) |
| EVAL_ONLY | BEIR (이질적 정보검색 제로샷 벤치마크) | I | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| UNKNOWN | Ko-StrategyQA (한국어 멀티홉 질의응답) | I | 라이선스 미확인 |
| UNKNOWN | HiTab (계층형 표 질의응답) | I | 라이선스 미확인 |
| EVAL_ONLY | SpreadsheetBench (실무 스프레드시트 조작) | I | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | SpreadsheetBench 2 (업무 워크플로 단위 스프레드시트) | I | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | TableBench (표 QA 추론 복잡도 벤치마크) | I | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| UNKNOWN | Camera-GrandStaff (촬영 왜곡 GrandStaff) | I | 라이선스 미확인 |
| UNKNOWN | PrIMuS (단선율 악보 OMR) | I | 라이선스 미확인 |
| UNKNOWN | Camera-PrIMuS (촬영 왜곡 PrIMuS) | I | 라이선스 미확인 |
| EVAL_ONLY | DIHARD III (화자분리 난도 벤치마크) | B | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| EVAL_ONLY | HRM8K (한·영 수학 추론 벤치마크) | E | eval_only.json exclusive — 벤치마크/학습 금지 명시 |
| UNKNOWN | GSM8K-ko (한국어 번역 초등 문장제) | E | 라이선스 미확인 |

## 5. 투입 절차 (권장 순서)

1. 아래 '안전' 표의 항목 id만 학습 목록으로 뽑는다(내부 카탈로그에서는 `safe[].id`).
2. `holdout_scope`가 있는 항목은 그 분할을 제거한다(SWE-bench Verified·GSM8K test처럼 표준 평가 분할 포함).
3. 조건부를 추가할 때는 조건을 **스크립트로** 강제한다(예: FMA는 `allow_commercial_use == 1`).
4. 코퍼스 토큰화 전에 평가셋 n-gram(어절 13-gram) 겹침을 점검한다.
5. GPQA·BIG-bench 계열 canary string이 코퍼스에 없는지 문자열 검색으로 확인한다.
6. 상업 출시 전, 각 원문 라이선스 페이지를 다시 열어 조항 변경을 확인한다.

## 6. 알려진 함정 (이 세트를 만들며 확인한 것)

- **MIT인데 학습 금지**: ChemBench는 MIT 라이선스지만 카드가 `DO NOT USE FOR TRAINING`을 명시한다. R2가 R7보다 먼저 걸리도록 만든 이유다.
- **집계 태그 단일 라이선스 가정 금지**: FMA full은 HF 태그가 `cc`, 개별 트랙은 33종이며 NC가 재생시간의 90.31%다.
- **오디오는 라벨과 권리가 다르다**: AudioSet·AudioCaps·MusicCaps는 라벨은 CC라도 클립은 YouTube 영상에서 잘라 온 것이라 재배포가 불가하다.
- **비상업 커스텀 라이선스**: Clotho는 표준 CC가 아니라 Tampere University의 커스텀 라이선스(`other-at`)로, 상업적 이용을 문장으로 금지한다.
- **gated ≠ 자유**: GPQA는 CC BY 4.0이지만 gated 승인·암호 zip·canary string이 붙어 사실상 재배포 불가다.
- **같은 데이터의 두 판**: NuminaMath 한국어판은 MIT(OLAIR 539k)와 CC BY-NC(ChuGyouk 859k)가 공존한다. 상업 경로는 MIT판만 쓴다.
