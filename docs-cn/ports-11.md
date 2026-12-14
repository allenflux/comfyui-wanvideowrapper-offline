# ComfyUI-WanVideoWrapper · 接线图册

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-10.md)　·　[下一页](ports-12.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [WanVideo RoPE Function](#node-101) | `WanVideoRoPEFunction` | 4 / 0 | `COMBO` |
| [WanVideo Sampler](#node-102) | `WanVideoSampler` | 9 / 21 | `LATENT` |
| [WanVideo Sampler From Settings](#node-103) | `WanVideoSamplerFromSettings` | 1 / 0 | `LATENT` |
| [WanVideo Sampler Settings](#node-104) | `WanVideoSamplerSettings` | 9 / 21 | `SAMPLER_ARGS` |
| [WanVideo Sampler v2](#node-105) | `WanVideoSamplerv2` | 6 / 4 | `LATENT` |
| [WanVideo Scheduler](#node-106) | `WanVideoScheduler` | 5 / 2 | `SIGMAS` · `INT` · `FLOAT` … |
| [WanVideo Scheduler v2](#node-107) | `WanVideoSchedulerv2` | 5 / 2 | `WANVIDEOSCHEDULER` |
| [WanVideo Set Attention Mode Override](#node-108) | `WanVideoSetAttentionModeOverride` | 5 / 1 | `WANVIDEOMODEL` |
| [WanVideo Set BlockSwap](#node-109) | `WanVideoSetBlockSwap` | 1 / 1 | `WANVIDEOMODEL` |
| [WanVideo Set LoRAs](#node-110) | `WanVideoSetLoRAs` | 1 / 1 | `WANVIDEOMODEL` |

<a name="node-101"></a>

### WanVideo RoPE Function

工作流标识 `WanVideoRoPEFunction`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo RoPE Function"]
    A["rope_function · COMBO<br/>ntk_scale_f · FLOAT<br/>ntk_scale_h · FLOAT<br/>ntk_scale_w · FLOAT"] -->|必填| N
    N -->|输出| Z["rope_function · COMBO"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `rope_function` | `COMBO` | 下拉选项 |
| 必填 | `ntk_scale_f` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `ntk_scale_h` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `ntk_scale_w` | `FLOAT` | 0.0 ～ 100.0 |
| 输出 1 | `rope_function` | `COMBO` | 下拉选项 |

<a name="node-102"></a>

### WanVideo Sampler

工作流标识 `WanVideoSampler`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Sampler"]
    A["model · WANVIDEOMODEL<br/>image_embeds · WANVIDIMAGE_EMBEDS<br/>steps · INT<br/>cfg · FLOAT<br/>另有 5 项"] -->|必填| N
    B["text_embeds · WANVIDEOTEXTEMBEDS<br/>samples · LATENT<br/>denoise_strength · FLOAT<br/>feta_args · FETAARGS<br/>另有 17 项"] -->|可选| N
    N -->|输出| Z["samples · LATENT<br/>denoised_samples · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `WANVIDEOMODEL` | — |
| 必填 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `steps` | `INT` | 整数 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 30.0 |
| 必填 | `shift` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `force_offload` | `BOOLEAN` | 布尔值 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `riflex_freq_index` | `INT` | 0 ～ 1000 |
| 可选 | `text_embeds` | `WANVIDEOTEXTEMBEDS` | — |
| 可选 | `samples` | `LATENT` | 潜空间样本 |
| 可选 | `denoise_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `feta_args` | `FETAARGS` | — |
| 可选 | `context_options` | `WANVIDCONTEXT` | — |
| 可选 | `cache_args` | `CACHEARGS` | — |
| 可选 | `flowedit_args` | `FLOWEDITARGS` | — |
| 可选 | `batched_cfg` | `BOOLEAN` | 布尔值 |
| 可选 | `slg_args` | `SLGARGS` | — |
| 可选 | `rope_function` | `COMBO` | 下拉选项 |
| 可选 | `loop_args` | `LOOPARGS` | — |
| 可选 | `experimental_args` | `EXPERIMENTALARGS` | — |
| 可选 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 可选 | `unianimate_poses` | `UNIANIMATE_POSE` | — |
| 可选 | `fantasytalking_embeds` | `FANTASYTALKING_EMBEDS` | — |
| 可选 | `uni3c_embeds` | `UNI3C_EMBEDS` | — |
| 可选 | `multitalk_embeds` | `MULTITALK_EMBEDS` | — |
| 可选 | `freeinit_args` | `FREEINITARGS` | — |
| 可选 | `start_step` | `INT` | 0 ～ 10000 |
| 可选 | `end_step` | `INT` | -1 ～ 10000 |
| 可选 | `add_noise_to_samples` | `BOOLEAN` | 布尔值 |
| 输出 1 | `samples` | `LATENT` | 潜空间样本 |
| 输出 2 | `denoised_samples` | `LATENT` | 潜空间样本 |

<a name="node-103"></a>

### WanVideo Sampler From Settings

工作流标识 `WanVideoSamplerFromSettings`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Sampler From Settings"]
    A["sampler_inputs · SAMPLER_ARGS"] -->|必填| N
    N -->|输出| Z["samples · LATENT<br/>denoised_samples · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `sampler_inputs` | `SAMPLER_ARGS` | — |
| 输出 1 | `samples` | `LATENT` | 潜空间样本 |
| 输出 2 | `denoised_samples` | `LATENT` | 潜空间样本 |

<a name="node-104"></a>

### WanVideo Sampler Settings

工作流标识 `WanVideoSamplerSettings`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Sampler Settings"]
    A["model · WANVIDEOMODEL<br/>image_embeds · WANVIDIMAGE_EMBEDS<br/>steps · INT<br/>cfg · FLOAT<br/>另有 5 项"] -->|必填| N
    B["text_embeds · WANVIDEOTEXTEMBEDS<br/>samples · LATENT<br/>denoise_strength · FLOAT<br/>feta_args · FETAARGS<br/>另有 17 项"] -->|可选| N
    N -->|输出| Z["sampler_inputs · SAMPLER_ARGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `WANVIDEOMODEL` | — |
| 必填 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `steps` | `INT` | 整数 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 30.0 |
| 必填 | `shift` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `force_offload` | `BOOLEAN` | 布尔值 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `riflex_freq_index` | `INT` | 0 ～ 1000 |
| 可选 | `text_embeds` | `WANVIDEOTEXTEMBEDS` | — |
| 可选 | `samples` | `LATENT` | 潜空间样本 |
| 可选 | `denoise_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `feta_args` | `FETAARGS` | — |
| 可选 | `context_options` | `WANVIDCONTEXT` | — |
| 可选 | `cache_args` | `CACHEARGS` | — |
| 可选 | `flowedit_args` | `FLOWEDITARGS` | — |
| 可选 | `batched_cfg` | `BOOLEAN` | 布尔值 |
| 可选 | `slg_args` | `SLGARGS` | — |
| 可选 | `rope_function` | `COMBO` | 下拉选项 |
| 可选 | `loop_args` | `LOOPARGS` | — |
| 可选 | `experimental_args` | `EXPERIMENTALARGS` | — |
| 可选 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 可选 | `unianimate_poses` | `UNIANIMATE_POSE` | — |
| 可选 | `fantasytalking_embeds` | `FANTASYTALKING_EMBEDS` | — |
| 可选 | `uni3c_embeds` | `UNI3C_EMBEDS` | — |
| 可选 | `multitalk_embeds` | `MULTITALK_EMBEDS` | — |
| 可选 | `freeinit_args` | `FREEINITARGS` | — |
| 可选 | `start_step` | `INT` | 0 ～ 10000 |
| 可选 | `end_step` | `INT` | -1 ～ 10000 |
| 可选 | `add_noise_to_samples` | `BOOLEAN` | 布尔值 |
| 输出 1 | `sampler_inputs` | `SAMPLER_ARGS` | — |

<a name="node-105"></a>

### WanVideo Sampler v2

工作流标识 `WanVideoSamplerv2`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Sampler v2"]
    A["model · WANVIDEOMODEL<br/>image_embeds · WANVIDIMAGE_EMBEDS<br/>cfg · FLOAT<br/>seed · INT<br/>另有 2 项"] -->|必填| N
    B["text_embeds · WANVIDEOTEXTEMBEDS<br/>samples · LATENT<br/>add_noise_to_samples · BOOLEAN<br/>extra_args · WANVIDSAMPLEREXTRAARGS"] -->|可选| N
    N -->|输出| Z["samples · LATENT<br/>denoised_samples · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `WANVIDEOMODEL` | — |
| 必填 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 30.0 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `force_offload` | `BOOLEAN` | 布尔值 |
| 必填 | `scheduler` | `WANVIDEOSCHEDULER` | — |
| 可选 | `text_embeds` | `WANVIDEOTEXTEMBEDS` | — |
| 可选 | `samples` | `LATENT` | 潜空间样本 |
| 可选 | `add_noise_to_samples` | `BOOLEAN` | 布尔值 |
| 可选 | `extra_args` | `WANVIDSAMPLEREXTRAARGS` | — |
| 输出 1 | `samples` | `LATENT` | 潜空间样本 |
| 输出 2 | `denoised_samples` | `LATENT` | 潜空间样本 |

<a name="node-106"></a>

### WanVideo Scheduler

工作流标识 `WanVideoScheduler`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Scheduler"]
    A["scheduler · COMBO<br/>steps · INT<br/>shift · FLOAT<br/>start_step · INT<br/>另有 1 项"] -->|必填| N
    B["sigmas · SIGMAS<br/>enhance_hf · BOOLEAN"] -->|可选| N
    N -->|输出| Z["sigmas · SIGMAS<br/>steps · INT<br/>shift · FLOAT<br/>scheduler · COMBO<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `steps` | `INT` | 整数 |
| 必填 | `shift` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `start_step` | `INT` | 整数 |
| 必填 | `end_step` | `INT` | 整数 |
| 可选 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 可选 | `enhance_hf` | `BOOLEAN` | 布尔值 |
| 输出 1 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 输出 2 | `steps` | `INT` | 整数 |
| 输出 3 | `shift` | `FLOAT` | 浮点数 |
| 输出 4 | `scheduler` | `COMBO` | 下拉选项 |
| 输出 5 | `start_step` | `INT` | 整数 |
| 输出 6 | `end_step` | `INT` | 整数 |

<a name="node-107"></a>

### WanVideo Scheduler v2

工作流标识 `WanVideoSchedulerv2`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Scheduler v2"]
    A["scheduler · COMBO<br/>steps · INT<br/>shift · FLOAT<br/>start_step · INT<br/>另有 1 项"] -->|必填| N
    B["sigmas · SIGMAS<br/>enhance_hf · BOOLEAN"] -->|可选| N
    N -->|输出| Z["scheduler · WANVIDEOSCHEDULER"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 必填 | `steps` | `INT` | 整数 |
| 必填 | `shift` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `start_step` | `INT` | 整数 |
| 必填 | `end_step` | `INT` | 整数 |
| 可选 | `sigmas` | `SIGMAS` | 噪声强度序列 |
| 可选 | `enhance_hf` | `BOOLEAN` | 布尔值 |
| 输出 1 | `scheduler` | `WANVIDEOSCHEDULER` | — |

<a name="node-108"></a>

### WanVideo Set Attention Mode Override

工作流标识 `WanVideoSetAttentionModeOverride`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Set Attention Mode Override"]
    A["model · WANVIDEOMODEL<br/>attention_mode · COMBO<br/>start_step · INT<br/>end_step · INT<br/>另有 1 项"] -->|必填| N
    B["blocks · INT"] -->|可选| N
    N -->|输出| Z["model · WANVIDEOMODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `WANVIDEOMODEL` | — |
| 必填 | `attention_mode` | `COMBO` | 下拉选项 |
| 必填 | `start_step` | `INT` | 0 ～ 10000 |
| 必填 | `end_step` | `INT` | 1 ～ 10000 |
| 必填 | `verbose` | `BOOLEAN` | 布尔值 |
| 可选 | `blocks` | `INT` | 接线输入 |
| 输出 1 | `model` | `WANVIDEOMODEL` | — |

<a name="node-109"></a>

### WanVideo Set BlockSwap

工作流标识 `WanVideoSetBlockSwap`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Set BlockSwap"]
    A["model · WANVIDEOMODEL"] -->|必填| N
    B["block_swap_args · BLOCKSWAPARGS"] -->|可选| N
    N -->|输出| Z["model · WANVIDEOMODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `WANVIDEOMODEL` | — |
| 可选 | `block_swap_args` | `BLOCKSWAPARGS` | — |
| 输出 1 | `model` | `WANVIDEOMODEL` | — |

<a name="node-110"></a>

### WanVideo Set LoRAs

工作流标识 `WanVideoSetLoRAs`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Set LoRAs"]
    A["model · WANVIDEOMODEL"] -->|必填| N
    B["lora · WANVIDLORA"] -->|可选| N
    N -->|输出| Z["model · WANVIDEOMODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `WANVIDEOMODEL` | — |
| 可选 | `lora` | `WANVIDLORA` | — |
| 输出 1 | `model` | `WANVIDEOMODEL` | — |

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-10.md)　·　[下一页](ports-12.md)
