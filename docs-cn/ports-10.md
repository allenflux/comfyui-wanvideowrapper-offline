# ComfyUI-WanVideoWrapper · 接线图册

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-09.md)　·　[下一页](ports-11.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [WanVideo MiniMax Remover Embeds](#node-91) | `WanVideoMiniMaxRemoverEmbeds` | 5 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Model Loader](#node-92) | `WanVideoModelLoader` | 4 / 10 | `WANVIDEOMODEL` |
| [WanVideo MTV Crafter Motion](#node-93) | `WanVideoAddMTVMotion` | 5 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Pass Images From Samples](#node-94) | `WanVideoPassImagesFromSamples` | 1 / 0 | `IMAGE` · `STRING` |
| [WanVideo Phantom Embeds](#node-95) | `WanVideoPhantomEmbeds` | 5 / 4 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Preview Embeds](#node-96) | `WanVideoPreviewEmbeds` | 1 / 0 | `LATENT` · `MASK` |
| [WanVideo RealisDance Latents](#node-97) | `WanVideoRealisDanceLatents` | 3 / 2 | `ADD_COND_LATENTS` |
| [WanVideo ReCamMaster Camera Embed](#node-98) | `WanVideoReCamMasterCameraEmbed` | 2 / 0 | `WANVIDIMAGE_EMBEDS` · `CAMERAPOSES` |
| [WanVideo ReCamMaster Default Camera](#node-99) | `WanVideoReCamMasterDefaultCamera` | 2 / 0 | `CAMERAPOSES` |
| [WanVideo ReCamMaster Generate Orbit Camera](#node-100) | `WanVideoReCamMasterGenerateOrbitCamera` | 2 / 0 | `CAMERAPOSES` |

<a name="node-91"></a>

### WanVideo MiniMax Remover Embeds

工作流标识 `WanVideoMiniMaxRemoverEmbeds`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo MiniMax Remover Embeds"]
    A["width · INT<br/>height · INT<br/>num_frames · INT<br/>latents · LATENT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `width` | `INT` | 64 ～ 8096 |
| 必填 | `height` | `INT` | 64 ～ 8096 |
| 必填 | `num_frames` | `INT` | 1 ～ 10000 |
| 必填 | `latents` | `LATENT` | 潜空间样本 |
| 必填 | `mask_latents` | `LATENT` | 潜空间样本 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-92"></a>

### WanVideo Model Loader

工作流标识 `WanVideoModelLoader`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Model Loader"]
    A["model · COMBO<br/>base_precision · COMBO<br/>quantization · COMBO<br/>load_device · COMBO"] -->|必填| N
    B["attention_mode · COMBO<br/>compile_args · WANCOMPILEARGS<br/>block_swap_args · BLOCKSWAPARGS<br/>lora · WANVIDLORA<br/>另有 6 项"] -->|可选| N
    N -->|输出| Z["model · WANVIDEOMODEL"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `model` | `COMBO` | 下拉选项 |
| 必填 | `base_precision` | `COMBO` | 下拉选项 |
| 必填 | `quantization` | `COMBO` | 下拉选项 |
| 必填 | `load_device` | `COMBO` | 下拉选项 |
| 可选 | `attention_mode` | `COMBO` | 下拉选项 |
| 可选 | `compile_args` | `WANCOMPILEARGS` | — |
| 可选 | `block_swap_args` | `BLOCKSWAPARGS` | — |
| 可选 | `lora` | `WANVIDLORA` | — |
| 可选 | `vram_management_args` | `VRAM_MANAGEMENTARGS` | — |
| 可选 | `extra_model` | `VACEPATH` | — |
| 可选 | `fantasytalking_model` | `FANTASYTALKINGMODEL` | — |
| 可选 | `multitalk_model` | `MULTITALKMODEL` | — |
| 可选 | `fantasyportrait_model` | `FANTASYPORTRAITMODEL` | — |
| 可选 | `rms_norm_function` | `COMBO` | 下拉选项 |
| 输出 1 | `model` | `WANVIDEOMODEL` | — |

<a name="node-93"></a>

### WanVideo MTV Crafter Motion

工作流标识 `WanVideoAddMTVMotion`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo MTV Crafter Motion"]
    A["embeds · WANVIDIMAGE_EMBEDS<br/>mtv_crafter_motion · MTVCRAFTERMOTION<br/>strength · FLOAT<br/>start_percent · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `mtv_crafter_motion` | `MTVCRAFTERMOTION` | — |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-94"></a>

### WanVideo Pass Images From Samples

工作流标识 `WanVideoPassImagesFromSamples`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Pass Images From Samples"]
    A["samples · LATENT"] -->|必填| N
    N -->|输出| Z["images · IMAGE<br/>output_path · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `samples` | `LATENT` | 潜空间样本 |
| 输出 1 | `images` | `IMAGE` | 图像批次 |
| 输出 2 | `output_path` | `STRING` | 文本 |

<a name="node-95"></a>

### WanVideo Phantom Embeds

工作流标识 `WanVideoPhantomEmbeds`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Phantom Embeds"]
    A["num_frames · INT<br/>phantom_latent_1 · LATENT<br/>phantom_cfg_scale · FLOAT<br/>phantom_start_percent · FLOAT<br/>另有 1 项"] -->|必填| N
    B["phantom_latent_2 · LATENT<br/>phantom_latent_3 · LATENT<br/>phantom_latent_4 · LATENT<br/>vace_embeds · WANVIDIMAGE_EMBEDS"] -->|可选| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `num_frames` | `INT` | 1 ～ 10000 |
| 必填 | `phantom_latent_1` | `LATENT` | 潜空间样本 |
| 必填 | `phantom_cfg_scale` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `phantom_start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `phantom_end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `phantom_latent_2` | `LATENT` | 潜空间样本 |
| 可选 | `phantom_latent_3` | `LATENT` | 潜空间样本 |
| 可选 | `phantom_latent_4` | `LATENT` | 潜空间样本 |
| 可选 | `vace_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-96"></a>

### WanVideo Preview Embeds

工作流标识 `WanVideoPreviewEmbeds`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Preview Embeds"]
    A["embeds · WANVIDIMAGE_EMBEDS"] -->|必填| N
    N -->|输出| Z["image_embeds · LATENT<br/>mask · MASK"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 输出 1 | `image_embeds` | `LATENT` | 潜空间样本 |
| 输出 2 | `mask` | `MASK` | 遮罩 |

<a name="node-97"></a>

### WanVideo RealisDance Latents

工作流标识 `WanVideoRealisDanceLatents`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo RealisDance Latents"]
    A["ref_latent · LATENT<br/>pose_cond_start_percent · FLOAT<br/>pose_cond_end_percent · FLOAT"] -->|必填| N
    B["smpl_latent · LATENT<br/>hamer_latent · LATENT"] -->|可选| N
    N -->|输出| Z["add_cond_latents · ADD_COND_LATENTS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `ref_latent` | `LATENT` | 潜空间样本 |
| 必填 | `pose_cond_start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `pose_cond_end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `smpl_latent` | `LATENT` | 潜空间样本 |
| 可选 | `hamer_latent` | `LATENT` | 潜空间样本 |
| 输出 1 | `add_cond_latents` | `ADD_COND_LATENTS` | — |

<a name="node-98"></a>

### WanVideo ReCamMaster Camera Embed

工作流标识 `WanVideoReCamMasterCameraEmbed`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo ReCamMaster Camera Embed"]
    A["camera_poses · CAMERAPOSES<br/>latents · LATENT"] -->|必填| N
    N -->|输出| Z["camera_embeds · WANVIDIMAGE_EMBEDS<br/>camera_poses · CAMERAPOSES"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `camera_poses` | `CAMERAPOSES` | — |
| 必填 | `latents` | `LATENT` | 潜空间样本 |
| 输出 1 | `camera_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 输出 2 | `camera_poses` | `CAMERAPOSES` | — |

<a name="node-99"></a>

### WanVideo ReCamMaster Default Camera

工作流标识 `WanVideoReCamMasterDefaultCamera`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo ReCamMaster Default Camera"]
    A["camera_type · COMBO<br/>latents · LATENT"] -->|必填| N
    N -->|输出| Z["camera_poses · CAMERAPOSES"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `camera_type` | `COMBO` | 下拉选项 |
| 必填 | `latents` | `LATENT` | 潜空间样本 |
| 输出 1 | `camera_poses` | `CAMERAPOSES` | — |

<a name="node-100"></a>

### WanVideo ReCamMaster Generate Orbit Camera

工作流标识 `WanVideoReCamMasterGenerateOrbitCamera`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo ReCamMaster Generate Orbit Camera"]
    A["num_frames · INT<br/>degrees · INT"] -->|必填| N
    N -->|输出| Z["camera_poses · CAMERAPOSES"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `num_frames` | `INT` | 1 ～ 1000 |
| 必填 | `degrees` | `INT` | -180 ～ 180 |
| 输出 1 | `camera_poses` | `CAMERAPOSES` | — |

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-09.md)　·　[下一页](ports-11.md)
