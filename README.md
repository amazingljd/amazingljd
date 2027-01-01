# Jiandong Liu

LLM inference systems · GPU kernel optimization · AI infrastructure  
HUST / ICT, CAS

## Open Source Contributions

<!-- CONTRIBUTIONS:START -->
**4 merged · 5 approved, pending merge · 9 other open · 2 closed without merge · 3 issues**

### Merged

| Project | Pull requests |
| --- | --- |
| [vllm-project/vllm](https://github.com/vllm-project/vllm) | [#78510](https://github.com/vllm-project/vllm/pull/78510) Tune batch-invariant Qwen3-30B FP8 on Hopper<br>[#78248](https://github.com/vllm-project/vllm/pull/78248) Fix Triton GDN prefill crash when sequences x value heads reaches 65536 |
| [fla-org/flash-linear-attention](https://github.com/fla-org/flash-linear-attention) | [#2364](https://github.com/fla-org/flash-linear-attention/pull/2364) Compile the TileLang KDA backward for small head dimensions |
| [sgl-project/sglang](https://github.com/sgl-project/sglang) | [#62386](https://github.com/sgl-project/sglang/pull/62386) attention: Bound per-step log decay in the Mamba-2 SSD prefix sum |

### Approved · Pending Merge

Review approved; required CI or other merge gates may still be pending.

| Project | Pull requests |
| --- | --- |
| [flashinfer-ai/flashinfer](https://github.com/flashinfer-ai/flashinfer) | [#11671](https://github.com/flashinfer-ai/flashinfer/pull/11671) fix(gdn\_decode): check initial\_state\_indices dtype before the backend choice<br>[#11407](https://github.com/flashinfer-ai/flashinfer/pull/11407) fix(gdn\_decode): accept int64 slot indices on the bf16 state path |
| [NVIDIA/cudnn-frontend](https://github.com/NVIDIA/cudnn-frontend) | [#3270](https://github.com/NVIDIA/cudnn-frontend/pull/3270) perf(linear-attention): roll steep KDA dGate suffix products<br>[#3255](https://github.com/NVIDIA/cudnn-frontend/pull/3255) fix(linear-attention): stabilize steep-decay Hopper KDA forward and backward |
| [sgl-project/sglang](https://github.com/sgl-project/sglang) | [#62387](https://github.com/sgl-project/sglang/pull/62387) attention: Keep Helion KDA diagonal blocks exact under steep unbounded gates |

### Other open pull requests

| Project | Pull requests |
| --- | --- |
| [vllm-project/vllm](https://github.com/vllm-project/vllm) | [#78740](https://github.com/vllm-project/vllm/pull/78740) Support batch invariance for Kimi Linear<br>[#78685](https://github.com/vllm-project/vllm/pull/78685) Keep context splits batch invariant<br>[#78410](https://github.com/vllm-project/vllm/pull/78410) Fix Mamba-2 prefill precision loss after strong decay in a chunk<br>[#75920](https://github.com/vllm-project/vllm/pull/75920) Route Kimi Linear softplus prefill to FlashKDA on SM90 |
| [sgl-project/sglang](https://github.com/sgl-project/sglang) | [#62143](https://github.com/sgl-project/sglang/pull/62143) attention: Keep zero log-decay terms in the Triton GDN chunk prefill<br>[#62140](https://github.com/sgl-project/sglang/pull/62140) attention: Handle float16 with FlashInfer GDN decode and verify<br>[#59841](https://github.com/sgl-project/sglang/pull/59841) kda: Enable FlashKDA softplus prefill for Kimi Linear on SM90 |
| [MoonshotAI/FlashKDA](https://github.com/MoonshotAI/FlashKDA) | [#42](https://github.com/MoonshotAI/FlashKDA/pull/42) feat: add softplus and precomputed gate modes with safe steep decay |
| [vllm-project/FlashKDA](https://github.com/vllm-project/FlashKDA) | [#20](https://github.com/vllm-project/FlashKDA/pull/20) Add softplus-gate KDA prefill for Kimi Linear on SM90 |

<details>
<summary>Closed without merge (2)</summary>

- [vllm-project/vllm](https://github.com/vllm-project/vllm) · [#70727](https://github.com/vllm-project/vllm/pull/70727) Cover KDA internal-checkpoint tail splitting
- [MoonshotAI/kimi-code](https://github.com/MoonshotAI/kimi-code) · [#5701](https://github.com/MoonshotAI/kimi-code/pull/5701) fix(vscode): reclaim stalled turn when the SDK stream goes silent

</details>

<details>
<summary>Issues (3)</summary>

- [vllm-project/vllm](https://github.com/vllm-project/vllm) · [#70726](https://github.com/vllm-project/vllm/issues/70726) Kimi Linear APC on/off produced different greedy tokens with zero cache hits on v0.32.0 — scheduler split behavior linked to the KDA internal-checkpoint capability introduced by #68157 — Closed
- [MoonshotAI/kimi-code](https://github.com/MoonshotAI/kimi-code) · [#5700](https://github.com/MoonshotAI/kimi-code/issues/5700) VS Code: orphaned turn permanently bricks session — "A response is already being generated for this session" (no watchdog to reclaim activePrompt) — Open
- [vllm-project/vllm](https://github.com/vllm-project/vllm) · [#44973](https://github.com/vllm-project/vllm/issues/44973) \[ROCm\]\[FLA\] chunk\_gated\_delta\_rule Triton compilation fails on MI210/gfx90a with num\_stages=4 — Closed

</details>
<!-- CONTRIBUTIONS:END -->

[All PRs](https://github.com/search?q=is%3Apr+author%3Aamazingljd+is%3Apublic&type=pullrequests) · [Merged PRs](https://github.com/search?q=is%3Apr+is%3Amerged+author%3Aamazingljd+is%3Apublic&type=pullrequests) · [All Issues](https://github.com/search?q=is%3Aissue+author%3Aamazingljd+is%3Apublic&type=issues)
