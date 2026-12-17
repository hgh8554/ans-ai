# Google TPU Research Cloud — application draft (copy & paste)

Status: **draft, not submitted.** Everything in the “paste this” blocks is plain English ready for the
TRC interest form at <https://sites.research.google/trc>. Fill the placeholders marked `YOUR_GCP_PROJECT_ID`, read the
submission notes at the bottom, then submit.

---

## 1. Applicant fields

| Form field | What to enter |
|---|---|
| **Affiliation** | `Independent researcher — ANS AI project`  (the field is free text; a school or club name may be used instead — see note 5) |
| **Job title / role** | `Researcher and developer` |
| **Country** | Republic of Korea |
| **Google Cloud project ID** | `YOUR_GCP_PROJECT_ID` — must exist before submission and have billing enabled (note 2) |
| **Project / repository URL** | `https://github.com/hgh8554/ans-ai` |
| **How did you hear about the TRC program?** | `Through Google's public Cloud TPU documentation and the TRC site while looking for compute to scale an open from-scratch language model.` |

---

## 2. Project title

```
ANS AI: from-scratch Korean-first multilingual foundation models (scale-up of ANS-2 352.8M to ANS-3 1B–3B on TPU)
```

---

## 3. Project description (paste this)

```
ANS AI is a research project building Korean-first multilingual foundation models entirely from
scratch. No third-party pretrained weights are used at any stage: we train our own byte-level BPE
tokenizer, our own decoder-only language model, our own image-generation stack (VAE + rectified-flow
diffusion transformer) and our own speech stack (Conformer-CTC recogniser, FastSpeech-style TTS,
HiFi-GAN-mini vocoder). The goal is to find out how much capability a small team can reach with a
Korean-centred data mix when every component is trained and auditable end to end, and to release the
whole thing openly under Apache-2.0.

Current progress (all measured on a single rented 48 GB GPU):

- ANS-2, a 352,764,928-parameter decoder-only model (d_model 1024, 24 layers, 16 heads, 1024 context,
  48k BPE vocab trained on 552M characters of our corpus): trained 1,037,205,504 tokens of a 1.59B-token
  openly licensed corpus in 13.0 hours at ~22,200 tokens/s, final training loss 3.017. A chat /
  reasoning / tool-call supervised fine-tuning stage over 403,990 conversations (84.5M tokens, 17
  source configs, Korean and English with Chinese and Japanese additions) is running now.
- ANS-VisionGen: a from-scratch 15.7M-parameter VAE (256x256x3 <-> 32x32x4) trained on 463,872 images,
  reconstruction PSNR 26.32 dB, plus a 70.5M-parameter rectified-flow DiT conditioned on frozen ANS-2
  hidden states.
- ANS-Voice: a 48.01-hour, 20,656-utterance, six-language corpus (Korean 50%, English 25%, Chinese
  15%, Japanese/Spanish/French 10%) prepared with a single shared 4,329-symbol vocabulary and language
  tags, smoke-tested end to end; full STT/TTS/vocoder training is queued.
- Data work: 375 openly licensed datasets surveyed from official provider pages and the Hugging Face
  API, catalogued in a 15-field schema, triaged for commercial training (132 safe / 112 conditional /
  131 excluded with a per-item reason), with 110 datasets frozen as evaluation-only so benchmarks
  cannot leak into training.

Why we need TPUs: 352.8M parameters in 13 GPU-hours proved that the recipe — tokenizer, data mix,
architecture, loss curve — works, but it is not a scale at which a from-scratch Korean-first model is
actually useful. The next step, ANS-3 at 1B–3B parameters, needs roughly 6–50x the compute of the run
above, and the scientific question is a scaling study, not a single run: how width/depth, token
budget per parameter, Korean-to-English data ratio and multilingual balance trade off between 1B and
3B. On one GPU that study costs months of rental time and serialises the experiments. A TPU pod lets
us run the sweep in parallel, keep the whole data pipeline resident in GCS, and iterate in days.

Planned use of the quota (first 3 months): port the training loop from PyTorch/CUDA to PyTorch/XLA
(single-host v5e slice first, then a multi-host pod), re-tokenise the corpus once into GCS in our own
uint16 format, train ANS-3 at 1B as the reference run, then run a controlled scaling sweep at 1B–3B
with fixed token budgets (20 tokens per parameter target) and matched evaluation. Everything runs on
the ANS architecture already published in our repository; the training code, configs and logs are
written to be released with the results.

Release plan: code, configs, data manifests and evaluation scripts under Apache-2.0 on GitHub
(github.com/hgh8554/ans-ai), a technical report with the scaling curves and benchmark table
(KMMLU, KoBEST, KLUE, HAE-RAE for Korean; HellaSwag, ARC and MMLU-style subsets for English; our own
held-out math and code sets), and the ANS-3 checkpoints for research use. We will acknowledge the
program as "Research supported with Cloud TPUs from Google's TPU Research Cloud (TRC)".
```

