# ANS AI — technical summary

*Public copy. Preparation date 2026-12-17. Every figure below was measured on our own runs; nothing is
estimated unless the line says so. Nothing here uses third-party pretrained weights.*

---

## 1. What ANS AI is

ANS AI is one project with three model families that share a single design rule: **every parameter is
trained from random initialisation on openly licensed data.** That constraint decides most of the
engineering — tokenizer, data pipeline, alignment, and even the mel filterbank are written from scratch
so that no component is inherited from someone else's model.

| Family | Task | Scale |
|---|---|---|
| **ANS-2** | Korean-first multilingual chat, reasoning, tool calls (ko/en/zh/ja) | 352.8M parameters, 1024-token context |
| **ANS-VisionGen** | 256×256 text-to-image | 15.7M VAE + 70.5M DiT |
| **ANS-Voice** | Six-language speech recognition, synthesis and waveform generation | 19.6M STT + 4.6M TTS + 4.4M vocoder |

## 2. ANS-2 — text model

### 2.1 Architecture

Decoder-only Transformer, identical in structure across the 352.8M run:

| Item | Value |
|---|---|
| Layers / width / heads | 24 / 1024 / 16 (head dim 64) |
| FFN | SwiGLU, hidden 2752, no bias anywhere |
| Normalisation | pre-norm RMSNorm, final RMSNorm before the head |
| Position | RoPE, half-split rotation, θ = 10,000 |
| Attention | causal multi-head, `scaled_dot_product_attention` |
| Embedding | tied input/output embedding, vocab 48,000 |
| Parameters | **352,764,928** (verified by `code/ans2_model.py`) |

### 2.2 Tokenizer

Byte-level BPE, 48,000 tokens, trained **on our own 552M-character corpus** (not on a downloaded
tokenizer): 256 byte alphabet + 6 specials (`pad/bos/eos/user/assistant/system`) + merges. Measured on
a 2,000-document probe: **4.418 bytes/token**, 3.233 characters/token. Emoji are handled explicitly —
Unicode emoji-test data is part of the corpus and a round-trip test on twelve common emoji returns the
exact code points.

### 2.3 Pretraining data

Nine sources, all judged safe for commercial training in our own license triage, tokenised into a
uint16 stream with a document-level 1 % validation split:

| Source group | Train tokens |
|---|---|
| fineweb-edu (English, educational filter) | 547.3M |
| fineweb-2 `kor_Hang` (Korean web) | 689.3M |
| Korean Wikipedia | 56.4M |
| NuminaMath-1.5 (math) | 141.5M |
| OpenR1-Math (math reasoning) | 41.8M |
| Magicoder (code) | 34.3M |
| smoltalk-magpie, pretraining format (chat-style text) | 65.3M |
| oasst2 en/ko | 13.6M |
| Unicode emoji-test | 0.59M |
| **Total** | **1,590,101,153 train / 15,707,458 val** |

### 2.4 Pretraining run

| Item | Value |
|---|---|
| Hardware | one 48 GB-class A40, bf16 autocast + `torch.compile`, channels-last off |
| Batch | 24 × grad-accum 2 × 1024 tokens = 49,152 tokens/step |
| Optimiser | AdamW, lr 4e-4 → 4e-5 cosine, 500-step warmup, wd 0.1, grad-clip 1.0 |
| Wall clock | 13.01 h, terminated by the 13 h cap at step 21,100 of 30,000 |
| Tokens trained | **1,037,205,504** |
| Throughput | **~22,200 tokens/s** (1.8 s/step), GPU 100 %, 35.96 GB / 44.4 GB VRAM |
| Final train loss | **3.017** (from 10.98 at step 200) |

### 2.5 Chat / reasoning / tool-use SFT

| Item | Value |
|---|---|
| Data | **403,990 conversations · 84.5M tokens** (17 source configs) |
| Content | smol-smoltalk / smoltalk magpie·rewrite·summarize·constraints, oasst2 en·ko, kullm-v2, open-korean-instructions, aya ko, emoji preference pairs + our own Korean emoji-chat templates, aya en/zh/ja, ultrachat-200k multi-turn, OpenR1-Math `<​think>` traces, and **our own `<​tool_call>web_search({…})<​/tool_call>` protocol set** in ko/en/zh/ja |
| Objective | loss only on assistant tokens plus their trailing `eos`; prompt and role tokens masked |
| Template | `<​\|bos\|>[<​\|system\|>…<​\|eos\|>]<​\|user\|>…<​\|eos\|><​\|assistant\|>…<​\|eos\|>` |
| Run | continues from the pretraining checkpoint, bs 24 × accum 2, lr 1e-4 → 1e-5, 3 epochs / 2.2 h cap |
| Progress at publication | validation loss **1.99** at step 2,700 of 5,154 (epoch 1.6) |

