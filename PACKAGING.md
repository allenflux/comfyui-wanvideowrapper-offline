# Packaging & Hardening Summary — `comfyui-wanvideowrapper-offline`

| Field | Value |
| --- | --- |
| Package Name | `comfyui-wanvideowrapper-offline` |
| Version | `1.4.8` |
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
