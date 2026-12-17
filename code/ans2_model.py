#!/usr/bin/env python3
"""ANS-2 — decoder-only Transformer, written from scratch (no third-party pretrained weights).

Public reference copy of the architecture that ANS-2 (352.8M) is trained with:
pre-norm RMSNorm · RoPE(half-split) · causal MHA via SDPA · SwiGLU · tied embedding · no bias.

This file contains the model definition only. The training loop, data pipeline and
optimisation schedule stay in the internal repository; every number quoted in
README.md / docs/ comes from a run of exactly this definition.

  python3 ans2_model.py            # build the 352.8M config, print parameter count, run a forward pass
"""
from __future__ import annotations

import math

import torch
import torch.nn as nn
import torch.nn.functional as F

# The config the published ANS-2 checkpoint is trained with (352,764,928 parameters).
ANS2_CONFIG = dict(
    vocab_size=48_000, d_model=1024, n_layers=24, n_heads=16, ffn_hidden=2752,
    seq_len=1024, rope_theta=10_000.0, tie_embeddings=True,
)


# ---------------------------------------------------------------------------
# Model
# ---------------------------------------------------------------------------
class RMSNorm(nn.Module):
    def __init__(self, dim: int, eps: float = 1e-6):
        super().__init__()
        self.weight = nn.Parameter(torch.ones(dim))
        self.eps = eps

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        dtype = x.dtype
        x = x.float()
        x = x * torch.rsqrt(x.pow(2).mean(-1, keepdim=True) + self.eps)
        return (x * self.weight).to(dtype)


def build_rope_cache(seq_len: int, head_dim: int, theta: float, device, dtype):
    half = head_dim // 2
    inv_freq = 1.0 / (theta ** (torch.arange(0, half, device=device, dtype=torch.float32) / half))
    pos = torch.arange(seq_len, device=device, dtype=torch.float32)
    freqs = torch.outer(pos, inv_freq)
    return torch.cos(freqs).to(dtype), torch.sin(freqs).to(dtype)


def apply_rope(x: torch.Tensor, cos: torch.Tensor, sin: torch.Tensor) -> torch.Tensor:
    T = x.size(2)
    c = cos[:T][None, None].to(x.dtype)
    s = sin[:T][None, None].to(x.dtype)
    half = x.size(-1) // 2
    x1, x2 = x[..., :half], x[..., half:]
    return torch.cat([x1 * c - x2 * s, x2 * c + x1 * s], dim=-1)