*(≈2,900 characters — trim the bullet list if the form has a shorter limit.)*

---

## 4. Short version (if the form only takes a few sentences)

```
We train Korean-first multilingual foundation models entirely from scratch (no third-party pretrained
weights): our own tokenizer, a 352.8M decoder-only model (ANS-2) that consumed 1.04B tokens in 13 GPU-
hours, a from-scratch VAE+DiT image generator and a six-language STT/TTS stack, plus a 375-dataset
openly licensed catalog. We ask for TPU quota to scale ANS-2 to a 1B–3B ANS-3 and run a scaling study
(width/depth, token budget, Korean-English mix) that is impossible on a single rented GPU. All code and
results will be released under Apache-2.0 at github.com/hgh8554/ans-ai, with a technical report and
Korean/English benchmark tables.
```

---

## 5. 한국어 요약 (본인 확인용 — 폼에는 넣지 않음)

**신청 대상**: Google TPU Research Cloud (TRC) — 연구자에게 Cloud TPU를 무료로 대주는 프로그램.

**한 줄 요약**: 남의 사전학습 가중치 없이 한국어 우선 다국어 기반 모델(현재 352.8M)을 직접 학습했고,
이를 1B~3B로 키우는 스케일링 연구를 위해 TPU가 필요하다.

**폼에 들어가는 핵심 4가지**
1. **지금까지 한 것**: 352.8M 자체 모델로 13시간 동안 1.04B 토큰 학습(loss 3.017, 22,200 tok/s) ·
   40만 대화 SFT 진행 중 · 자체 VAE(PSNR 26.32 dB)+DiT 이미지 생성 · 6개 언어 48시간 음성 코퍼스 ·
   공개 데이터셋 375종 카탈로그와 라이선스 3분류.
2. **왜 TPU인가**: 1B~3B는 지금의 6~50배 연산. GPU 한 장으로는 실험을 직렬로 몇 달 걸려야 하는데,
   TPU Pod면 폭·깊이·데이터 배합 스윕을 병렬로 돌려 며칠 만에 끝낼 수 있다.
3. **무엇을 할 것인가**: PyTorch/XLA로 학습 루프 이식 → v5e 단일 호스트 검증 → 멀티호스트 Pod에서
   1B 기준 학습 → 1B~3B 스케일링 스윕 → 평가·기술보고서.
4. **공개 계획**: GitHub(github.com/hgh8554/ans-ai)에 코드·설정·데이터 매니페스트 Apache-2.0,
   기술보고서 + 한국어/영어 벤치마크 표, 체크포인트 연구용 공개.

---

## 6. Submission notes (read before applying)

1. **The programme is oversubscribed.** As of late 2026 the TRC form itself states that TRC is
   oversubscribed and that a submission registers interest in possible future placement — one
   submission per person, no status updates, and Google emails you if placement becomes possible. A
   submission is not an award.
2. **A Google Cloud project with billing enabled is required**, and the free quota is granted *to that
   project*. Billing verification means a card: Google's verification places a hold of $0.00–$1.00.
   Prepaid cards are refused and virtual cards may be. The TPUs are free, but the small driver VM
   (n1-standard-2) and GCS buckets used with them are billed normally — expect a few dollars a month
   while idle-free. This is the real gate, not the affiliation.
3. **Quota is temporary** (granted in blocks, typically 30 days at a time, renewable by request) and is
   **not compatible** with Vertex AI / CAIP / CMLE workflows — plan on GCE TPU VMs and `torch_xla`
   or JAX directly.
4. **The repository must exist before submission.** The form asks for a project URL, and reviewers do
   open it. Publish the public subset (README, license, docs and the demo code) first, then apply.
5. **Who is applying is your choice.** The affiliation field is free text and is not verified; a school
   or club name, or “Independent researcher”, both work. Nothing in the form requires a university.
   Entering an age or a school is optional — decide deliberately what personal details go into a form
   Google stores, and keep the GCP account/billing in the name of whoever can legally hold it.
6. **After acceptance**, acknowledge the programme in the report or blog post as
   “Research supported with Cloud TPUs from Google's TPU Research Cloud (TRC)”.
