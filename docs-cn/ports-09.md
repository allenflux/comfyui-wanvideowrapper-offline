# ComfyUI-WanVideoWrapper · 接线图册

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-08.md)　·　[下一页](ports-10.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [WanVideo ImageToVideo Encode](#node-81) | `WanVideoImageToVideoEncode` | 7 / 12 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Latent ReScale](#node-82) | `WanVideoLatentReScale` | 2 / 0 | `LATENT` |
| [WanVideo Long I2V Multi/InfiniteTalk](#node-83) | `WanVideoImageToVideoMultiTalk` | 7 / 5 | `WANVIDIMAGE_EMBEDS` · `STRING` |
| [WanVideo Long SkyReelsV3 A2V](#node-84) | `WanVideoImageToVideoSkyreelsv3_audio` | 9 / 4 | `WANVIDIMAGE_EMBEDS` · `STRING` |
| [WanVideo Loop Args](#node-85) | `WanVideoLoopArgs` | 3 / 0 | `LOOPARGS` |
| [WanVideo Lora Block Edit](#node-86) | `WanVideoLoraBlockEdit` | 40 / 1 | `SELECTEDBLOCKS` |
| [WanVideo Lora Select](#node-87) | `WanVideoLoraSelect` | 2 / 4 | `WANVIDLORA` |
| [WanVideo Lora Select By Name](#node-88) | `WanVideoLoraSelectByName` | 2 / 4 | `WANVIDLORA` |
| [WanVideo Lora Select Multi](#node-89) | `WanVideoLoraSelectMulti` | 10 / 4 | `WANVIDLORA` |
| [WanVideo MagCache](#node-90) | `WanVideoMagCache` | 5 / 0 | `CACHEARGS` |

<a name="node-81"></a>

### WanVideo ImageToVideo Encode

工作流标识 `WanVideoImageToVideoEncode`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo ImageToVideo Encode"]
    A["width · INT<br/>height · INT<br/>num_frames · INT<br/>noise_aug_strength · FLOAT<br/>另有 3 项"] -->|必填| N
    B["vae · WANVAE<br/>clip_embeds · WANVIDIMAGE_CLIPEMBEDS<br/>start_image · IMAGE<br/>end_image · IMAGE<br/>另有 8 项"] -->|可选| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 64 ～ 8096 |
| 必填 | `height` | `INT` | 64 ～ 8096 |
| 必填 | `num_frames` | `INT` | 1 ～ 10000 |
| 必填 | `noise_aug_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `start_latent_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `end_latent_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `force_offload` | `BOOLEAN` | 布尔值 |
| 可选 | `vae` | `WANVAE` | — |
| 可选 | `clip_embeds` | `WANVIDIMAGE_CLIPEMBEDS` | — |
| 可选 | `start_image` | `IMAGE` | 图像批次 |
| 可选 | `end_image` | `IMAGE` | 图像批次 |
| 可选 | `control_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 可选 | `fun_or_fl2v_model` | `BOOLEAN` | 布尔值 |
| 可选 | `temporal_mask` | `MASK` | 遮罩 |
| 可选 | `extra_latents` | `LATENT` | 潜空间样本 |
| 可选 | `tiled_vae` | `BOOLEAN` | 布尔值 |
| 可选 | `add_cond_latents` | `ADD_COND_LATENTS` | — |
| 可选 | `augment_empty_frames` | `FLOAT` | 0.0 ～ 10.0 |
| 可选 | `empty_frame_pad_image` | `IMAGE` | 图像批次 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-82"></a>

### WanVideo Latent ReScale

工作流标识 `WanVideoLatentReScale`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Latent ReScale"]
    A["samples · LATENT<br/>direction · COMBO"] -->|必填| N
    N -->|输出| Z["samples · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 必填 | `direction` | `COMBO` | `comfy_to_wrapper` / `wrapper_to_comfy` |
| 输出 1 | `samples` | `LATENT` | 潜空间样本 |

<a name="node-83"></a>

### WanVideo Long I2V Multi/InfiniteTalk

工作流标识 `WanVideoImageToVideoMultiTalk`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Long I2V Multi/InfiniteTalk"]
    A["vae · WANVAE<br/>width · INT<br/>height · INT<br/>frame_window_size · INT<br/>另有 3 项"] -->|必填| N
    B["start_image · IMAGE<br/>tiled_vae · BOOLEAN<br/>clip_embeds · WANVIDIMAGE_CLIPEMBEDS<br/>mode · COMBO<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS<br/>output_path · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `vae` | `WANVAE` | — |
| 必填 | `width` | `INT` | 64 ～ 2048 |
| 必填 | `height` | `INT` | 64 ～ 29048 |
| 必填 | `frame_window_size` | `INT` | 1 ～ 10000 |
| 必填 | `motion_frame` | `INT` | 1 ～ 10000 |
| 必填 | `force_offload` | `BOOLEAN` | 布尔值 |
| 必填 | `colormatch` | `COMBO` | 下拉选项 |
| 可选 | `start_image` | `IMAGE` | 图像批次 |
| 可选 | `tiled_vae` | `BOOLEAN` | 布尔值 |
| 可选 | `clip_embeds` | `WANVIDIMAGE_CLIPEMBEDS` | — |
| 可选 | `mode` | `COMBO` | `auto` / `multitalk` / `infinitetalk` |
| 可选 | `output_path` | `STRING` | 文本 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 输出 2 | `output_path` | `STRING` | 文本 |

<a name="node-84"></a>

### WanVideo Long SkyReelsV3 A2V

工作流标识 `WanVideoImageToVideoSkyreelsv3_audio`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Long SkyReelsV3 A2V"]
    A["vae · WANVAE<br/>width · INT<br/>height · INT<br/>frame_window_size · INT<br/>另有 5 项"] -->|必填| N
    B["start_image · IMAGE<br/>reference_video · IMAGE<br/>clip_embeds · WANVIDIMAGE_CLIPEMBEDS<br/>output_path · STRING"] -->|可选| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS<br/>output_path · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `vae` | `WANVAE` | — |
| 必填 | `width` | `INT` | 64 ～ 2048 |
| 必填 | `height` | `INT` | 64 ～ 29048 |
| 必填 | `frame_window_size` | `INT` | 1 ～ 10000 |
| 必填 | `motion_frame` | `INT` | 1 ～ 10000 |
| 必填 | `drop_frames` | `INT` | 0 ～ 10000 |
| 必填 | `tiled_vae` | `BOOLEAN` | 布尔值 |
| 必填 | `force_offload` | `BOOLEAN` | 布尔值 |
| 必填 | `colormatch` | `COMBO` | 下拉选项 |
| 可选 | `start_image` | `IMAGE` | 图像批次 |
| 可选 | `reference_video` | `IMAGE` | 图像批次 |
| 可选 | `clip_embeds` | `WANVIDIMAGE_CLIPEMBEDS` | — |
| 可选 | `output_path` | `STRING` | 文本 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 输出 2 | `output_path` | `STRING` | 文本 |

<a name="node-85"></a>

### WanVideo Loop Args

工作流标识 `WanVideoLoopArgs`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Loop Args"]
    A["shift_skip · INT<br/>start_percent · FLOAT<br/>end_percent · FLOAT"] -->|必填| N
    N -->|输出| Z["loop_args · LOOPARGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `shift_skip` | `INT` | 整数 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `loop_args` | `LOOPARGS` | — |

<a name="node-86"></a>

### WanVideo Lora Block Edit

工作流标识 `WanVideoLoraBlockEdit`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Lora Block Edit"]
    A["blocks.0. · BOOLEAN<br/>blocks.1. · BOOLEAN<br/>blocks.2. · BOOLEAN<br/>blocks.3. · BOOLEAN<br/>另有 36 项"] -->|必填| N
    B["layer_filter · STRING"] -->|可选| N
    N -->|输出| Z["blocks · SELECTEDBLOCKS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `blocks.0.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.1.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.2.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.3.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.4.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.5.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.6.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.7.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.8.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.9.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.10.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.11.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.12.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.13.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.14.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.15.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.16.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.17.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.18.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.19.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.20.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.21.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.22.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.23.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.24.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.25.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.26.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.27.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.28.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.29.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.30.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.31.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.32.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.33.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.34.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.35.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.36.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.37.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.38.` | `BOOLEAN` | 布尔值 |
| 必填 | `blocks.39.` | `BOOLEAN` | 布尔值 |
| 可选 | `layer_filter` | `STRING` | 文本 |
| 输出 1 | `blocks` | `SELECTEDBLOCKS` | — |

<a name="node-87"></a>

### WanVideo Lora Select

工作流标识 `WanVideoLoraSelect`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Lora Select"]
    A["lora · COMBO<br/>strength · FLOAT"] -->|必填| N
    B["prev_lora · WANVIDLORA<br/>blocks · SELECTEDBLOCKS<br/>low_mem_load · BOOLEAN<br/>merge_loras · BOOLEAN"] -->|可选| N
    N -->|输出| Z["lora · WANVIDLORA"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `lora` | `COMBO` | 下拉选项 |
| 必填 | `strength` | `FLOAT` | -1000.0 ～ 1000.0 |
| 可选 | `prev_lora` | `WANVIDLORA` | — |
| 可选 | `blocks` | `SELECTEDBLOCKS` | — |
| 可选 | `low_mem_load` | `BOOLEAN` | 布尔值 |
| 可选 | `merge_loras` | `BOOLEAN` | 布尔值 |
| 输出 1 | `lora` | `WANVIDLORA` | — |

<a name="node-88"></a>

### WanVideo Lora Select By Name

工作流标识 `WanVideoLoraSelectByName`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Lora Select By Name"]
    A["lora_name · STRING<br/>strength · FLOAT"] -->|必填| N
    B["prev_lora · WANVIDLORA<br/>blocks · SELECTEDBLOCKS<br/>low_mem_load · BOOLEAN<br/>merge_loras · BOOLEAN"] -->|可选| N
    N -->|输出| Z["lora · WANVIDLORA"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `lora_name` | `STRING` | 文本 |
| 必填 | `strength` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `prev_lora` | `WANVIDLORA` | — |
| 可选 | `blocks` | `SELECTEDBLOCKS` | — |
| 可选 | `low_mem_load` | `BOOLEAN` | 布尔值 |
| 可选 | `merge_loras` | `BOOLEAN` | 布尔值 |
| 输出 1 | `lora` | `WANVIDLORA` | — |

<a name="node-89"></a>

### WanVideo Lora Select Multi

工作流标识 `WanVideoLoraSelectMulti`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Lora Select Multi"]
    A["lora_0 · COMBO<br/>strength_0 · FLOAT<br/>lora_1 · COMBO<br/>strength_1 · FLOAT<br/>另有 6 项"] -->|必填| N
    B["prev_lora · WANVIDLORA<br/>blocks · SELECTEDBLOCKS<br/>low_mem_load · BOOLEAN<br/>merge_loras · BOOLEAN"] -->|可选| N
    N -->|输出| Z["lora · WANVIDLORA"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `lora_0` | `COMBO` | 下拉选项 |
| 必填 | `strength_0` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_1` | `COMBO` | 下拉选项 |
| 必填 | `strength_1` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_2` | `COMBO` | 下拉选项 |
| 必填 | `strength_2` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_3` | `COMBO` | 下拉选项 |
| 必填 | `strength_3` | `FLOAT` | -10.0 ～ 10.0 |
| 必填 | `lora_4` | `COMBO` | 下拉选项 |
| 必填 | `strength_4` | `FLOAT` | -10.0 ～ 10.0 |
| 可选 | `prev_lora` | `WANVIDLORA` | — |
| 可选 | `blocks` | `SELECTEDBLOCKS` | — |
| 可选 | `low_mem_load` | `BOOLEAN` | 布尔值 |
| 可选 | `merge_loras` | `BOOLEAN` | 布尔值 |
| 输出 1 | `lora` | `WANVIDLORA` | — |

<a name="node-90"></a>

### WanVideo MagCache

工作流标识 `WanVideoMagCache`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo MagCache"]
    A["magcache_thresh · FLOAT<br/>magcache_K · INT<br/>start_step · INT<br/>end_step · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["cache_args · CACHEARGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `magcache_thresh` | `FLOAT` | 0.0 ～ 0.3 |
| 必填 | `magcache_K` | `INT` | 0 ～ 6 |
| 必填 | `start_step` | `INT` | 0 ～ 9999 |
| 必填 | `end_step` | `INT` | -1 ～ 9999 |
| 必填 | `cache_device` | `COMBO` | 下拉选项 |
| 输出 1 | `cache_args` | `CACHEARGS` | — |

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-08.md)　·　[下一页](ports-10.md)