class CausalSelfAttention(nn.Module):
    def __init__(self, cfg: dict):
        super().__init__()
        d, nh = cfg["d_model"], cfg["n_heads"]
        assert d % nh == 0 and (d // nh) % 2 == 0
        self.n_heads = nh
        self.head_dim = d // nh
        self.wq = nn.Linear(d, d, bias=False)
        self.wk = nn.Linear(d, d, bias=False)
        self.wv = nn.Linear(d, d, bias=False)
        self.wo = nn.Linear(d, d, bias=False)
        self.rope_theta = cfg.get("rope_theta", 10000.0)

    def forward(self, x: torch.Tensor, cos, sin) -> torch.Tensor:
        B, T, D = x.shape
        q = self.wq(x).view(B, T, self.n_heads, self.head_dim).transpose(1, 2)
        k = self.wk(x).view(B, T, self.n_heads, self.head_dim).transpose(1, 2)
        v = self.wv(x).view(B, T, self.n_heads, self.head_dim).transpose(1, 2)
        q = apply_rope(q, cos, sin)
        k = apply_rope(k, cos, sin)
        o = F.scaled_dot_product_attention(q, k, v, is_causal=True)
        o = o.transpose(1, 2).contiguous().view(B, T, D)
        return self.wo(o)


class SwiGLU(nn.Module):
    def __init__(self, cfg: dict):
        super().__init__()
        d, h = cfg["d_model"], cfg["ffn_hidden"]
        self.w_gate = nn.Linear(d, h, bias=False)
        self.w_up = nn.Linear(d, h, bias=False)
        self.w_down = nn.Linear(h, d, bias=False)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.w_down(F.silu(self.w_gate(x)) * self.w_up(x))


class Block(nn.Module):
    def __init__(self, cfg: dict):
        super().__init__()
        self.attn_norm = RMSNorm(cfg["d_model"])
        self.attn = CausalSelfAttention(cfg)
        self.ffn_norm = RMSNorm(cfg["d_model"])
        self.ffn = SwiGLU(cfg)

    def forward(self, x, cos, sin, use_checkpoint: bool = False):
        if use_checkpoint and self.training:
            from torch.utils.checkpoint import checkpoint
            return checkpoint(self._fwd, x, cos, sin, use_reentrant=False)
        return self._fwd(x, cos, sin)

    def _fwd(self, x, cos, sin):
        x = x + self.attn(self.attn_norm(x), cos, sin)
        x = x + self.ffn(self.ffn_norm(x))
        return x


class ANSModel(nn.Module):
    def __init__(self, cfg: dict):
        super().__init__()
        self.cfg = cfg
        self.tok_emb = nn.Embedding(cfg["vocab_size"], cfg["d_model"])
        self.blocks = nn.ModuleList([Block(cfg) for _ in range(cfg["n_layers"])])
        self.norm_f = RMSNorm(cfg["d_model"])
        self.lm_head = nn.Linear(cfg["d_model"], cfg["vocab_size"], bias=False)
        self.tie = cfg.get("tie_embeddings", True)
        if self.tie:
            self.lm_head.weight = self.tok_emb.weight
        self.apply(self._init)
        for name, p in self.named_parameters():
            if name.endswith(("wo.weight", "w_down.weight")):
                nn.init.normal_(p, mean=0.0, std=0.02 / math.sqrt(2 * cfg["n_layers"]))
        self.num_params = sum(p.numel() for p in self.parameters())

    @staticmethod
    def _init(m):
        if isinstance(m, nn.Linear):
            nn.init.normal_(m.weight, mean=0.0, std=0.02)
        elif isinstance(m, nn.Embedding):
            nn.init.normal_(m.weight, mean=0.0, std=0.02)

    def forward(self, idx: torch.Tensor, targets: torch.Tensor | None = None, use_checkpoint=False):
        B, T = idx.shape
        cos, sin = build_rope_cache(T, self.cfg["d_model"] // self.cfg["n_heads"],
                                    self.cfg.get("rope_theta", 10000.0), idx.device, torch.float32)
        x = self.tok_emb(idx)
        for blk in self.blocks:
            x = blk(x, cos, sin, use_checkpoint=use_checkpoint)
        x = self.norm_f(x)
        logits = self.lm_head(x)
        if targets is None:
            return logits, None
        loss = F.cross_entropy(logits.view(-1, logits.size(-1)).float(), targets.view(-1),
                               ignore_index=-100)
        return logits, loss

    def configure_optimizers(self, weight_decay, lr, betas=(0.9, 0.95), device_type="cuda"):
        decay, no_decay = [], []
        for name, p in self.named_parameters():
            if not p.requires_grad:
                continue
            if p.ndim < 2 or name.endswith(("attn_norm.weight", "ffn_norm.weight", "norm_f.weight")):
                no_decay.append(p)
            else:
                decay.append(p)
        groups = [{"params": decay, "weight_decay": weight_decay},
                  {"params": no_decay, "weight_decay": 0.0}]
        return torch.optim.AdamW(groups, lr=lr, betas=betas, eps=1e-8,
                                 fused=(device_type == "cuda"))


if __name__ == "__main__":
    torch.manual_seed(1337)
    cfg = dict(ANS2_CONFIG)
    model = ANSModel(cfg)
    print(f"ANS-2 config: d_model={cfg['d_model']} layers={cfg['n_layers']} heads={cfg['n_heads']} "
          f"ffn={cfg['ffn_hidden']} vocab={cfg['vocab_size']} seq={cfg['seq_len']}")
    print(f"parameters: {model.num_params:,}")
    x = torch.randint(0, cfg["vocab_size"], (1, 16))
    model.eval()
    with torch.no_grad():
        logits, _ = model(x)
    print(f"forward ok: input {tuple(x.shape)} -> logits {tuple(logits.shape)}")
