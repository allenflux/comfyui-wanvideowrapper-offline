# Packaging & Hardening Summary — `comfyui-wanvideowrapper-offline`

| Field | Value |
| --- | --- |
| Package Name | `comfyui-wanvideowrapper-offline` |
| Version | `1.4.9` |
| PublisherId | `thirdparty` |
| Upstream Source | `https://github.com/kijai/ComfyUI-WanVideoWrapper` (`unknown`) |
| Python Files Modified | `27` / `145` |
| OOM Preflight Call Sites Guarded | `262` |
| HuggingFace Calls Hardened (`local_files_only=True`) | `11` |
| Runtime `pip` Calls Neutralized | `0` |
| `torch.cuda.empty_cache()` Guarded | `0` |
| Top-Level `PromptServer.instance` Guarded | `1` |
| Remote Web Assets Localized | `all local / no remote runtime assets` |
| Built-in Offline Fallbacks | `color_matcher` |
| Non-Runtime Bloat / Cache Files Stripped | `1` |
| Syntax Check (`compile` all `.py`) | **PASS** (`0` compiled, `0` pre-existing upstream non-Py3 skipped) |
| Public Safety Scan | **PASS** (0 internal paths/domains/tokens) |
| Live ComfyUI Acceptance | Deferred to batch real-GPU-host verification |

## 本轮复核（2026-12-12）

- Hugging Face 本地模型缺失时提示配置路径、文件、缓存与修复步骤，保留原异常类型。
- ZIP 候选版本为 `1.4.9`。此候选包尚缺目标镜像生成的节点清单。完整工作流、GPU 和 OOM 验收等待实测。
