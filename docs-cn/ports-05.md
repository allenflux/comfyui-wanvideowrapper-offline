# ComfyUI-WanVideoWrapper · 接线图册

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [WanVideo Add OneToAll Pose Embeds](#node-41) | `WanVideoAddOneToAllPoseEmbeds` | 5 / 2 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add OneToAll Reference Embeds](#node-42) | `WanVideoAddOneToAllReferenceEmbeds` | 6 / 1 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add Pusa Noise](#node-43) | `WanVideoAddPusaNoise` | 3 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add S2V Embeds](#node-44) | `WanVideoAddS2VEmbeds` | 5 / 5 | `WANVIDIMAGE_EMBEDS` · `INT` |
| [WanVideo Add SCAIL Pose Embeds](#node-45) | `WanVideoAddSCAILPoseEmbeds` | 6 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add SCAIL Reference Embeds](#node-46) | `WanVideoAddSCAILReferenceEmbeds` | 6 / 1 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add StandIn Latent](#node-47) | `WanVideoAddStandInLatent` | 3 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add SteadyDancer Embeds](#node-48) | `WanVideoAddSteadyDancerEmbeds` | 6 / 2 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add StoryMem Latents](#node-49) | `WanVideoAddStoryMemLatents` | 5 / 0 | `WANVIDIMAGE_EMBEDS` |
| [WanVideo Add TTMLatents](#node-50) | `WanVideoAddTTMLatents` | 5 / 0 | `WANVIDIMAGE_EMBEDS` |

<a name="node-41"></a>

### WanVideo Add OneToAll Pose Embeds

工作流标识 `WanVideoAddOneToAllPoseEmbeds`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Add OneToAll Pose Embeds"]
    A["embeds · WANVIDIMAGE_EMBEDS<br/>pose_images · IMAGE<br/>strength · FLOAT<br/>start_percent · FLOAT<br/>另有 1 项"] -->|必填| N
    B["pose_prefix_image · IMAGE<br/>pose_cfg_scale · FLOAT"] -->|可选| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `pose_images` | `IMAGE` | 图像批次 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `pose_prefix_image` | `IMAGE` | 图像批次 |
| 可选 | `pose_cfg_scale` | `FLOAT` | 0.0 ～ 10.0 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-42"></a>

### WanVideo Add OneToAll Reference Embeds

工作流标识 `WanVideoAddOneToAllReferenceEmbeds`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Add OneToAll Reference Embeds"]
    A["embeds · WANVIDIMAGE_EMBEDS<br/>vae · WANVAE<br/>ref_image · IMAGE<br/>strength · FLOAT<br/>另有 2 项"] -->|必填| N
    B["ref_mask · MASK"] -->|可选| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `vae` | `WANVAE` | — |
| 必填 | `ref_image` | `IMAGE` | 图像批次 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `ref_mask` | `MASK` | 遮罩 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-43"></a>

### WanVideo Add Pusa Noise

工作流标识 `WanVideoAddPusaNoise`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Add Pusa Noise"]
    A["embeds · WANVIDIMAGE_EMBEDS<br/>noise_multipliers · FLOAT<br/>noisy_steps · INT"] -->|必填| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `noise_multipliers` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `noisy_steps` | `INT` | -1 ～ 1000 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-44"></a>

### WanVideo Add S2V Embeds

工作流标识 `WanVideoAddS2VEmbeds`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Add S2V Embeds"]
    A["embeds · WANVIDIMAGE_EMBEDS<br/>frame_window_size · INT<br/>audio_scale · FLOAT<br/>pose_start_percent · FLOAT<br/>另有 1 项"] -->|必填| N
    B["audio_encoder_output · AUDIO_ENCODER_OUTPUT<br/>ref_latent · LATENT<br/>pose_latent · LATENT<br/>vae · WANVAE<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS<br/>audio_frame_count · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `frame_window_size` | `INT` | 1 ～ 100000 |
| 必填 | `audio_scale` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `pose_start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `pose_end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `audio_encoder_output` | `AUDIO_ENCODER_OUTPUT` | — |
| 可选 | `ref_latent` | `LATENT` | 潜空间样本 |
| 可选 | `pose_latent` | `LATENT` | 潜空间样本 |
| 可选 | `vae` | `WANVAE` | — |
| 可选 | `enable_framepack` | `BOOLEAN` | 布尔值 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 输出 2 | `audio_frame_count` | `INT` | 整数 |

<a name="node-45"></a>

### WanVideo Add SCAIL Pose Embeds

工作流标识 `WanVideoAddSCAILPoseEmbeds`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Add SCAIL Pose Embeds"]
    A["embeds · WANVIDIMAGE_EMBEDS<br/>vae · WANVAE<br/>pose_images · IMAGE<br/>strength · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `vae` | `WANVAE` | — |
| 必填 | `pose_images` | `IMAGE` | 图像批次 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-46"></a>

### WanVideo Add SCAIL Reference Embeds

工作流标识 `WanVideoAddSCAILReferenceEmbeds`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Add SCAIL Reference Embeds"]
    A["embeds · WANVIDIMAGE_EMBEDS<br/>vae · WANVAE<br/>ref_image · IMAGE<br/>strength · FLOAT<br/>另有 2 项"] -->|必填| N
    B["clip_embeds · WANVIDIMAGE_CLIPEMBEDS"] -->|可选| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `vae` | `WANVAE` | — |
| 必填 | `ref_image` | `IMAGE` | 图像批次 |
| 必填 | `strength` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `clip_embeds` | `WANVIDIMAGE_CLIPEMBEDS` | — |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-47"></a>

### WanVideo Add StandIn Latent

工作流标识 `WanVideoAddStandInLatent`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Add StandIn Latent"]
    A["embeds · WANVIDIMAGE_EMBEDS<br/>ip_image_latent · LATENT<br/>freq_offset · INT"] -->|必填| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `ip_image_latent` | `LATENT` | 潜空间样本 |
| 必填 | `freq_offset` | `INT` | 0 ～ 100 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-48"></a>

### WanVideo Add SteadyDancer Embeds

工作流标识 `WanVideoAddSteadyDancerEmbeds`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Add SteadyDancer Embeds"]
    A["embeds · WANVIDIMAGE_EMBEDS<br/>pose_latents_positive · LATENT<br/>pose_strength_spatial · FLOAT<br/>pose_strength_temporal · FLOAT<br/>另有 2 项"] -->|必填| N
    B["pose_latents_negative · LATENT<br/>clip_vision_embeds · WANVIDIMAGE_CLIPEMBEDS"] -->|可选| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `pose_latents_positive` | `LATENT` | 潜空间样本 |
| 必填 | `pose_strength_spatial` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `pose_strength_temporal` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `start_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `end_percent` | `FLOAT` | 0.0 ～ 1.0 |
| 可选 | `pose_latents_negative` | `LATENT` | 潜空间样本 |
| 可选 | `clip_vision_embeds` | `WANVIDIMAGE_CLIPEMBEDS` | — |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-49"></a>

### WanVideo Add StoryMem Latents

工作流标识 `WanVideoAddStoryMemLatents`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Add StoryMem Latents"]
    A["vae · WANVAE<br/>embeds · WANVIDIMAGE_EMBEDS<br/>memory_images · IMAGE<br/>rope_negative_offset · BOOLEAN<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `vae` | `WANVAE` | — |
| 必填 | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `memory_images` | `IMAGE` | 图像批次 |
| 必填 | `rope_negative_offset` | `BOOLEAN` | 布尔值 |
| 必填 | `rope_negative_offset_frames` | `INT` | 0 ～ 100 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

<a name="node-50"></a>

### WanVideo Add TTMLatents

工作流标识 `WanVideoAddTTMLatents`　·　菜单 `WanVideoWrapper`

```mermaid
flowchart LR
    N["WanVideo Add TTMLatents"]
    A["embeds · WANVIDIMAGE_EMBEDS<br/>reference_latents · LATENT<br/>mask · MASK<br/>start_step · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["image_embeds · WANVIDIMAGE_EMBEDS"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `embeds` | `WANVIDIMAGE_EMBEDS` | — |
| 必填 | `reference_latents` | `LATENT` | 潜空间样本 |
| 必填 | `mask` | `MASK` | 遮罩 |
| 必填 | `start_step` | `INT` | -1 ～ 1000 |
| 必填 | `end_step` | `INT` | 1 ～ 1000 |
| 输出 1 | `image_embeds` | `WANVIDIMAGE_EMBEDS` | — |

[返回节点索引](../readme.md#catalog)　·　[上一页](ports-04.md)　·　[下一页](ports-06.md)
