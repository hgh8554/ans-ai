# ANS AI — foundation models trained from scratch

**ANS AI** is a research project building Korean-first multilingual foundation models **without any
third-party pretrained weights**: our own tokenizer, our own text model, our own image-generation
stack (VAE + diffusion transformer) and our own speech stack (STT · TTS · vocoder), all trained on
openly licensed data we catalogued, verified and triaged ourselves.

This repository is the **public research overview** of that from-scratch line: what was built, how it
was trained, the dataset research behind it, and a runnable architecture/inference demo.
It deliberately does **not** contain the training pipeline or the private Qwen-derived ANS v0.7
model — nothing in this repository is derived from anyone else's weights.

---

## The project in one table

| | Component | Status (2026-12-17) |
|---|---|---|
| **ANS-2** | 352.8M-parameter decoder-only chat LM (ko/en/zh/ja), byte-level BPE 48k tokenizer trained on our own corpus | Pretrain complete (1.04B tokens seen); chat/reasoning/tool-call SFT run in progress |
| **ANS-VisionGen** | 256×256 text-to-image: from-scratch VAE (32×32×4 latent) + rectified-flow DiT conditioned on frozen ANS-2 hidden states | VAE trained and measured (PSNR 26.32 dB); DiT queued |
| **ANS-Voice** | One multilingual STT (Conformer-CTC), one TTS (FastSpeech-style) and a HiFi-GAN-mini vocoder, 6 languages | 48.0 h multi-language corpus prepared and smoke-tested end to end; full training queued |
| **Data research** | 375 openly licensed datasets surveyed from official sources, 15-field catalog, license triage, evaluation-set isolation | Published in `docs/` |

**Zero third-party pretrained weights.** Every parameter in ANS-2, ANS-VisionGen and ANS-Voice starts
from random initialisation; every training token comes from a dataset whose license was read from the
provider's own page or Hugging Face API.

---

## Measured results

All numbers below were measured, not estimated. They come from single-GPU runs (one 48 GB-class A40)
of the code in this repository's architecture.

### ANS-2 — text (pretraining)

| Item | Value |
|---|---|
| Parameters | **352,764,928** (d_model 1024 · 24 layers · 16 heads · FFN 2752 · vocab 48,000 · tied embedding · 1024 ctx) — reproducible with `code/ans2_model.py` |
| Tokenizer | byte-level BPE, 48,000 tokens, trained on 552M characters of our corpus · **4.418 bytes/token** · emoji round-trips exactly |
| Pretraining data | 9 openly licensed sources, **1,590,101,153** train tokens + 15.7M validation tokens prepared |
| Compute | **13.0 h on one A40**, bf16 + `torch.compile`, batch 24 × grad-accum 2 |
| Throughput | **~22,200 tok/s** (1.8 s/step at 49,152 tokens/step) |
| Trained | **1,037,205,504 tokens**, stopped by the 13 h wall-clock cap, final train loss **3.017** |

### ANS-2 — chat / reasoning / tool use (SFT)

| Item | Value |
|---|---|
| Data | **403,990 conversations / 84.5M tokens** over 17 source configs (Korean & English instructions, multi-turn chat, zh/ja instructions, `<​think>` reasoning traces, emoji dialogue, our own `<​tool_call>` protocol set) |
| Supervision | assistant tokens only (prompt masked) · template `<​\|bos\|><​\|system\|>…<​\|eos\|><​\|user\|>…<​\|eos\|><​\|assistant\|>…<​\|eos\|>` |
| Progress | running at the time of writing — validation loss **1.99** at step 2,700 of 5,154 (epoch 1.6) |

### ANS-VisionGen — 256×256 text-to-image

| Item | Value |
|---|---|
| VAE (from scratch) | 15.7M-parameter conv autoencoder, 256×256×3 ↔ 32×32×4, L1 + MSE + 1e-6 KL |
| VAE result | 7,248 steps / **463,872 images**, reconstruction **MSE 0.00933 · PSNR 26.32 dB**, latent std 1.84 |
| DiT (from scratch) | 70.5M parameters, patch-2 latent tokens (256) + adaLN time conditioning + cross-attention on **frozen ANS-2 hidden states**, rectified-flow MSE, CFG dropout 0.1 |
| Data | 199,967 images with captions from an MIT-licensed text-to-image corpus, resized to 256 px, latents pre-encoded with our own VAE |

### ANS-Voice — multilingual speech (ko · en · zh · ja · es · fr)

| Item | Value |
|---|---|
| Corpus | **48.01 h · 20,656 utterances · 720 held-out test utterances**, CC BY 4.0 sources (Zeroth-Korean, FLEURS, LibriTTS-R) |
| Balance | ko 24.0 h (50 %) · en 12.0 h (25 %) · zh 7.2 h (15 %) · ja 3.6 h · es 0.6 h · fr 0.6 h |
| Tokenizer | one 4,329-symbol character vocabulary shared by all six languages + 6 reserved language tags, so a single model both **emits** and **consumes** the language identity |
| STT | Conformer-CTC 19.6M, rotary attention, 12 blocks, 80-bin log-mel computed analytically (no librosa/torchaudio) |
| TTS | FastSpeech-style Transformer 4.6M (duration predictor + length regulator) with language tag + 23 speaker embeddings |
| Vocoder | HiFi-GAN-mini, G 3.56M / D 0.83M, mel → 16 kHz waveform, multi-period + multi-scale discriminators |
| Alignment | CTC Viterbi forced alignment derived from our own STT — no external aligner or pretrained forcer |

### Dataset research behind it

