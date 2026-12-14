# ComfyUI-WanVideoWrapper · 接线图册

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [WanVideo Add WanMove Tracks](#node-51) | `WanVideoAddWanMoveTracks` | 2 / 3 | `WANVIDIMAGE_EMBEDS` · `TRACKS` |
| [WanVideo Animate Embeds](#node-52) | `WanVideoAnimateEmbeds` | 9 / 8 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Apply NAG](#node-53) | `WanVideoApplyNAG` | 5 / 1 | `WANVIDEOTEXTEMBEDS` |
| [WanVideo ATI Comfy](#node-54) | `WanVideoATI_comfy` | 6 / 0 | `MODEL` |
| [WanVideo ATI Tracks](#node-55) | `WanVideoATITracks` | 8 / 0 | `WANVIDEOMODEL` |
| [WanVideo ATI Tracks Visualize](#node-56) | `WanVideoATITracksVisualize` | 5 / 0 | `IMAGE` |
| [WanVideo Block List](#node-57) | `WanVideoBlockList` | 1 / 0 | `INT` |
| [WanVideo Block Swap](#node-58) | `WanVideoBlockSwap` | 3 / 4 | `BLOCKSWAPARGS` |
| [WanVideo CLIP Text Encoder Loader](#node-59) | `LoadWanVideoClipTextEncoder` | 2 / 1 | `CLIP_VISION` |
| [WanVideo ClipVision Encode](#node-60) | `WanVideoClipVisionEncode` | 7 / 4 | `WANVIDIMAGE_CLIPEMBEDS` |

<a name="node-51"></a>

### WanVideo Add WanMove Tracks

工作流标识 `WanVideoAddWanMoveTracks`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Add WanMove Tracks"]
    A["image_embeds · WANVIDIMAGE_EMBEDS<br/>strength · FLOAT"] -->|必填| N
    B["track_mask · MASK<br/>track_coords · STRING<br/>tracks · TRACKS"] -->|可选| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS<br/>tracks · TRACKS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 10.0 |
| 可选 | `track_mask` | `MASK` | 遮罩 |
| 可选 | `track_coords` | `STRING` | 接线输入 |
| 可选 | `tracks` | `TRACKS` | — |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 输出 2 | `tracks` | `TRACKS` | — |

<a name="node-52"></a>

### WanVideo Animate Embeds

工作流标识 `WanVideoAnimateEmbeds`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Animate Embeds"]
    A["vae · WANVAE<br/>width · INT<br/>height · INT<br/>num_frames · INT<br/>另有 5 项"] -->|必填| N
    B["clip_embeds · WANVIDIMAGE_CLIPEMBEDS<br/>ref_images · IMAGE<br/>pose_images · IMAGE<br/>face_images · IMAGE<br/>另有 4 项"] -->|可选| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `vae` | `WANVAE` | — |
| 必填 | `width` | `INT` | 64 ～ 8096 |
| 必填 | `height` | `INT` | 64 ～ 8096 |
| 必填 | `num_frames` | `INT` | 1 ～ 10000 |
| 必填 | `force_offload` | `BOOLEAN` | 布尔值 |
| 必填 | `frame_window_size` | `INT` | 1 ～ 10000 |
| 必填 | `colormatch` | `COMBO` | 下拉选项 |
| 必填 | `pose_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `face_strength` | `FLOAT` | 0.0 ～ 10.0 |
| 可选 | `clip_embeds` | `WANVIDIMAGE_CLIPEMBEDS` | — |
| 可选 | `ref_images` | `IMAGE` | 图像批次 |
| 可选 | `pose_images` | `IMAGE` | 图像批次 |
| 可选 | `face_images` | `IMAGE` | 图像批次 |
| 可选 | `bg_images` | `IMAGE` | 图像批次 |
| 可选 | `mask` | `MASK` | 遮罩 |
| 可选 | `start_ref_image` | `IMAGE` | 图像批次 |
| 可选 | `tiled_vae` | `BOOLEAN` | 布尔值 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-53"></a>

### WanVideo Apply NAG

工作流标识 `WanVideoApplyNAG`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Apply NAG"]
    A["original_text_embeds · WANVIDEOTEXTEMBEDS<br/>nag_text_embeds · WANVIDEOTEXTEMBEDS<br/>nag_scale · FLOAT<br/>nag_tau · FLOAT<br/>另有 1 项"] -->|必填| N
    B["inplace · BOOLEAN"] -->|可选| N
    N -->|输出| Z["text_embeds · WANVIDEOTEXTEMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `original_text_embeds` | `WANVIDEOTEXTEMBEDS` | — |
| 必填 | `nag_text_embeds` | `WANVIDEOTEXTEMBEDS` | — |
| 必填 | `nag_scale` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `nag_tau` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `nag_alpha` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `inplace` | `BOOLEAN` | 布尔值 |
| 输出 1 | `text_embeds` | `WANVIDEOTEXTEMBEDS` | — |

<a name="node-54"></a>

### WanVideo ATI Comfy

工作流标识 `WanVideoATI_comfy`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo ATI Comfy"]
    A["model · MODEL<br/>width · INT<br/>height · INT<br/>tracks · STRING<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["model · MODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `MODEL` | 扩散模型 |
| 必填 | `width` | `INT` | 64 ～ 2048 |
| 必填 | `height` | `INT` | 64 ～ 29048 |
| 必填 | `tracks` | `STRING` | 文本 |
| 必填 | `temperature` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `topk` | `INT` | 1 ～ 10 |
| 输出 1 | `model` | `MODEL` | 扩散模型 |

<a name="node-55"></a>

### WanVideo ATI Tracks

工作流标识 `WanVideoATITracks`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo ATI Tracks"]
    A["model · WANVIDEOMODEL<br/>tracks · STRING<br/>width · INT<br/>height · INT<br/>另有 4 项"] -->|必填| N
    N -->|输出| Z["model · WANVIDEOMODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `WANVIDEOMODEL` | — |
| 必填 | `tracks` | `STRING` | 文本 |
| 必填 | `width` | `INT` | 64 ～ 2048 |
| 必填 | `height` | `INT` | 64 ～ 29048 |
| 必填 | `temperature` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `topk` | `INT` | 1 ～ 10 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `model` | `WANVIDEOMODEL` | — |

<a name="node-56"></a>

### WanVideo ATI Tracks Visualize

工作流标识 `WanVideoATITracksVisualize`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo ATI Tracks Visualize"]
    A["images · IMAGE<br/>tracks · STRING<br/>min_radius · INT<br/>max_radius · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `tracks` | `STRING` | 文本 |
| 必填 | `min_radius` | `INT` | 0 ～ 100 |
| 必填 | `max_radius` | `INT` | 0 ～ 100 |
| 必填 | `max_retain` | `INT` | 0 ～ 100 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

<a name="node-57"></a>

### WanVideo Block List

工作流标识 `WanVideoBlockList`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Block List"]
    A["blocks · STRING"] -->|必填| N
    N -->|输出| Z["block_list · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `blocks` | `STRING` | 文本 |
| 输出 1 | `block_list` | `INT` | 整数 |

<a name="node-58"></a>

### WanVideo Block Swap

工作流标识 `WanVideoBlockSwap`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Block Swap"]
    A["blocks_to_swap · INT<br/>offload_img_emb · BOOLEAN<br/>offload_txt_emb · BOOLEAN"] -->|必填| N
    B["use_non_blocking · BOOLEAN<br/>vace_blocks_to_swap · INT<br/>prefetch_blocks · INT<br/>block_swap_debug · BOOLEAN"] -->|可选| N
    N -->|输出| Z["block_swap_args · BLOCKSWAPARGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `blocks_to_swap` | `INT` | 0 ～ 48 |
| 必填 | `offload_img_emb` | `BOOLEAN` | 布尔值 |
| 必填 | `offload_txt_emb` | `BOOLEAN` | 布尔值 |
| 可选 | `use_non_blocking` | `BOOLEAN` | 布尔值 |
| 可选 | `vace_blocks_to_swap` | `INT` | 0 ～ 15 |
| 可选 | `prefetch_blocks` | `INT` | 0 ～ 40 |
| 可选 | `block_swap_debug` | `BOOLEAN` | 布尔值 |
| 输出 1 | `block_swap_args` | `BLOCKSWAPARGS` | — |

<a name="node-59"></a>

### WanVideo CLIP Text Encoder Loader

工作流标识 `LoadWanVideoClipTextEncoder`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo CLIP Text Encoder Loader"]
    A["model_name · COMBO<br/>precision · COMBO"] -->|必填| N
    B["load_device · COMBO"] -->|可选| N
    N -->|输出| Z["wan_clip_vision · CLIP_VISION"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model_name` | `COMBO` | 下拉选项 |
| 必填 | `precision` | `COMBO` | `fp16` / `fp32` / `bf16` |
| 可选 | `load_device` | `COMBO` | 下拉选项 |
| 输出 1 | `wan_clip_vision` | `CLIP_VISION` | — |

<a name="node-60"></a>

### WanVideo ClipVision Encode

工作流标识 `WanVideoClipVisionEncode`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo ClipVision Encode"]
    A["clip_vision · CLIP_VISION<br/>image_1 · IMAGE<br/>strength_1 · FLOAT<br/>strength_2 · FLOAT<br/>另有 3 项"] -->|必填| N
    B["image_2 · IMAGE<br/>negative_image · IMAGE<br/>tiles · INT<br/>ratio · FLOAT"] -->|可选| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_CLIPEMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `clip_vision` | `CLIP_VISION` | — |
| 必填 | `image_1` | `IMAGE` | 图像批次 |
| 必填 | `strength_1` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `strength_2` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `crop` | `COMBO` | 下拉选项 |
| 必填 | `combine_embeds` | `COMBO` | 下拉选项 |
| 必填 | `force_offload` | `BOOLEAN` | 布尔值 |
| 可选 | `image_2` | `IMAGE` | 图像批次 |
| 可选 | `negative_image` | `IMAGE` | 图像批次 |
| 可选 | `tiles` | `INT` | 0 ～ 16 |
| 可选 | `ratio` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_CLIPEMBEDS` | — |

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-05.md)　·　[下一页](ports-07.md)
