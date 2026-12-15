# WanVideoWrapper

简体中文 · [English](README.en.md)

## 简介

围绕 Wan 视频模型组织权重加载、图像与音频条件、采样调度和视频解码。

**主要功能**

- 沿用已有片段续写视频，可指定续写帧数
- 分别控制首帧和尾帧潜变量的影响强度
- 支持分块解码视频帧

<details>
<summary>常用参数的可选值</summary>

- [WanVideo Decode](docs-cn/ports-07.md#node-66) · `normalization`  
  `default` · `minmax` · `none`

</details>

<a name="catalog"></a>

[查看全部 143 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>从片尾画面续写视频</summary>

续写视频时，从上一段末尾提取若干帧作为下一段的参考。也可按动画任务加入姿态、面部或语音特征，解码后检查片段交界处的连续性。

相关节点　[Extract Start Frames For Continuations](docs-cn/ports-01.md#node-10) · [WanVideo ImageToVideo Encode](docs-cn/ports-09.md#node-81) · [WanVideo Sampler](docs-cn/ports-11.md#node-102) · [WanVideo Decode](docs-cn/ports-07.md#node-66)

![从片尾画面续写视频](docs-cn/art/workflow.svg)

![Extract Start Frames For Continuations 接线图](docs-cn/art/node-010.svg)

</details>

<details>
<summary>生成线性变化的数值序列</summary>

在 `3` 个采样步内，将数值从 `1.0` 线性插值到 `3.0`。

示例节点　[Create Schedule Float List](docs-cn/ports-01.md#node-6)

![生成线性变化的数值序列](docs-cn/art/node-006.svg)

</details>

## ComfyUI 工作流

[生成线性变化的数值序列 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/113-float-schedule.json)

预览文本应包含 `2.0`。

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfyui-wanvideowrapper-offline@1.4.13 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `Extract Start Frames For Continuations`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# comfyui-wanvideowrapper-offline

Offline-ready, memory-guarded repackaging of [ComfyUI-WanVideoWrapper](https://github.com/kijai/ComfyUI-WanVideoWrapper) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`262` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `0` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `11` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `0` `torch.cuda.empty_cache()` call(s) and `1` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: color_matcher.


</details>