| Item | Value |
|---|---|
| Datasets verified | **375** across 9 fields (language, speech/audio, code, computer control, math, science, humanities, vision, domain-expert) |
| Verified capacity | 258.7 TB identified (92 items left explicitly "unverified" rather than guessed) |
| License triage | **132 safe for commercial training · 112 conditional · 131 excluded**, with a per-item reason |
| Evaluation isolation | **110 datasets frozen as evaluation-only** (exclusive / holdout split / environment) so benchmarks never leak into training |

---

## What is in this repository

```
README.md                        this document (English + 한국어)
LICENSE                          Apache-2.0
TRC_APPLICATION_DRAFT.md         draft application text for the Google TPU Research Cloud
code/
  ans2_model.py                  ANS-2 architecture, from scratch — prints 352,764,928 params
  ans2_generate.py               chat inference demo (tokenizer + checkpoint in, reply out)
docs/
  ANS_AI_TECHNICAL_SUMMARY.md    what was trained, with what data, and what was measured
  datasets_catalog.json          375-dataset catalog, 15-field schema, machine readable
  COMMERCIAL_READY.md            license triage summary (safe / conditional / excluded)
```

### What is **not** in this repository

The training pipeline (data sharding, tokenisation, pretraining/SFT loops, the vision and speech
training scripts, cluster orchestration and checkpoints), the internal evaluation harness, and any
model weights. They are kept private. Everything that *is* published is complete and runnable on its
own; nothing published here depends on a file that is missing.

## Quick start

```bash
pip install torch                 # 2.x, CPU is enough for the architecture check
python3 code/ans2_model.py
# ANS-2 config: d_model=1024 layers=24 heads=16 ffn=2752 vocab=48000 seq=1024
# parameters: 352,764,928
# forward ok: input (1, 16) -> logits (1, 16, 48000)
```

```bash
pip install torch tokenizers
python3 code/ans2_generate.py --ckpt ans2-chat.pt --vocab tokenizer.json \
    --prompt "안녕! 오늘 기분 어때?" --max-new 96
```

`ans2_generate.py` samples with the ANS chat template; without a checkpoint it still builds the model
and samples from random weights, so the path is testable end to end.

## Why TPU Research Cloud

The 352.8M result above came out of a **single GPU and 13 hours**. That is enough to prove the recipe
— tokenizer, data mix, architecture, loss curve — but not enough to reach the scale where a
from-scratch Korean-first model becomes genuinely useful. The next step, **ANS-3 (1B–3B)**, is a
~6–50× increase in compute that a single rented GPU cannot deliver inside a sensible budget; TPU
pods make the scaling study (width/depth sweep, data mix, multilingual balance) feasible, and every
artefact of it stays open under Apache-2.0. The full draft request is in
[`TRC_APPLICATION_DRAFT.md`](TRC_APPLICATION_DRAFT.md).

## License

Code and documentation: **Apache-2.0** (see `LICENSE`). The datasets listed in `docs/` keep their own
licenses — the catalog records each one, and nothing here redistributes dataset content.

---

# 한국어 요약

**ANS AI**는 남의 사전학습 가중치를 한 개도 쓰지 않고 한국어 우선 다국어 기반 모델을 직접 만드는
연구입니다. 토크나이저, 텍스트 모델, 이미지 생성(VAE+DiT), 음성(STT·TTS·보코더)을 모두 바닥부터
학습하고, 그 재료가 되는 공개 데이터셋 375종을 공식 출처에서 직접 확인해 라이선스까지 분류했습니다.

이 저장소는 그중 **공개 가능한 부분만** 담은 연구 소개입니다 — 무엇을 어떻게 학습했는지, 무엇을
측정했는지, 그리고 바로 실행해 볼 수 있는 아키텍처·추론 데모입니다. **학습 파이프라인과 모델
가중치는 공개하지 않습니다.**

| 구성 | 내용 | 상태 (2026-12-17) |
|---|---|---|
| **ANS-2** | 352.8M 한국어·다국어 대화 모델 (자체 BPE 48k, 1024 ctx) | 사전학습 완료(1.04B 토큰, loss 3.017) · 대화·추론 SFT 진행 중 |
| **ANS-VisionGen** | 256×256 이미지 생성 (자체 VAE + rectified-flow DiT, ANS-2 은닉상태 조건) | VAE 완료(PSNR 26.32 dB) · DiT 대기 |
| **ANS-Voice** | 6개 언어 음성인식·합성·보코더 | 48.0시간 코퍼스 준비·스모크 검증 완료, 본 학습 대기 |
| **데이터 조사** | 공개 데이터셋 375종 카탈로그·라이선스 3분류·평가셋 110종 격리 | `docs/`에 공개 |

**측정값 (추정 아님)**: 단일 A40 GPU에서 13시간 동안 1,037,205,504 토큰을 학습해 최종 loss 3.017,
처리량 ~22,200 tok/s. VAE는 46만 장으로 학습해 재구성 PSNR 26.32 dB. 음성은 6개 언어 48.01시간·
20,656발화로 데이터 파이프라인과 추론 체인까지 검증했습니다.

**왜 TRC인가**: 352.8M은 GPU 한 장·13시간으로 "레시피가 통한다"는 것까지 증명한 규모입니다. 다음
단계인 **ANS-3(1B~3B)** 는 6~50배의 연산이 필요해 단일 GPU 임대 예산으로는 불가능하고, TPU Pod가
있어야 폭·깊이·데이터 배합 스케일링 실험을 현실적인 시간에 돌릴 수 있습니다. 결과물은 전부
Apache-2.0으로 공개합니다.

**공개 범위**: 코드·문서 Apache-2.0 · 데이터셋은 각자 라이선스를 따르며 원문을 재배포하지 않습니다.
전체 학습 스크립트·내부 파이프라인·체크포인트는 비공개입니다.