Note on reproducibility: the first SFT attempt OOMed at micro-batch 24 on a 44 GB card. The rerun uses
micro-batch 8 × accum 6 (same effective 48) with `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` and
falls back to 4 × 12 automatically. The stall and the fix are documented rather than hidden, because
memory planning at this width is part of the result.

## 3. ANS-VisionGen — 256×256 text-to-image

### 3.1 Components (both from scratch)

- **VAE** — conv autoencoder, 15.7M parameters, 256×256×3 ↔ 32×32×4 latent, GroupNorm/SiLU ResBlocks,
  L1 + MSE + 1e-6·KL, `--channels-last` + `torch.compile`.
- **DiT** — 70.5M parameters: latent patch-2 tokens (256 per image) + adaLN time conditioning +
  cross-attention to **frozen ANS-2 hidden states** (our own text model, 12 layers used) as the caption
  representation. Rectified-flow MSE objective, 10 % classifier-free-guidance dropout.
- **Sampler** — Euler integration over the rectified-flow field with CFG ≈ 3.5, 40 steps.

No pretrained VAE, UNet, CLIP text encoder or VAE from any other project is used; the caption encoder
is ANS-2 itself.

### 3.2 Data and results

| Item | Value |
|---|---|
| Images | 199,967 image-caption pairs (MIT-licensed text-to-image corpus), resized to 256 px |
| Latents | pre-encoded once with our own VAE into an fp16 memmap (32×32×4) |
| VAE training | 7,248 steps, **463,872 images**, 99 img/s, 1.36 h |
| VAE reconstruction | **MSE 0.00933 · PSNR 26.32 dB**, latent std 1.84 |
| DiT training | queued behind the SFT stage (10.5 h cap, bs 96) |

## 4. ANS-Voice — six-language speech

### 4.1 Corpus (CC BY 4.0 only, all `gated: false`)

| Language | Hours | Share | Sources |
|---|---:|---:|---|
| Korean | 24.00 | 50 % | Zeroth-Korean (105 speakers) |
| English | 12.00 | 25 % | FLEURS en_us + LibriTTS-R clean slice |
| Chinese | 7.20 | 15 % | FLEURS cmn_hans_cn |
| Japanese | 3.60 | 7.5 % | FLEURS ja_jp |
| Spanish / French | 0.60 each | 1.25 % each | FLEURS es_419 / fr_fr |
| **Total** | **48.01** | 100 % | **20,656 utterances · 720 held-out test utterances** |

FLEURS ships without speaker labels, so its clips use a coarse gender-group pseudo-speaker while
Zeroth and LibriTTS-R contribute real speaker identities — recorded as a limitation, not smoothed over.
Shards are read through sliding shuffle windows so speakers are not clustered by file order (without the
shuffle, 80 sampled utterances came from one speaker; with it, 24).

### 4.2 Tokenizer

One shared character vocabulary of **4,329 symbols** (Hangul, Hanzi, Kana, Latin, Cyrillic, digits) plus
IDs 3–8 reserved for language tags `<​ko> <​en> <​zh> <​ja> <​es> <​fr>`. The STT **emits** the tag and the TTS
**consumes** it, so a single pair of models covers six languages and reports which one it heard.
Normalisation is NFKC plus Latin-only accent folding — Kana dakuten must survive (`ボイス` must not
become `ホイス`, a bug found and fixed by test).

### 4.3 Models

| Model | Design | Params |
|---|---|---:|
| STT | Conv subsampling ÷4 → 12 Conformer blocks (d 256, 4 heads, rotary positional, conv kernel 15) → CTC head, bf16, SpecAugment | 19.6M |
| Alignment | CTC Viterbi forced alignment over the STT posteriors → per-token frame durations (no MFA, no pretrained forcer) | — |
| TTS | FastSpeech-style Transformer: text+tone embedding, 4 encoder layers (d 192), 23 speaker embeddings, duration predictor, length regulator, 4 decoder layers → 80-bin log-mel | 4.6M |
| Vocoder | HiFi-GAN-mini: transposed-conv ×256 upsampling + MRF resblocks; multi-period + multi-scale discriminators, LSGAN + feature matching + mel L1 + multi-resolution STFT | 3.56M G / 0.83M D |

Front end: 16 kHz mono, n_fft 1024, hop 256 (62.5 fps), 80 log-mel bins to 8 kHz, filterbank computed
analytically (Slaney) — no librosa or torchaudio dependency.

### 4.4 Verification

43 unit checks (language-tag IDs, 8 normalisation cases, round-trip, save/load, CER, mix planning) and a
full chain smoke run — prep → STT → align → TTS → vocoder → inference — on real audio, producing
six-language samples and per-language test CER. Full training is queued behind ANS-2 SFT and the DiT.

