#!/usr/bin/env python3
"""ANS-2 — chat inference demo (prompt in, reply out).

Loads a tokenizer and a checkpoint produced by the internal training script and samples a
reply with the ANS chat template:

    <|bos|><|user|>…<|eos|><|assistant|>…<|eos|>

This is a reference demo, not the training code: topics, sampling settings and any exposed
checkpoint are yours to substitute.

  python3 ans2_generate.py --ckpt ans2-chat.pt --vocab tokenizer.json \
      --prompt "안녕! 오늘 기분 어때?" --max-new 96

Weights are not shipped in this repository (see README.md).
"""
from __future__ import annotations

import argparse
import os
import sys

import torch
import torch.nn.functional as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ans2_model import ANS2_CONFIG, ANSModel  # noqa: E402

BOS, EOS = 1, 2


@torch.no_grad()
def generate(model, ids, max_new=96, temperature=0.7, top_k=40, device="cpu"):
    """Plain nucleus/top-k sampling loop (greedy at temperature 0)."""
    x = torch.tensor([ids], dtype=torch.long, device=device)
    out = []
    for _ in range(max_new):
        xin = x[:, -model.cfg["seq_len"]:]
        logits, _ = model(xin)
        logits = logits[0, -1, :].float()
        if temperature <= 0:
            nxt = logits.argmax()
        else:
            logits = logits / temperature
            if top_k:
                v, _ = torch.topk(logits, min(top_k, logits.size(-1)))
                logits[logits < v[-1]] = -float("inf")
            nxt = torch.multinomial(F.softmax(logits, dim=-1), 1)
        if nxt.item() == EOS:
            break
        out.append(nxt.item())
        x = torch.cat([x, nxt.view(1, 1)], dim=1)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ckpt", help="checkpoint path (torch.save({config, model, step}) format)")
    ap.add_argument("--vocab", help="tokenizer.json (byte-level BPE, vocab 48,000)")
    ap.add_argument("--prompt", default="안녕! 오늘 기분 어때?")
    ap.add_argument("--max-new", type=int, default=96)
    ap.add_argument("--temperature", type=float, default=0.7)
    ap.add_argument("--top-k", type=int, default=40)
    args = ap.parse_args()

    try:
        from tokenizers import Tokenizer
    except ImportError:
        sys.exit("the `tokenizers` package is required:  pip install tokenizers")

    if not args.vocab or not os.path.exists(args.vocab):
        sys.exit("--vocab tokenizer.json is required (it is the tokenizer the checkpoint was trained with)")

    device = "cuda" if torch.cuda.is_available() else "cpu"
    if args.ckpt and os.path.exists(args.ckpt):
        ck = torch.load(args.ckpt, map_location="cpu", weights_only=False)
        cfg = ck.get("config", ANS2_CONFIG)
        model = ANSModel(cfg)
        model.load_state_dict(ck["model"])
        step = ck.get("step")
    else:
        # no weights at hand: still exercise the architecture so the demo runs end to end
        cfg = dict(ANS2_CONFIG)
        model = ANSModel(cfg)
        step = None
        print("[warn] no checkpoint given — sampling from random weights (output will be noise)",
              file=sys.stderr)
    model.to(device).eval()
    print(f"params {model.num_params:,} · step {step} · device {device}", file=sys.stderr)

    tok = Tokenizer.from_file(args.vocab)
    prefix = f"<|bos|><|user|>{args.prompt}<|eos|><|assistant|>"
    gen = generate(model, tok.encode(prefix).ids, max_new=args.max_new,
                   temperature=args.temperature, top_k=args.top_k, device=device)
    print(tok.decode(gen))


if __name__ == "__main__":
    main()
