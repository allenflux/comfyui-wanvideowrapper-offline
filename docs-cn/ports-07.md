# ComfyUI-WanVideoWrapper · 接线图册

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [WanVideo Combine Embeds](#node-61) | `WanVideoCombineEmbeds` | 2 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Context Options](#node-62) | `WanVideoContextOptions` | 6 / 2 | `WANVIDCONTEXT` |
| [WanVideo Control Embeds](#node-63) | `WanVideoControlEmbeds` | 3 / 1 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Controlnet Apply](#node-64) | `WanVideoControlnet` | 7 / 0 | `WANVIDEOMODEL` |
| [WanVideo Controlnet Loader](#node-65) | `WanVideoControlnetLoader` | 4 / 0 | `WANVIDEOCONTROLNET` |
| [WanVideo Decode](#node-66) | `WanVideoDecode` | 7 / 1 | `IMAGE` |
| [WanVideo Diffusion Forcing Sampler](#node-67) | `WanVideoDiffusionForcingSampler` | 11 / 8 | `LATENT` |
| [WanVideo Draw WanMove Tracks](#node-68) | `WanVideoWanDrawWanMoveTracks` | 2 / 4 | `IMAGE` |
| [WanVideo EasyCache](#node-69) | `WanVideoEasyCache` | 4 / 0 | `CACHEARGS` |
| [WanVideo Empty Embeds](#node-70) | `WanVideoEmptyEmbeds` | 3 / 2 | `WANVIDIMAGE_EMBEDS` |

<a name="node-61"></a>

### WanVideo Combine Embeds

工作流标识 `WanVideoCombineEmbeds`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Combine Embeds"]
    A["embeds_1 · WANVIDIMAGE_EMBEDS<br/>embeds_2 · WANVIDIMAGE_EMBEDS"] -->|必填| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `embeds_1` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `embeds_2` | `WANVIDIMAGE_EMBEDS` | — |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-62"></a>

### WanVideo Context Options

工作流标识 `WanVideoContextOptions`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Context Options"]
    A["context_schedule · COMBO<br/>context_frames · INT<br/>context_stride · INT<br/>context_overlap · INT<br/>另有 2 项"] -->|必填| N
    B["fuse_method · COMBO<br/>reference_latent · LATENT"] -->|可选| N
    N -->|输出| Z["context_options · WANVIDCONTEXT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `context_schedule` | `COMBO` | 下拉选项 |
| 必填 | `context_frames` | `INT` | 2 ～ 1000 |
| 必填 | `context_stride` | `INT` | 4 ～ 100 |
| 必填 | `context_overlap` | `INT` | 4 ～ 100 |
| 必填 | `freenoise` | `BOOLEAN` | 布尔值 |
| 必填 | `verbose` | `BOOLEAN` | 布尔值 |
| 可选 | `fuse_method` | `COMBO` | 下拉选项 |
| 可选 | `reference_latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `context_options` | `WANVIDCONTEXT` | — |

<a name="node-63"></a>

### WanVideo Control Embeds

工作流标识 `WanVideoControlEmbeds`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Control Embeds"]
    A["start_percent · FLOAT<br/>end_percent · FLOAT<br/>latents · LATENT"] -->|必填| N
    B["fun_ref_image · LATENT"] -->|可选| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `latents` | `LATENT` | 潜空间样本 |
| 可选 | `fun_ref_image` | `LATENT` | 潜空间样本 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-64"></a>

### WanVideo Controlnet Apply

工作流标识 `WanVideoControlnet`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Controlnet Apply"]
    A["model · WANVIDEOMODEL<br/>controlnet · WANVIDEOCONTROLNET<br/>control_images · IMAGE<br/>strength · FLOAT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["model · WANVIDEOMODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `WANVIDEOMODEL` | — |
| 必填 | `controlnet` | `WANVIDEOCONTROLNET` | — |
| 必填 | `control_images` | `IMAGE` | 图像批次 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `control_stride` | `INT` | 1 ～ 8 |
| 必填 | `control_start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `control_end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `model` | `WANVIDEOMODEL` | — |

<a name="node-65"></a>

### WanVideo Controlnet Loader

工作流标识 `WanVideoControlnetLoader`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Controlnet Loader"]
    A["model · COMBO<br/>base_precision · COMBO<br/>quantization · COMBO<br/>load_device · COMBO"] -->|必填| N
    N -->|输出| Z["controlnet · WANVIDEOCONTROLNET"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `base_precision` | `COMBO` | 下拉选项 |
| 必填 | `quantization` | `COMBO` | 下拉选项 |
| 必填 | `load_device` | `COMBO` | 下拉选项 |
| 输出 1 | `controlnet` | `WANVIDEOCONTROLNET` | — |

<a name="node-66"></a>

### WanVideo Decode

工作流标识 `WanVideoDecode`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Decode"]
    A["vae · WANVAE<br/>samples · LATENT<br/>enable_vae_tiling · BOOLEAN<br/>tile_x · INT<br/>另有 3 项"] -->|必填| N
    B["normalization · COMBO"] -->|可选| N
    N -->|输出| Z["images · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `vae` | `WANVAE` | — |
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 必填 | `enable_vae_tiling` | `BOOLEAN` | 布尔值 |
| 必填 | `tile_x` | `INT` | 40 ～ 2048 |
| 必填 | `tile_y` | `INT` | 40 ～ 2048 |
| 必填 | `tile_stride_x` | `INT` | 32 ～ 2040 |
| 必填 | `tile_stride_y` | `INT` | 32 ～ 2040 |
| 可选 | `normalization` | `COMBO` | 下拉选项 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |

<a name="node-67"></a>

### WanVideo Diffusion Forcing Sampler

工作流标识 `WanVideoDiffusionForcingSampler`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Diffusion Forcing Sampler"]
    A["model · WANVIDEOMODEL<br/>text_embeds · WANVIDEOTEXTEMBEDS<br/>image_embeds · WANVIDIMAGE_EMBEDS<br/>addnoise_condition · INT<br/>另有 7 项"] -->|必填| N
    B["samples · LATENT<br/>prefix_samples · LATENT<br/>denoise_strength · FLOAT<br/>cache_args · CACHEARGS<br/>另有 4 项"] -->|可选| N
    N -->|输出| Z["samples · LATENT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `WANVIDEOMODEL` | — |
| 必填 | `text_embeds` | `WANVIDEOTEXTEMBEDS` | — |
| 必填 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `addnoise_condition` | `INT` | 0 ～ 1000 |
| 必填 | `fps` | `FLOAT` | 1.0 ～ 120.0 |
| 必填 | `steps` | `INT` | 整数 |
| 必填 | `cfg` | `FLOAT` | 0.0 ～ 30.0 |
| 必填 | `shift` | `FLOAT` | 0.0 ～ 1000.0 |
| 必填 | `seed` | `INT` | 整数 |
| 必填 | `force_offload` | `BOOLEAN` | 布尔值 |
| 必填 | `scheduler` | `COMBO` | 下拉选项 |
| 可选 | `samples` | `LATENT` | 潜空间样本 |
| 可选 | `prefix_samples` | `LATENT` | 潜空间样本 |
| 可选 | `denoise_strength` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `cache_args` | `CACHEARGS` | — |
| 可选 | `slg_args` | `SLGARGS` | — |
| 可选 | `rope_function` | `COMBO` | 下拉选项 |
| 可选 | `experimental_args` | `EXPERIMENTALARGS` | — |
| 可选 | `unianimate_poses` | `UNIANIMATE_POSE` | — |
| 输出 1 | `samples` | `LATENT` | 潜空间样本 |

<a name="node-68"></a>

### WanVideo Draw WanMove Tracks

工作流标识 `WanVideoWanDrawWanMoveTracks`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Draw WanMove Tracks"]
    A["images · IMAGE<br/>tracks · TRACKS"] -->|必填| N
    B["line_resolution · INT<br/>circle_size · INT<br/>opacity · FLOAT<br/>line_width · INT"] -->|可选| N
    N -->|输出| Z["image · IMAGE"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `tracks` | `TRACKS` | — |
| 可选 | `line_resolution` | `INT` | 4 ～ 64 |
| 可选 | `circle_size` | `INT` | 1 ～ 20 |
| 可选 | `opacity` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `line_width` | `INT` | 1 ～ 50 |
| 输出 1 | `image` | `IMAGE` | 图像批次 |

<a name="node-69"></a>

### WanVideo EasyCache

工作流标识 `WanVideoEasyCache`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo EasyCache"]
    A["easycache_thresh · FLOAT<br/>start_step · INT<br/>end_step · INT<br/>cache_device · COMBO"] -->|必填| N
    N -->|输出| Z["cache_args · CACHEARGS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `easycache_thresh` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `start_step` | `INT` | 0 ～ 9999 |
| 必填 | `end_step` | `INT` | -1 ～ 9999 |
| 必填 | `cache_device` | `COMBO` | 下拉选项 |
| 输出 1 | `cache_args` | `CACHEARGS` | — |

<a name="node-70"></a>

### WanVideo Empty Embeds

工作流标识 `WanVideoEmptyEmbeds`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Empty Embeds"]
    A["width · INT<br/>height · INT<br/>num_frames · INT"] -->|必填| N
    B["control_embeds · WANVIDIMAGE_EMBEDS<br/>extra_latents · LATENT"] -->|可选| N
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
| 可选 | `control_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 可选 | `extra_latents` | `LATENT` | 潜空间样本 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-06.md)　·　[下一页](ports-08.md)