## 5. Data research

| Item | Value |
|---|---|
| Datasets verified | **375** in 9 fields, each with a 15-field record (id, field, license, size, splits, language, format, download route, verification note …) |
| Verification channel | Hugging Face Hub API (`cardData.license`, gated flag), datasets-server `/size`, provider pages, GitHub licenses, official portals |
| Identified capacity | 258.7 TB (283 items sized; 92 left as "unverified" instead of guessed) |
| License triage | **132 safe for commercial training · 112 conditional · 131 excluded**, each with a written reason; tag-vs-reality mismatches are called out (an HF tag saying Apache-2.0 while the upstream is CC BY-NC is excluded regardless of the tag) |
| Evaluation isolation | **110 datasets frozen as evaluation-only** — 63 exclusive, 39 holdout-split, 8 environment definitions — including sets whose cards forbid training |

Files: `datasets_catalog.json` (machine readable), `COMMERCIAL_READY.md` (human-readable triage).

## 6. Method notes worth reusing

- **Wall-clock caps, not step counts.** Every stage of every pipeline stops itself on a time budget,
  saves, and hands over to the next stage, so a rented GPU cannot overshoot its budget. This is how the
  whole text→image→speech chain was executed inside a fixed spend.
- **No external aligner.** TTS durations come from our own STT's CTC posteriors, which keeps the
  "from scratch" property intact end to end.
- **Honest metrics.** Every run writes a `run_summary.json` with per-language or per-stage numbers,
  including bad ones (per-language CER, language-tag accuracy, OOM incidents). Nothing is dropped
  because it looks weak.

## 7. Limitations (as of publication)

- 352.8M with ~1B tokens is a **proof of recipe**, not a useful assistant. Quality at this scale is
  narrow; the SFT stage is still running.
- The DiT and the full voice training are **queued**, not finished; the VAE number is final, the image
  quality number is not yet available.
- Evaluation is still thin: we have loss curves and qualitative samples, and a benchmark pass
  (KMMLU, KoBEST, KLUE, HAE-RAE, HellaSwag, ARC, our held-out math/code sets) is planned as part of the
  ANS-3 work, with contamination checks against the 110 evaluation-only datasets.
- Batch-size and memory limits were hit on a single 44 GB card; the fixes are recorded but the scaling
  behaviour above 1B parameters is untested.

## 8. Why the next step needs TPU

| | ANS-2 (done) | ANS-3 (planned) |
|---|---|---|
| Parameters | 352.8M | 1B–3B |
| Compute | 13 GPU-hours | ~6–50× |
| Question | does the recipe work? | how do width/depth, token budget per parameter and the Korean–English data ratio trade off? |
| Bottleneck | one GPU, serial | a **sweep**, not a run — needs a pod to parallelise |

The scaling study is the actual research contribution, and it is the part a single rented GPU cannot
deliver: months of serial runs versus days of parallel ones. That is what the TRC request in
`../TRC_APPLICATION_DRAFT.md` is for.

---

## 한국어 요약

- **ANS-2 (352.8M)**: 자체 BPE 48k 토크나이저(우리 코퍼스 5.52억 자 학습, 4.418 바이트/토큰)와
  pre-norm RMSNorm·RoPE·SwiGLU·tied embedding 구조. 공개 데이터 9종 15.9억 토큰을 준비해 그중
  **10.4억 토큰**을 GPU 1장으로 13.0시간 학습(초당 2.22만 토큰, 최종 loss 3.017).
- **대화·추론 SFT**: 40만 3,990대화·8,450만 토큰(17개 구성). assistant 토큰만 손실 계산. 현재 진행 중
  (step 2,700/5,154, 검증 loss 1.99).
- **ANS-VisionGen**: 자체 VAE(15.7M, 46만 장 학습, 재구성 PSNR 26.32 dB) + 자체 DiT(70.5M,
  rectified flow, ANS-2 은닉상태 조건). DiT 학습은 대기 중.
- **ANS-Voice**: 6개 언어 48.01시간·20,656발화. 공용 문자 4,329자 + 언어 태그 6개로 하나의 STT가 언어를
  밝히고 하나의 TTS가 6개 언어를 발음. 43개 단위검증 + 전 구간 스모크 통과, 본 학습은 대기 중.
- **데이터 조사**: 375종 카탈로그(15필드), 라이선스 3분류(안전 132·조건부 112·제외 131), 평가 전용 110종
  격리.
- **한계**: 352.8M·10억 토큰은 "레시피가 통한다"는 증명까지이며 실사용 품질은 아직 아님. DiT·음성 본 학습과
  벤치마크 평가가 남아 있음. 다음 단계(ANS-3 1B~3B)는 6~50배 연산이 필요해 TPU Pod가 있어야 스윕이 가능.
